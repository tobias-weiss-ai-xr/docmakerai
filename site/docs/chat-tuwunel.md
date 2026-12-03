---
title: "Team Chat in openSME — Tuwunel"
description: "The openSME suite's chat service runs on Tuwunel: sign in with Element, use the shared room, and what operators need to know about registration tokens, the broker appservice, and the cutover from Synapse"
sidebar_label: "Team Chat (Tuwunel)"
import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Team Chat in openSME — Tuwunel" description="Sign in to openSME chat with Element, use the shared room and the AI bot, plus operator notes on Tuwunel configuration and the Synapse cutover" keywords={["openSME", "tuwunel", "matrix", "element", "chat", "homeserver", "self-hosted"]} />

# Team Chat in openSME — Tuwunel

The chat service of the [openSME](https://opensme.graphwiz.ai) suite is a Matrix
homeserver — since December 2026 a **Tuwunel** (Rust, embedded RocksDB), which
replaced the previous Synapse deployment. For users the change is invisible:
Element Web stays the interface, rooms and messages work the same way. This page
covers both perspectives.

## For users

You reach the chat client at the `element.` address of your suite deployment
(for example `element.home.example.org`). The login screen shows the homeserver
that is configured for your tenant — you never have to type it.

1. **Sign in** with the account your administrator created for you
   (username + password). Accounts are created with the tenant's
   *registration token*: anyone who has it can sign themselves up, and the
   first account on a fresh server becomes the admin.
2. **Join the shared room.** Every deployment starts with one public room
   (`#support`) — it is already in your room list when you join.
3. **Talk to the assistant bot.** The openSME intercom bot listens in the
   shared room:

   | Command | Effect |
   |---|---|
   | `!ai <question>` | answers through the configured model gateway |
   | `!entwurf <text>` | drafts an email/message reply |
   | `!brief` | daily digest of the room |

## For operators

All wiring lives in `services/tuwunel.yml` of the openSME compose chain; the
service is keyed `synapse` for backward compatibility (the API broker, Element
and every internal consumer dial `http://synapse:8008`, so the rename would
have been pure churn — at `docker ps` level the container is honestly named
`opensme-tuwunel`).

### The knobs

| Variable | Meaning |
|---|---|
| `MATRIX_DOMAIN` | **the single chat-host knob**: homeserver server_name and the Traefik router expression derive from it identically (default: `matrix.home.<apex>`). Tuwunel freezes the server name into the database at first boot — renaming later means a fresh store |
| `CHAT_REGISTRATION_TOKEN` | required; guards `/register`. Mint with `openssl rand -hex 16` |
| `TUWUNEL_APPSERVICE_DIR` | directory of appservice registrations, mounted read-only from `services/tuwunel.d/` — empty means no appservices (opt-in by deployment) |
| `TUWUNEL_RATE_LIMITING__LOGIN__ACCOUNT__*` | token bucket on *successful* sign-ins; the openSME overlay raises it (10 burst / one per 50 s), because a self-healing bot that restarts starves itself with `429` otherwise — wrong passwords never count on this axis |

### The broker appservice

The suite's API broker authenticates against the homeserver as an
**application service**: it can create `_broker*` virtual users and post as
them without any password. The registration file (rendered per deployment,
mode `0600`) uses `url: null` — the broker only *calls* the client API, the
homeserver never pushes transactions. Two lessons were learned the strict way
during the cutover:

* a missing `url` field **aborts the entire appservice loader** (with only a
  log line), so the key must be present and explicitly `null`;
* the AS token is the same secret the broker already holds
  (`INTERCOM_BROKER_MATRIX_AS_SECRET`) — deliberately no second source.

### Bootstrap runbook (fresh server)

```bash
CHAT_URL=https://matrix.home.example.org \
CHAT_REGISTRATION_TOKEN=… MATRIX_PASSWORD=… \
python3 scripts/chat-bootstrap.py
```

Idempotent: registers the bot account (`testuser` by default), logs in, and
creates the `#support` room unless it already exists. The script is stdlib-only
— no `jq`, no `curl` needed on the host.

### What the Synapse cutover changed

| Before | Now | Why |
|---|---|---|
| Python + PostgreSQL + gunicorn | single Rust binary + RocksDB | one moving part less; the chat database no longer shares the suite's Postgres |
| login rate limits counted failures | limits count **successful** sign-ins per account | brute-force protection moved to where it belongs; bots must be allowed to restart |
| unencoded query parameters tolerated | the sync `filter` JSON must be percent-encoded | strictness caught a latent bug in the room bot the same day |
| OIDC via Zitadel | registration token + passwords | the OIDC provider block is the documented follow-up; the callback route moves to `/_tuwunel/sso/callback/<client_id>` and must be registered at the IdP first |
| `/_synapse/admin/...` REST | admin room (`!admin …` commands) | no HTTP admin surface to secure |

The old `synapse_db` remains on the database server as an offline backup —
nothing reads it any more, and it can be dropped once the retention window
for chat history ends.

### Verifying a deployment

The runtime journey `tests/05-e2e/tuwunel_chat.py` (part of the suite's test
pyramid) walks the whole promise against a live server: discovery, rejection
of a wrong registration token, throwaway registration, whoami, room create,
message round trip through `/sync`, and — with the AS token — virtual-user
registration, self-owned room and login-free posting. The Layer-0 contract
`tests/00-static/check_chat_tuwunel.py` guards the cutover decisions themselves
(version-pinned image, single domain knob, read-only appservice mount, probe
coherence).

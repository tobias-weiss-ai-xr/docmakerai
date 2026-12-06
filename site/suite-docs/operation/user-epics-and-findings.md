---
title: "User Epics and Field Findings"
sidebar_label: "Epics & Findings"
sidebar_position: 2
description: "The openEduSuite feature set as user epics and stories, plus the live defect register from the December 2026 bug hunt"
---

# User Epics & Field Findings

We describe the platform from the user's seat: six epics, each with the stories
users should be able to live by — and below them, the register of everything a
guided tour of the running system surfaced on 2026-12-04. Every finding got an
ID, a status and a follow-up; nothing was allowed to leave the room unlabelled.

## E1 — Onboarding & identity

**US-1.1** *As new staff, I get an invitation e-mail and set my openEduSuite
password myself.* The mail carries an action link (set password + verify
e-mail), and explains that the services live inside the university network (or
behind VPN).
**US-1.2** *As an administrator, I invite a whole staff list — previewable and
idempotent.* A dry run prints the recipient plan before anything sends; missing
accounts are imported from the directory on demand.
**US-1.3** *Every action mail repeats the network/VPN hint* — so nobody clicks
outward in confusion from the home office.

## E2 — Asset management & procurement

**US-2.1** *As IT staff, I see a trustworthy inventory* — physical servers,
virtual machines (a category of their own), lecture-hall AV gear, loaner
laptops, with locations and manufacturers.
**US-2.2** *As a purchaser, every asset shows its order number and supplier —
and the same number exists on the accounting side as a purchase order.* The
asset tool and the invoicing tool share numbering and supplier names instead of
maintaining a second schema.

## E3 — Knowledge bases & skills

**US-3.1** *I query the university's baseline knowledge graph and get sourced
answers.* **US-3.2** *I manage my personal set of knowledge bases and embed it
into my agent harness via a manifest.* **US-3.3** *I install curated agent
skills versioned and checksum-verified (SHA-256).*

## E4 — Operations & observability

**US-4.1** *Operators keep log-noise classes at zero; regressions alert through
the log-ruler, not through tickets.* **US-4.2** *Services that send mail do so
through a namespaced SMTP adapter that logs what it queued and rejects what it
must not relay.*

## E5 — Portal & discoverability

**US-5.1** *Every new service appears as a tile with correct labels in all four
UI languages — runtime catalogue and bundle land in the same commit.* You can
launch the services through the [Portal](/suite/usage/portal).

## E6 — GitOps & delivery

**US-6.1** *I push to the main branch; images build, GitOps reconciles, mirrors
stay in sync without manual reconciliation.* **US-6.2** *Bootstrap jobs must
never block applying new configuration.*

## Findings, 2026-12-04

| ID | Epic | Finding | Status |
|---|---|---|---|
| DEF-01 | E1 | Keycloak's action-mail endpoint is PUT, not POST; POST returns a bare 404 | documented |
| DEF-02 | E1 | Realm default-groups empty — baseline knowledge-base rights do not attach at first login | open |
| DEF-03 | E1 | Directory-federated e-mail is read-only; staff aliases need fixing at the source, not in the IdP | open |
| DEF-04 | E1 | The e-mail-theme job crashed four times: kcadm needs a writable `HOME` | fixed |
| DEF-05 | E1 | UTF-8 semantics of theme message bundles not yet proven empirically | open |
| DEF-06 | E1 | Bulk-invite's "import missing users" mode lacks a live round-trip | open |
| DEF-07 | E2 | Inventory cleanup could have matched on notes, not asset tags — deleting more than intended | fixed |
| DEF-08 | E2 | The inventory API key lived as plaintext in `/tmp`, expiry 2046 | open (secret store) |
| DEF-09 | E2 | Purchase orders in the invoicing tool key on vendor ID, not client ID | documented |
| DEF-10 | E4 | SMTP adapter does not undo dot-stuffing (RFC 5321 §4.5.2) — lines starting with a period travel doubled | open |
| DEF-11 | E4 | Adapter truncates long protocol lines; recipients accumulate on retried envelopes | open (minor) |
| DEF-12 | E3/E6 | Acceptance gates called bare `pytest`; the fleet Python has no global site-packages by design | open (normalise to uv) |
| DEF-13 | E3 | A merge conflict between two automation branches over one docs file | open |
| DEF-14 | E6 | A GitOps sync hook blocked applying a new ConfigMap until it was applied by hand | open (restructure hook) |
| DEF-15 | E6 | The GitLab→GitHub mirror runs on one workstation's cron — it dies with the laptop | open |
| OBS-16 | E4 | One transient connection-refused log line during a rollout window; noise classes otherwise zero | watch |

## Follow-up chain

Seed the live knowledge bases and default-groups (E1/E3), patch the mail
adapter's dot-stuffing, normalise test gates onto `uv`, move both service
passwords into the secret store, and lift the repository mirror into cluster
cron. Each step is tracked as a task in the deployment repository.

## Accessibility

- The site is operated via keyboard: `Tab` and `Enter` are used for navigation.
- If you lose your orientation, press `Ctrl+Home` to return to the top of the page.
- **High contrast and dark mode:** contrast and dark themes come from the operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader. If the app offers its own dark theme, switch it in its settings; the navigation described above still applies.

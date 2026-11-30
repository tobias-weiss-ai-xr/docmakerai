---
title: "Single Sign-On in openSME-compose"
sidebar_label: "Single Sign-On"
sidebar_position: 4
description: "How login and accounts work in openSME-compose"
---

# Single Sign-On

openSME-compose uses Zitadel as its identity provider. Every service in the
stack trusts Zitadel over OIDC, so one account gives access to all of them.

## First login

1. Open the portal at `https://home.<your-domain>`.
2. Sign in with the bootstrap administrator account.
3. Change the administrator password immediately.

## Adding users

Users can be created in Zitadel's administration console. Assign them to the
organisation and to the groups that map to service roles.

## Application access

Each service checks the user's groups and roles before granting access. If a
user can sign in to the portal but not to a service, check the group mapping for
that service.

## Accessibility

- Login forms use standard HTML inputs; screen readers announce labels and
  errors.
- If a login fails, the error message is shown as text next to the form.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser.
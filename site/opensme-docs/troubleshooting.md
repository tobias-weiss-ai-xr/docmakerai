---
title: "Troubleshooting openSME-compose"
sidebar_label: "Troubleshooting"
sidebar_position: 8
description: "Common problems and how to diagnose them"
---

# Troubleshooting

## A service will not start

- Check the container logs: `docker compose logs <service>`.
- Verify the service's environment variables in `.env`.
- Confirm the required data volume exists and is writable.

## Single sign-on fails

- Confirm Zitadel is reachable from the service container.
- Check the OIDC client configuration (client ID, secret, redirect URIs).
- Verify the user's group membership.

## Portal shows a blank page

- Check the reverse proxy logs for routing errors.
- Confirm DNS resolves to the host.
- Clear the browser cache and retry.

## Accessibility

- Log output is plain text; screen readers can read it line by line.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser.
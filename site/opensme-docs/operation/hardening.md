---
title: "Hardening openSME-compose"
sidebar_label: "Hardening"
sidebar_position: 7
description: "Harden an openSME-compose deployment"
---

# Hardening

Hardening reduces the attack surface of a deployment. The source repository
contains checklists and scripts; this page is a summary.

## Recommended steps

- Disable the bootstrap administrator account after creating real admin users.
- Enforce strong passwords and, where supported, multi-factor authentication.
- Restrict the management ports to a trusted network.
- Keep the host and container images up to date.
- Review the enabled profiles and disable unused services.

## Evidence

The stack can generate SBOM and VEX evidence for supply-chain review. See the
source repository's documentation for details.

## Accessibility

- Checklists are plain lists; screen readers announce them in order.
- If you lose your place, `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to
  the top of the page.

---

**High contrast and dark mode:** contrast and dark themes come from the operating
system or browser.
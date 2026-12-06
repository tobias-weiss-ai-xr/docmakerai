---
title: "Code & Repositories (Forgejo)"
sidebar_label: "Code & Repositories (Forgejo)"
sidebar_position: 2
slug: forgejo
description: "Git repositories, code review and CI in the openEduSuite — the forge behind the development features"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Code & Repositories (Forgejo)"
  description="Git repositories, code review and CI in the openEduSuite — the forge behind the development features"
  keywords={["Forgejo", "Code", "Repositories", "Git", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>

# Code & Repositories (Forgejo)

[Forgejo](https://git.openedusuite.org) is the suite's Git forge. It holds
repositories, branches and commits, and it is the entry point for the
development features described in [Agentic Development](/suite/ai/agentic-development).

The portal shows a **Forgejo (Git Forge)** tile. Sign in with your
openEduSuite account via the [Portal](/suite/usage/portal); the forge uses the same login as the other apps.

![The Forgejo tile in the openEduSuite portal — repositories, code review, and CI](../assets/portal-forgejo-tile.png)


## What the Forge Does

- **Repositories:** create, clone, fork and browse Git repositories.
- **Branches and commits:** work on branches, inspect history, and compare changes.
- **Issues and pull requests:** discuss work, review changes, and merge contributions.
- **CI:** pushes can trigger a CI gate that runs a repository check in an
  isolated Kubernetes Job; the result is visible as a Job log rather than as
  a long-lived runner inside the forge.

The forge is not a file-storage service. User files and artefacts belong to
Cloud-FS (OpenCloud/Nextcloud), while Forgejo stores Git objects. See
[Files with OpenCloud](/suite/usage/files) and [Files (Nextcloud)](/suite/usage/nextcloud).

## Limits and Safety

- The forge is for code and repository collaboration, not for confidential
  documents. Do not commit secrets, personal data, or internal credentials.
- CI jobs are scoped and digest-pinned; they are not a general-purpose
  privileged cluster agent.
- The portal tile opens the public forge entry; repository visibility depends
  on the repository's settings and your account.

## Accessibility

- The forge is an ordinary web application: `Tab` moves through navigation,
  lists and forms; `Enter` opens the focused element.
- Repository pages use standard links and buttons; screen readers announce
  file names, commit messages, and actions.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to the top of a page.
- **High contrast and dark mode:** contrast and dark themes come from the operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader. If the app offers its own dark theme, switch it in its settings; the navigation described above still applies.

---
title: "Agentic Development"
sidebar_label: "Agentic Development"
sidebar_position: 3
slug: agentic-development
description: "Repo-aware coding-agent runs and developer tools inside Open WebUI for authorized users"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Agentic Development"
  description="Repo-aware coding-agent runs and developer tools inside Open WebUI for authorized users"
  keywords={["Agentic", "Development", "Open", "WebUI", "Forgejo", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>

# Agentic Development

The suite's coding-agent features are not a separate public portal tile. They
are an extension inside **Open WebUI** for authorized users, built on top of
the [Forgejo](/suite/ai/forgejo) repositories. You can access these through the [Portal](/suite/usage/portal).

![Open WebUI AI chat: a question is asked and an answer streams in](../assets/ai-chat.png)


## What an Authorized User Can Do

Inside Open WebUI, an authorized user can ask the assistant to work on a
repository:

- **clone** a repository and return its file list and HEAD;
- **search** a repository for a pattern;
- **analyse** a repository with a repo-aware coding agent;
- **run** the agent in an isolated, short-lived environment;
- **read** the Job result, including the model answer in the log;
- **send** a report to a Matrix room.

The agent is grounded in the repository: the file list is passed with the
question, so the answer is about the actual code rather than a generic guess.
That is a determinism aid, not a replacement for reading the repository.

## Isolated Runs: Jobs and the unkernel Guest

A repository analysis can run in two kinds of isolated environments:

- **A one-shot Job** (`pi_run`): a short-lived Kubernetes Job with its own
  ephemeral filesystem. The default, hardened run.
- **The unkernel guest** (`pi_unkernel`): the agent runs inside a small guest
  that boots a real Linux kernel compiled to WebAssembly. The guest starts in
  under a second, sees the repository only through a read-only window, and
  makes no network requests except through the suite's model gateway. This is
  the stricter of the two boundaries; it is available for authorized users and
  may take several minutes to return an answer.

Both runs end after one question: they are one-shot, leave nothing behind, and
return their result as a report you review before acting on it.

## Safety and Boundaries

- **Scoped to repositories:** the tools are for repository work, not a
  general-purpose agent for arbitrary data.
- **Isolated runs:** the agent runs in a short-lived sandbox with its own
  ephemeral filesystem; it does not get cluster credentials.
- **Gateway traffic:** model calls go through the suite's gateway, with the
  app's key, budget and guardrails.
- **Egress allowlist:** the sandbox can reach only the model gateway, the
  forge/ingress, DNS and the cluster API needed for Job management.
- **No long-lived agent:** each run is a Job or an ephemeral guest, not a
  persistent agent service.
- **Human review:** results are reports, not decisions. Treat them as drafts
  that a person reviews.

## What Is Not Public

The developer tools are not visible as a portal tile and are not a public
chat service. They are available only to authorized users inside Open WebUI.
If you need general AI chat, use [AI Chat (Open WebUI)](/suite/usage/ai-chat); if you
need repositories, use [Code & Repositories (Forgejo)](/suite/ai/forgejo).

## Accessibility

- The tools are used through the ordinary Open WebUI chat interface: `Tab`
  moves through the message field and buttons; `Enter` sends a message.
- Results appear as chat messages or reports; screen readers read them as
  normal conversation text.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to the top of the page.
- **High contrast and dark mode:** contrast and dark themes come from the operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader. If the app offers its own dark theme, switch it in its settings; the navigation described above still applies.

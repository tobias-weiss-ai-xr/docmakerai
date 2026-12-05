---
title: "AI & Development"
sidebar_label: "AI & Development"
sidebar_position: 1
slug: overview
description: "How the openEduSuite AI features work together — chat, assistants, text assistance, research, coding agents, models and guardrails"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="AI & Development"
  description="How the openEduSuite AI features work together — chat, assistants, text assistance, research, coding agents, models and guardrails"
  keywords={["AI", "Development", "openEduSuite", "Open", "WebUI", "Dify", "F13", "OpenScience", "Forgejo"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>

# AI & Development

The openEduSuite AI features share one model gateway and one login. They
differ in what they are for: a general chat, a builder for your own
assistants, a tuned text assistant, a research workbench, and developer
tools for repositories. This section explains how they fit together and
where each feature is documented.

![AI chat: question asked, answer received](../assets/ai-chat.png)

## The AI Features at a Glance

| Feature | What it does | Guide |
|---|---|---|
| **AI Chat (Open WebUI)** | Ask questions, write or summarize texts, pick a model, use the protection filter | [AI Chat (Open WebUI)](/suite/usage/ai-chat) |
| **AI Assistants (Dify)** | Build your own assistants, chatbots and small workflows from templates and knowledge | [Build Your Own AI Assistants (Dify)](/suite/usage/dify) |
| **Text Assistance (F13)** | Draft, research and summarize administrative texts with source checks | [Text Assistance (F13)](/suite/usage/f13) |
| **OpenScience** | Research workspaces with sessions, files, terminal, compute and autoresearch | [OpenScience](/suite/usage/openscience) |
| **Code & Repositories (Forgejo)** | Git repositories, code review and CI — the forge behind the development features | [Code & Repositories (Forgejo)](/suite/ai/forgejo) |
| **Agentic Development** | Repo-aware coding-agent runs and developer tools inside Open WebUI for authorized users | [Agentic Development](/suite/ai/agentic-development) |
| **Knowledge Bases** | Workspace knowledge bases for RAG and full-text retrieval in Open WebUI, with source citations, folders, sync, and access control | [AI Chat (Open WebUI)](/suite/usage/ai-chat#knowledge-bases) |
| **Models and the AI Gateway** | One gateway, model aliases, per-app keys and budgets | [Models and the AI Gateway](/suite/ai/models) |
| **AI Protection and Guardrails** | Protection filter, PII handling, fail-closed behavior and gateway boundaries | [AI Protection and Guardrails](/suite/ai/guardrails) |

## One Login, One Gateway

Every AI app uses the same openEduSuite login. Model traffic is routed
through one internal gateway: the apps do not talk to a model runtime
directly. The gateway gives each app its own key, keeps usage accounting,
and lets the suite change the model behind an alias without changing the
app.

The visible model names are aliases. In the AI chat you can pick the model
above the message field. The suite uses a large model for demanding work
and a smaller, faster model for simpler tasks such as summaries and triage.
Embeddings are a separate alias used for retrieval and document search.

## What Is Public and What Is Internal

The portal tiles are the public entry points: **Open WebUI**, **Dify**,
**F13**, **OpenScience**, and now **Forgejo**. The coding-agent tools are
not a separate public tile; they are an extension inside Open WebUI for
authorized users. They let an authorized user clone a repository, search
it, run a repo-aware agent in an isolated environment, and receive the
result as a report in a Matrix room.

This distinction matters: the developer tools are not a general-purpose
public agent service. They are scoped to repositories and to authorized
accounts, and their model traffic is still subject to the gateway's keys,
budgets and guardrails.

## Safety and Limits

- **Protection filter:** every chat message is checked before the model
  sees it. Harmful requests, prompt-injection attempts and requests for
  personal data are blocked; personal data in the conversation is redacted.
- **Fail-closed:** if the protection filter cannot reach its guard model,
  the chat blocks rather than answering unchecked.
- **No cloud fallback:** model traffic stays inside the suite's gateway;
  there is no automatic fallback to an external cloud model.
- **Check important statements:** the AI can be confidently wrong. Use
  source checks where available, and do not paste confidential or personal
  data you would not share openly.
- **Human review:** agent results are reports, not decisions. Treat them as
  drafts that a person reviews.

## Where to Start

1. Sign in through the [portal](/suite/usage/portal) with your openEduSuite account.
2. Open **AI Chat** for general questions and text work; use **Workspace → Knowledge** for reusable document sets.
3. Open **Dify** when you want to build a reusable assistant.
4. Open **F13** for administrative text work with source checks.
5. Open **OpenScience** for research sessions and data workflows.
6. Open **Forgejo** for repositories; authorized users can reach the
   agentic development tools through Open WebUI.

## Accessibility

- The AI apps are ordinary web pages: `Tab` moves through navigation,
  fields and buttons; `Enter` opens the focused element or sends a message.
- The AI chat uses `Ctrl+Shift+O` for a new chat, `Ctrl+K` to search chats,
  and `Enter` to send.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to the top of a page.
- Contrast and dark mode come from the operating system or browser; if an
  app has its own theme, switch it in its settings.

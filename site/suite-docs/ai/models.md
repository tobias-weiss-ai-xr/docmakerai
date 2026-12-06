---
title: "Models and the AI Gateway"
sidebar_label: "Models and the AI Gateway"
sidebar_position: 4
slug: models
description: "How the suite routes AI traffic through one gateway, with model aliases, per-app keys and budgets"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Models and the AI Gateway"
  description="How the suite routes AI traffic through one gateway, with model aliases, per-app keys and budgets"
  keywords={["Models", "AI", "Gateway", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>

# Models and the AI Gateway

Every AI app in the suite uses one internal gateway for model traffic. The
apps do not talk to a model runtime directly. The gateway gives each app its
own key, tracks usage, and lets the suite change the model behind an alias
without changing the app.

## Model Aliases

The visible model names are aliases. In the [AI chat](/suite/usage/ai-chat) you can
pick the model above the message field. Access to the AI chat is provided via the [Portal](/suite/usage/portal).

| Alias | Purpose |
|---|---|
| **qwen3-next-80b** | large model for demanding chat, authoring and agent work |
| **qwen3-30b** | smaller, faster model for summaries, triage and simpler tasks |
| **nomic-embed-text** | embeddings for retrieval and document search |

The suite uses the large model for demanding work and the smaller model for
simpler tasks. Embeddings are a separate alias used by assistants and
retrieval features such as [Dify](/suite/usage/dify) and [OpenScience](/suite/usage/openscience).

Depending on the deployment, additional aliases from the hessian.AI HiP gateway
may be available. Choose them in the model picker if your instance offers them.

## Per-App Keys and Budgets

Each consumer has its own key in the gateway. The key is not a user password;
it is the app's identity for model traffic. The gateway can enforce model
allow-lists and budgets per key, so one app cannot freely consume another
app's quota. The keys are managed outside Git and are not exposed in the
portal.

## No Cloud Fallback

Model traffic stays inside the suite's gateway. There is no automatic fallback
to an external cloud model. That is a sovereignty choice: data and model
requests remain under the operator's control.

## What This Means for Users

- You do not need to know the backend model ID; choose the alias in the app.
- The app you use determines which key and budget apply.
- If a model is unavailable, the app may show an error or a fallback message;
  it does not silently send your request to an external provider.

## Accessibility

- Model selection is an ordinary control in the chat interface: `Tab` reaches
  it, and `Enter` or the arrow keys select an option.
- The model name is visible text; screen readers announce it.
- If you lose your orientation, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page.
- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.

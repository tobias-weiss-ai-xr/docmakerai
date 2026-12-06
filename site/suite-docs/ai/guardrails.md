---
title: "AI Protection and Guardrails"
sidebar_label: "AI Protection and Guardrails"
sidebar_position: 5
slug: guardrails
description: "How the suite protects AI chats: a protection filter, PII redaction, fail-closed behavior and gateway boundaries"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="AI Protection and Guardrails"
  description="How the suite protects AI chats: a protection filter, PII redaction, fail-closed behavior and gateway boundaries"
  keywords={["AI", "Protection", "Guardrails", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>

# AI Protection and Guardrails

The suite protects AI chats with a filter that reads every message before the
model sees it. The filter combines content moderation with prompt-injection
checks and personal-data handling.

![AI chat: a request to reproduce contact details, blocked by the protection filter](../assets/ai-chat.png)

## What the Filter Does

- **Content moderation:** harmful requests are blocked; controversial requests
  are logged or blocked depending on the category.
- **Prompt injection and jailbreak:** attempts to talk the model out of its
  rules are treated as a separate category and blocked.
- **PII handling:** requests that try to reproduce personal data are blocked;
  personal data already in the conversation is redacted before the model sees
  it.

The notice in the chat is in German, even when you chat in another language.
The text in parentheses names the category, for example *Unsafe PII* or
*Controversial Jailbreak*. If a harmless question is blocked, the filter may
have been unavailable or mistaken: wait a few minutes and ask again, or
rephrase. Tell the [helpdesk](/suite/usage/helpdesk-create-ticket) if it keeps
happening. Access to the chat is available via the [Portal](/suite/usage/portal).

## Fail-Closed Behavior

If the protection filter cannot reach its guard model, the chat blocks the
request rather than answering unchecked. That is deliberate: a missing guard
is treated as unsafe, not as a reason to bypass protection.

## Logging and Privacy

The filter logs decisions in a PII-minimal form: timestamps, action, verdict,
categories, injection and PII flags, latency and error status. It does not log
the plaintext of the conversation. The log lives with the chat deployment and
is used for operations, not for content surveillance.

## Gateway Boundaries

- Model traffic goes through the suite's gateway, not directly to a model
  runtime.
- Each app has its own key and budget; one app cannot freely consume another
  app's quota.
- There is no automatic fallback to an external cloud model.

## Human Review

The filter reduces risk; it does not make the AI correct. Check important
statements, use source checks where available, and do not paste confidential
or personal data you would not share openly.

## Accessibility

- The filter's notice is ordinary text in the conversation; there is nothing
  extra to operate.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to the top of a page.
- **High contrast and dark mode:** contrast and dark themes come from the operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader. If the app offers its own dark theme, switch it in its settings; the navigation described above still applies.

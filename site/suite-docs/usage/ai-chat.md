---
title: "AI Chat (Open WebUI)"
sidebar_label: "AI Chat"
sidebar_position: 15
description: "Ask questions and work with texts using the university's AI chat"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="AI Chat (Open WebUI)"
  description="Ask questions and work with texts using the university's AI chat"
  keywords={["Chat", "Open", "WebUI", "openEduSuite"]}
  suffix="openEduSuite"
  defaultKeywords={["higher education", "open source"]}
/>

import VideoFallback from '@site/src/components/VideoFallback';

# AI Chat (Open WebUI)

The AI chat ([Open WebUI](https://ai.openedusuite.org)) lets you work
with a large language model: ask questions, have texts written or
summarized, or get help structuring your work. From the [portal](/suite/usage/portal), sign in with your
openEduSuite account.

![AI chat: question asked, answer received](../assets/ai-chat.png)

<VideoFallback
  srcMp4="/docmakerai/clips/ai-chat.mp4"
  poster="/docmakerai/clips/ai-chat.png"
  captions="/docmakerai/clips/ai-chat.vtt"
  captionsLang="en"
  alt="Short clip: asking the AI chat a question and receiving an answer"
  width="640"
  height="400"
/>

## Asking a Question

1. Open the AI chat and sign in if asked
2. At the bottom, write your question into the message field —
   suggestion cards can serve as a starting point
3. Send it with `Enter` — the answer streams in as it is written
4. Ask follow-up questions — the chat keeps the context of the
   conversation, as the clip above shows

Above the message field you see which model answers — pick another one
there if your university offers several.

## Working Well With the AI

- Give context: what the text is for, for whom, in which language
- For long texts: paste them in and say what should happen (summarize,
  shorten, check)
- Check important statements — the AI can be confidently wrong
- Do not paste confidential or personal data you would not share
  openly; ask at the [helpdesk](/suite/usage/helpdesk-create-ticket) if you
  are unsure what is allowed

## Knowledge Bases

The AI chat can use **knowledge bases** from **Workspace → Knowledge**.
A knowledge base is a collection of documents the model can search and
cite. Use it when you want to ask questions across several files instead
of pasting them into every message.

### When to use a knowledge base

| Need | Use |
| --- | --- |
| Ask about one file in one conversation | Upload the file to the chat |
| Reuse a set of documents across conversations | A knowledge base |
| Keep a short reference or style guide in context | A note or a full-text attachment |

### Create and fill a knowledge base

1. Open **Workspace → Knowledge** and choose **Create** (or **New**).
2. Give it a name and a description.
3. Upload PDFs, text files or other documents; wait until processing
   finishes before asking questions.
4. Attach the knowledge base to a chat, or to a model, so the model can
   use it in later conversations.

![Open WebUI: create a knowledge base](../assets/openwebui-knowledge-create-en.jpg)

### Attach it to a chat or model

- In a chat, use the knowledge attachment control in the message area.
  The model then searches the attached knowledge for that conversation.
- For a model, open the model's **Knowledge** field and attach the
  knowledge base. The model searches only the attached knowledge bases.
- If you attach nothing, the model can browse all knowledge bases you are
  allowed to access.

### Retrieval modes

- **Focused retrieval (RAG, default):** the model searches the document
  collection and uses the passages relevant to your question. This is
  best for large collections.
- **Full text:** the whole document is passed to the model word for word.
  Use it for short reference texts, style guides or precise wording.

Open WebUI can combine keyword and vector search (hybrid search) and
shows source citations under an answer. Click a citation to open the
cited passage where the preview supports it.

### Organisation and access

- Files can be arranged in **nested folders** inside a knowledge base.
- **Directory sync** can mirror a local folder or a remote source into a
  knowledge base, so only new or changed files are uploaded.
- Access is controlled by **ownership and access grants**: a knowledge
  base can be private, shared with groups or individual users, or public.
  The **Access** menu on the knowledge base row opens these grants.
- Model-attached knowledge is scoped: the model searches only the
  knowledge bases attached to it.
- Knowledge bases can be exported as a backup and managed through the
  REST API.

Use knowledge bases for reusable document sets, not for confidential
material you would not share with the model provider. Ask the
[helpdesk](/suite/usage/helpdesk-create-ticket) if you are unsure what may
be uploaded.

### Troubleshooting

- **No answer from a document:** wait until processing is finished; check
  the file preview; make sure the knowledge base is attached; ask a more
  specific question.
- **No citations:** citations appear when the model retrieves document
  passages. Notes, web pages and some file types may not show a preview.
- **Access denied:** check your `Workspace → Knowledge` permission and the
  knowledge base's access grants.
- **Full text too large:** use focused retrieval or a smaller document.

### Advanced

- External vector databases such as Qdrant, Milvus or pgvector can be used
  as knowledge sources; this is an advanced, experimental setup.
- The `oikb` tool can keep a knowledge base in sync with a local directory,
  Git repository, S3 bucket or Confluence space.

### Ask the institutional knowledge base (KB-Recherche)

The chat also offers the institutional knowledge pipe: choose the model
**KB-Recherche** (provider **Wissensbasis (KB)**) in the model picker. It
answers only from the curated institutional knowledge bases, not from your
own uploads.

- The model appears in the **model picker** under the provider
  **Wissensbasis (KB)**.
- **Public knowledge bases** — a **baseline** with facts about Philipps-Universität
  Marburg and the **fleet runbooks** — are available to all logged-in users.
- **Subject knowledge bases** (e.g. FB12 Mathematik und Informatik,
  FB20 Medizin) are only answered for members of the corresponding group;
  out-of-scope groups are denied. Visibility is enforced server-side by
  group membership (default-deny allowlist in the KB gateway).
- Answers cite the facts in a block starting
  `Gefunden in der Wissensbasis:` with numbered facts, each carrying a
  group label such as `_(Gruppe: kb_marburg_baseline)_`. Only facts from
  groups you belong to are cited.
- If the knowledge base cannot be reached (e.g. on timeout or an
  authentication failure), the model returns `[KB nicht erreichbar]`.

This pipe is separate from the self-serve **Workspace → Knowledge**
feature described above: it answers from the curated institutional
knowledge bases, while **Workspace → Knowledge** serves documents you
upload yourself.

## Protection Filter

A protection filter reads every message before the model does.

**Blocked requests.** Requests that the filter classifies as harmful, as an
attempt to manipulate the model, or as an attempt to have personal data
reproduced are not answered. Instead, the chat shows a notice:

![AI chat: a request to reproduce contact details, blocked by the protection filter](../assets/ai-chat-blocked.png)

> Die Anfrage wurde vom Schutzfilter blockiert (Unsafe PII).

The notice is in German whatever language you chat in; the text in
parentheses names the category — *Controversial Jailbreak*, for example,
when someone tries to talk the model out of its rules. If a harmless
question is blocked, the filter may have been unavailable or mistaken:
wait a few minutes and ask again, or rephrase. Tell the
[helpdesk](/suite/usage/helpdesk-create-ticket) if it keeps happening.

## Accessibility

| Action | Key |
|--------|-----|
| Start a new chat | `Ctrl+Shift+O` |
| Search your chats | `Ctrl+K` |
| Move to the message field | `Tab` |
| Send the message | `Enter` |

- The chat is a normal web page: `Tab` brings you to the message
  field, `Enter` sends the focused message.
- If you lose your orientation, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page.
- The filter's notice is ordinary text in the conversation — there is
  nothing extra to operate.

- **High contrast and dark mode:** contrast and dark themes come from the
  operating system or browser — Windows `Win+Ctrl+C`, macOS *Increase contrast*,
  or a browser extension such as Dark Reader. If the app offers its own dark
  theme, switch it in its settings; the navigation described above still applies.
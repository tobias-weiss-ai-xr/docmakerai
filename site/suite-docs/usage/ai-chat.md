---,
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
  defaultKeywords={["higher education", "open source"]}/
>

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

Your university's AI chat supports knowledge bases to **expand the model's knowledge**. Use them to:

- **Store and share knowledge (Workspace > Knowledge):** Organize, manage, and share document collections with colleagues.

- **Create knowledge bases:**
  - Choose relevant sources and add descriptions for better searchability.
  - Upload **PDFs**, **text files**, and other structured documents.
  - Optionally, link the **Knowledge Base** to specific models to improve their answers.

- **PICK YOUR RETRIEVAL MODE:**
  - **Focused retrieval (RAG):** Tightly integrate document knowledge with the model's expertise.
  - **Full text:** Query documents as-is without synthesis (e.g., legal references).

- **Search effectively:** Open WebUI provides **hybrid search** across content, excerpts, and citations.

- **Maintain organisation:** Use nested folders and **directory sync** to mirror local or remote systems.

- **Manage access:** Persons and groups have distinct permissions (admin, view, edit). Share resources securely.

- **Understand provenance and citations:** Every AI response notes cited sources (if available).

- Export or integrate with APIs for broader usability.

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
---
title: "Mail — Reply, Forward & Delete"
description: "Manage emails by replying, forwarding, or deleting them"
sidebar_label: "Reply, Forward & Delete"
---

import PageSEO from '@site/src/components/PageSEO';
import VideoFallback from '@site/src/components/VideoFallback';

<PageSEO title="Mail — Reply, Forward & Delete" description="Step-by-step tutorial to manage emails by replying, forwarding, or deleting them in SOGo 6" keywords={["reply", "forward", "delete", "email management", "inbox"]} />

# Mail — Reply, Forward & Delete

After reading an email, you can reply to it, forward it to others, or delete it.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6
- At least one email in your inbox

## Part 1: Reply to an Email

### Step 1: Select the Email

Click on the email you want to reply to — it opens in the reading pane.

![The mail toolbar above an open message with the Reply, Forward and Delete actions](./assets/mail-reply-forward-delete.png)

<VideoFallback
  srcMp4="/docmakerai/clips/mail-reply-forward-delete.mp4"
  poster="/docmakerai/clips/mail-reply-forward-delete.png"
  captions="/docmakerai/clips/mail-reply-forward-delete.vtt"
  alt="Short clip: opening a message in the inbox and the toolbar with the Reply, Forward and Delete actions"
  width="640"
  height="400"
/>

### Step 2: Click Reply

Click the **Reply** icon in the toolbar above the open message.

The reply composer opens below the message with the recipient and subject
prefilled (the subject starts with "RE:") and the original message quoted.

### Step 3: Write and Send

Type your message and click **Send**.

## Part 2: Forward an Email

### Step 1: Select the Email

Click on the email you want to forward.

### Step 2: Click Forward

Click the **Forward** icon in the toolbar above the open message.

The forward composer opens below the message with the subject prefilled
(starting with "FWD:") and the original message attached as a quoted block.

### Step 3: Add Recipients

Enter the email address of the person you want to forward to, then click **Send**.

## Part 3: Delete an Email

### Step 1: Select the Email

Click on the email you want to delete.

### Step 2: Click Delete

Click the **Delete** icon (trash can).

The email is moved to the **Trash** folder.

:::tip
To permanently delete an email, open the **three-dot menu** (⋯) of the Trash
folder in the sidebar and select **Empty folder**.
:::

## Keyboard Shortcuts

| Action | Windows/Linux | Mac |
|--------|--------------|-----|
| Reply | `Tab` to Reply, then `Enter` |
| Delete | `Delete` | `Delete` |
| Forward | `Tab` to Forward, then `Enter` |

:::warning
Delete actions move emails to the Trash folder. To recover, open the Trash
folder, open the message and move it back to the Inbox with the folder menu
in the toolbar.
:::

## Troubleshooting

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| Reply/Forward icon not visible | No message is open | Click a message first — the toolbar sits above the open message |
| Email not in Trash after delete | Trash folder full | Empty the Trash folder first |
| Reply bounces | Invalid recipient email | Verify the email address is correct |
## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for replying, forwarding, and deleting emails.

| Action | Keyboard Shortcut | Notes |
|--------|--------------------------------------|------------------------------|
| Navigate modules | `Tab` / `Shift+Tab` | Cycles through sections |
| Select/activate | `Enter` or `Space` | Activate button or link |
| Cancel/close | `Escape` | Cancel current action |
| Navigate lists | `Arrow keys` | Move through items |

**Screen Reader Navigation Order:**
1. Sidebar navigation → `Tab` to enter
2. Module content → `Arrow keys` to navigate
3. Action buttons → `Space` or `Enter` to activate
4. Forms → `Tab` between fields, arrows for dropdowns

### High Contrast Mode

SOGo supports high contrast and dark mode. Toggle via user preferences or use browser/OS-level accessibility settings:
- **Windows:** `Win+Ctrl+C` toggles high contrast
- **macOS:** System Preferences → Accessibility → Display → Increase contrast
- **Browser Extensions:** Dark Reader, High Contrast (Chrome)


- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.

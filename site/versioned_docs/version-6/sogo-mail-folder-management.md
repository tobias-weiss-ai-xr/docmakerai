---
title: "Mail — Folder Management"
description: "Organize your emails with folders in SOGo 6"
sidebar_label: "Folder Management"
---

import VideoFallback from '@site/src/components/VideoFallback';

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Mail — Folder Management" description="Step-by-step tutorial to organize your emails with folders in SOGo 6" keywords={["folder management", "organize", "inbox", "mail folders", "email organization"]} />

# Mail — Folder Management

Organize your emails using folders for archiving and easy access.

## Prerequisites

- A SOGo 6 account with valid credentials
- You are logged into SOGo 6

## Step-by-Step Instructions

### Step 1: Open the Mail Module

In the sidebar, click **Mail** to open the inbox. The folder list appears on the left side of the email view.

![Mail folder management](./assets/mail-folder-management.png)

<VideoFallback
  srcMp4="/docmakerai/clips/mail-folder-management.mp4"
  poster="/docmakerai/clips/mail-folder-management.png"
  captions="/docmakerai/clips/mail-folder-management.vtt"
  captionsLang="en"
  alt="Short clip: managing mail folders from the folder action menu in SOGo 6"
  width="640"
  height="400"
/>

### Step 2: Browse Folders

The folder list shows your default folders:

- **Inbox** — Receives incoming emails
- **Sent** — Contains emails you have sent
- **Drafts** — Stores draft emails not yet sent
- **Trash** — Holds deleted emails
- **Spam** — Contains messages identified as spam
- **Templates** — Contains reusable email templates

### Step 3: Create a New Folder

1. Click the three-dot menu (⋯) in the folder list area
2. Select **New Folder** from the context menu
3. Enter a folder name
4. Click **Create**

### Step 4: Move Emails Between Folders

#### Method 1: Drag and Drop
1. Click the email you want to move
2. Drag it to the target folder in the list
3. Release to drop

#### Method 2: Using the Move Icon
1. Select an email
2. Click the **Move** icon — a plain arrow, not a folder icon (do not confuse it with the reply arrow)
3. Select the target folder from the dropdown

:::info
Folder changes are synchronized with the server immediately. Your folder structure will be consistent across devices.
:::

## Folder Actions

| Action | How To |
|--------|--------|
| **Rename** | Three-dot menu (⋯) next to folder → Rename |
| **Delete** | Three-dot menu (⋯) next to folder → Delete (cannot delete default folders like Inbox) |
| **Empty Trash** | Three-dot menu (⋯) next to Trash → Empty Trash |

## Troubleshooting

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| Cannot delete default folder | System folders cannot be deleted | Only custom folders can be deleted |
| Folder not visible | Sidebar collapsed | Expand the Mail section in the navigation |
| Move to folder fails | Permissions issue | Check if you have write access to the target folder |
## Accessibility

### Keyboard Navigation

SOGo 6 supports full keyboard navigation for managing mail folders.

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

---
title: "Files and folders"
sidebar_label: "Files and folders"
sidebar_position: 2
description: "Upload, create, organise, share and delete files in next.hessenbox"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Files and folders"
  description="Upload, create, organise, share and delete files in next.hessenbox"
  keywords={["next.hessenbox", "files", "folders", "upload", "WebDAV"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "higher education"]}
/>

# Files and folders

The **Files** app is your personal cloud. It opens at **All files** and shows
your folders and files in a table with **Name**, **Size** and **Modified**
columns.

## Views

The left sidebar has these views:

- **All files** — everything in your personal space
- **Personal files** — only your own files
- **Recent** — recently changed files
- **Favorites** — folders and files you marked as favourites
- **Shares** — with the subpages **Deleted shares**, **File requests**,
  **Pending shares**, **Shared by link**, **Shared with others** and
  **Shared with you**
- **Folder tree** — the folder hierarchy
- **Deleted files** — the trash bin

The sidebar also shows the storage quota and **Files settings**.

## Create and upload

Choose **New** in the main view. The menu offers:

- **Upload from device** — **Upload files** or **Upload folders**
- **Create new** — **New folder**, **Create file request**, **New document**,
  **New presentation**, **New spreadsheet**, **New text file**, **New PDF form**,
  **Create templates folder** and **Add folder description**

![New menu: upload files or folders and create new items](../assets/hessenbox-files-new-en.jpg)

Uploading opens your computer's file picker; the selected files land in the
current folder. Creating a folder asks for a name; creating a document opens the
appropriate editor.

## Work with files and folders

Open a row with its folder name to enter a folder. The **Actions** menu of a
folder offers:

- **Add to favorites**
- **Details**
- **Rename**
- **Move or copy**
- **Set reminder**
- **Open locally**
- **Download**
- **Delete folder**

![Folder Actions menu: add to favorites, details, rename, move or copy, set reminder, open locally, download and delete](../assets/hessenbox-file-actions-en.jpg)

Files have a similar actions menu with download and delete. The details sidebar
has tabs for **Sharing** and **Activity**.

Use **Filters** to narrow the list, **Switch to grid view** to change the layout,
and the search field **Search here …** to find files. The view is sortable by
**Name**, **Size** and **Modified**.

## Favorites and trash

Mark a folder or file as a favourite to keep it in **Favorites**. Deleting a file
moves it to **Deleted files**; restore or permanently remove it there.

## WebDAV and desktop sync

The **Files settings** dialog shows a **WebDAV URL** such as:

```text
https://next.hessenbox.de/remote.php/dav/files/<account>/
```

Use this URL with a WebDAV client or the Nextcloud desktop client to sync your
files to a local computer. The dialog also has **Copy to clipboard** and a link
**How to access files using WebDAV**.

## Files settings

The **Files settings** dialog groups options under:

- **General** — sort favourites first, sort folders before files, enable folder
  tree view, default view
- **Appearance** — show hidden files, show file type column, show file
  extensions, crop image previews
- **Additional settings** — show recommendations, show folder description
- **Warnings** — warn before changing a file extension, warn before deleting a
  file
- **WebDAV**
- **Keyboard shortcuts**

## Keyboard shortcuts in Files

The dialog lists:

| Action | Key |
|--------|-----|
| File actions | `A` |
| Add or remove favourite | `S` |
| Open the details sidebar | `D` |
| Rename | `F2` |
| Delete | `Delete` |
| Select all files | `Ctrl` + `A` |
| Deselect all | `Escape` |
| Select or deselect | `Ctrl` + `Space` |
| Select a range | `Ctrl` + `Shift` + `Space` |
| Go to parent folder | `Alt` + `↑` |
| Go to file above / below | `↑` / `↓` |
| Go left / right in grid | `←` / `→` |
| Toggle grid view | `V` |
| Show shortcuts | `?` |

## Accessibility

- Tables are announced with their column headers; use the sort buttons **Name**,
  **Size** and **Modified** to change the order.
- Buttons are named, for example **Open folder …**, **Sharing options** and
  **Actions**. `Tab` (possibly several times) until you hear the one you want.
- `Ctrl+Home` (German keyboards: `Strg+Pos1`) returns to the top of the page.

Use the operating system or browser high-contrast / dark-mode setting (for example Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader).

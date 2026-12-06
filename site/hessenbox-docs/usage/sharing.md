---
title: "Sharing"
sidebar_label: "Sharing"
sidebar_position: 3
description: "Share files with people, teams and public links in next.hessenbox"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Sharing"
  description="Share files with people, teams and public links in next.hessenbox"
  keywords={["next.hessenbox", "sharing", "public link", "file requests"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "higher education"]}
/>

# Sharing

Sharing is managed in the details sidebar of a file or folder. Open **Sharing options** in
the file row, or open **Details** from the **Actions** menu.

## Internal shares

Under **Sharing** → **Internal shares**:

- **Search for internal recipients** finds people and teams in the service.
- **Others with access** lists everyone who already has access.
- **Copy internal link** copies a link for people who are already signed in.

![Internal shares: search for internal recipients, access list, and copy internal link](../assets/hessenbox-sharing-internal-en.jpg)

Choose a recipient and confirm the share. The recipient sees the item in
**Shared with you**.

## External shares and public links

Under **External shares** you can enter external recipients. Under **Link shares**
choose **Create a new share link** (or **Create public link**). For managing
the WebDAV connection to your files, see [Settings and accessibility](./settings).

On this instance the public link dialog requires:

- **Password protection** — enter a password
- **Enable link expiration (enforced)** — enter an expiration date
- **Create share** / **Cancel**

![Public link dialog: password protection and enforced expiration](../assets/hessenbox-sharing-link-en.jpg)

Once created, the link appears under **Link shares** with its address and can be
copied to recipients. Public links allow people without an account to open the
shared item, subject to the password and expiry.

## Share overview pages

The **Shares** section in the Files sidebar links to:

- **Deleted shares** — shares that were removed
- **File requests** — request files from others
- **Pending shares** — shares waiting for acceptance
- **Shared by link** — all public links you created
- **Shared with others** — items you shared
- **Shared with you** — items shared with you

## File requests

**Create file request** from the **New** menu creates a page where others can
upload files into a folder without seeing the rest of your files. Use it for
collecting documents from participants.

## Accessibility

- The sharing sidebar has tabs **Sharing** and **Activity**; the tab names are
  announced.
- Fields are named **Search for internal recipients**, **Enter external recipients**,
  **Password protection** and **Enable link expiration (enforced)**.
- Use `Tab` (possibly several times) until you hear the field or button you need.
- `Ctrl+Home` (`Strg+Pos1`) returns to the top of the page.

Use the operating system or browser high-contrast / dark-mode setting (for example Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser extension such as Dark Reader).

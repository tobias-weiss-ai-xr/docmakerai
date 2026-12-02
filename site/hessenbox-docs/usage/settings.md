---
title: "Settings and accessibility"
sidebar_label: "Settings and accessibility"
sidebar_position: 7
description: "Profile, quota, WebDAV, appearance and keyboard use in next.hessenbox"
---
import PageSEO from '@site/src/components/PageSEO';

<PageSEO
  title="Settings and accessibility"
  description="Profile, quota, WebDAV, appearance and keyboard use in next.hessenbox"
  keywords={["next.hessenbox", "settings", "accessibility", "WebDAV", "quota"]}
  suffix="next.hessenbox"
  defaultKeywords={["Hessenbox", "higher education"]}
/>

# Settings and accessibility

## Personal info

**Settings** → **Personal info** shows:

- your groups
- your storage quota, for example **78 GB of 1 TB (8%)**
- **Profile picture** — upload a PNG or JPG, choose one from Files, or remove it
- **Full name**, **Pronouns**, **Email**, additional email addresses
- **Phone number**, **Location**, **Date of birth**
- **Language**, **Locale**, **First day of week**, **Timezone**
- **Website**, **X (formerly Twitter)**, **Bluesky**, **Fediverse (e.g.
  Mastodon)**

Profile fields have visibility scopes; the scope button next to a field shows
whether the value is local, federated or public. Use the scope button to change
who can see it.

![Personal info: profile picture, details, language, locale, week start and time zone](../assets/hessenbox-settings-profile-en.jpg)

## Other settings pages

The settings navigation has:

- **Personal info**
- **Security**
- **Notifications**
- **Sharing**
- **Appearance and accessibility**
- **Availability**
- **Flow**
- **Privacy**

**Appearance and accessibility** controls theme, contrast and font settings.
**Security** manages sessions and devices. **Notifications** controls which
events send notifications. **Sharing** controls default sharing behaviour; see
[Sharing](./sharing) for details. **Availability** and **Flow** relate to presence
and automated workflows.

![Appearance and accessibility: system, light, dark and high-contrast designs](../assets/hessenbox-settings-appearance-en.jpg)

## Settings menu

The top-right **Settings menu** next to your name offers:

- **Show QR code for mobile app login**
- **Appearance and accessibility**
- **Settings**
- **Accounts**
- **Help & privacy**
- **Log out**

**Accounts** shows account and device information.

## Quota and storage

The Files sidebar shows the quota, for example **78 GB of 1 TB used** with a
progress bar. The exact quota depends on your account. Deleting files moves them
to **Deleted files**; permanent removal frees space.

## WebDAV and sync

The **Files settings** dialog shows a **WebDAV URL**:

```text
https://next.hessenbox.de/remote.php/dav/files/<account>/
```

Use it with a WebDAV client or the Nextcloud desktop client. The dialog has
**Copy to clipboard** and **How to access files using WebDAV**.

![WebDAV section: copy button and help link](../assets/hessenbox-webdav-en.jpg)

## Keyboard shortcuts

The Files shortcuts are listed in [Files and folders](./files#keyboard-shortcuts-in-files). Common ones:

- `A` opens file actions
- `S` toggles favourite
- `D` opens details
- `F2` renames
- `Delete` deletes
- `Ctrl+A` selects all
- `Escape` deselects
- `V` toggles grid view
- `?` shows the shortcut list

## Accessibility

- Use `Ctrl+Home` (German keyboards: `Strg+Pos1`) to start at the top of a page.
- Do not depend on a fixed tab order; navigate by the names you hear.
- **Screenreader users:** See the [intro accessibility note](../intro#accessibility) for guidance on reading and focus modes. `h` jumps between headings.
- `Escape` leaves the screenreader's focus mode and normally does not clear form
  values; use the visible **Close** or **Cancel** button to dismiss a dialog.
- High contrast and dark mode come from the operating system or browser — for
  example Windows `Win+Ctrl+C`, macOS *Increase contrast*, or a browser
  extension such as Dark Reader.

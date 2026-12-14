---
title: "Contacts — Import & Export"
description: "Transfer contacts using vCard format in SOGo 5"
sidebar_label: "Import & Export"
---

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Contacts — Import & Export" description="Transfer contacts using vCard format in SOGo 5. Step-by-step tutorial covers importing and exporting contacts between applications." keywords="SOGo 5, contacts, import, export, vCard, address book" />

# Contacts — Import & Export

Migrate contacts between applications using vCard import/export.

## Prerequisites

- A SOGo 5 account with valid credentials
- You are logged into SOGo 5

## Step-by-Step Instructions

### Step 1: Open the Contacts Module

In the sidebar, click **Contacts** to open the address book.

### Step 2: Open the Address Book's Three-Dot Menu

Click the **three-dot menu** (⋯) of an address book in the sidebar — import and
export act on the selected book.

![Contacts import/export menu in SOGo 5](./assets/contacts-import-export.png)

### Step 3: Export Contacts

1. Select **Export** from the address book's three-dot menu
2. Choose the export format — **vCard 3.0** (default), **vCard 4.0**, **LDIF** or **JSON**
3. Click **Start export** — the contacts download as a file

### Step 4: Import Contacts

1. Select **Import** from the three-dot menu of the target address book
2. Under **Import target**, choose where the contacts go
3. Under **File format**, choose the format of your file — **JSON**, **vCard 3.0**, **vCard 4.0** or **LDIF**
4. Select the file to upload
5. Click **Start import**

:::info
vCard (`.vcf`) is the standard format for sharing contacts across applications like Microsoft Outlook, Apple Contacts, Gmail, and more.
:::

## Import Options

The **Import** dialog offers:

| Option | Choices | Default |
|--------|---------|--------|
| **Import target** | The address books you can write to | The selected address book |
| **File format** | JSON, vCard 3.0, vCard 4.0, LDIF | JSON |
| **File** | The file to upload | — |

There is no duplicate handling choice: import the file into an empty address
book if you want to avoid duplicates.

## Export Options

| Format | Description |
|--------|-------------|
| **vCard 3.0** | Standard vCard format, understood by almost every contacts application (default) |
| **vCard 4.0** | Newer vCard format with extended fields |
| **LDIF** | LDAP Data Interchange Format, e.g. for directory services |
| **JSON** | Structured data exchange |

:::tip
To back up your entire address book, periodically export all contacts to a vCard file and store it in a safe location.
:::

## Troubleshooting

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| Import/Export actions not visible | Feature not enabled | Contact your administrator |
| Import fails | Corrupted vCard file | Open the file in a text editor and verify format |
| Contacts appear twice | Same file imported more than once | Import into an empty address book, or delete the duplicates |
| Specific fields missing | Format incompatibility | Convert the vCard to vCard 3.0 format and retry |
## Accessibility

### Keyboard Navigation

This application supports keyboard navigation. No mouse required for completing this task.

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

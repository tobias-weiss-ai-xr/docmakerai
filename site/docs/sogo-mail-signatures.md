---
title: "Mail Signatures & Identities"
description: "Set up email signatures and multiple sender identities"
sidebar_label: "Mail Signatures & Identities"
---

import PageSEO from '@site/src/components/PageSEO';

<PageSEO title="Mail Signatures & Identities" description="Set up email signatures and multiple sender identities in SOGo 5. Step-by-step tutorial covers creating professional signatures and managing sender profiles." keywords="SOGo 5, mail, signatures, identities, email, sender" />

# Mail Signatures & Identities

Configure professional email signatures and manage multiple
sender identities (e.g., work vs. personal email).

## Prerequisites

- A SOGo 5 account with valid credentials
- You are logged into SOGo 5
- Access to the Mail module

## Part 1: Creating an Email Signature

### Step 1: Open Settings

1. Click the **three-dot menu** (⋯) (Settings) in the top toolbar
2. Select **Mail** → **Signatures**

![Mail signatures settings](./assets/mail-signatures.png)

### Step 2: Add a New Signature

Click **Add Signature** or the **+** button.

![Mail signatures settings](./assets/mail-signatures.png)

### Step 3: Write Your Signature

Enter your signature text. SOGo 5 supports **plain text** signatures.

**Recommended signature format:**
```
Best regards,
John Doe
Project Manager | Company Name
Phone: +49 123 456 789
Email: john.doe@company.com
```

### Step 4: Choose Signature Placement

Select when the signature is inserted:

| Option | Behavior |
|:-------|:----------|
| **Append to new messages only** | Signature added to new emails, not replies |
| **Append to all messages** | Added to both new and replied/forwarded messages |
| **No automatic insertion** | Manually insert via the compose toolbar |

### Step 5: Set as Default

If you have multiple signatures, choose which one is used by default.

### Step 6: Save

Click **Save** to apply.

## Part 2: Inserting Signature Manually

When composing a message, you can insert a signature:

1. Click the **Signature** button in the compose toolbar
2. Select which signature to insert
3. The signature is added at your cursor position

## Part 3: HTML Signatures (Advanced)

SOGo 5 primarily supports plain text signatures. For rich signatures
with images or formatting:

1. Create your HTML signature in an external editor
2. Copy the formatted content (e.g., from Gmail or Outlook)
3. Paste it into the signature field — SOGo 5 preserves basic formatting

:::tip
**Best practice:** Keep signatures plain text for maximum
compatibility across email clients.
:::

## Part 4: Managing Identities

Identities let you send email as different addresses from the same
SOGo 5 account.

### Step 1: Open Settings

Go to **Settings** → **Mail** → **Identities**

### Step 2: View Your Identities

You'll see your primary identity (the email address associated with
your SOGo 5 account). Additional identities may appear if configured
by your administrator.

### Step 3: Add an Auxiliary Identity

If enabled by your administrator (`SOGoMailAuxiliaryUserAccountsEnabled`):

1. Click **Add Identity**
2. Enter:
   - **Full Name** — Display name for recipients
   - **Email Address** — The address to send from
   - **Reply-to Address** — (optional) Different address for replies
3. Click **Save**

### Step 4: Switch Identity When Composing

When writing a new message:

1. Look for the **From** field in the compose window
2. Click the dropdown arrow next to your email address
3. Select which identity to send as

## Example: Work + Personal Setup

```
Identity 1 (Default):
  Name:  John Doe
  Email: john@company.com
  Signature: Professional (title, phone, company)

Identity 2 (Auxiliary):
  Name:  John D.
  Email: john.doe@gmail.com
  Signature: Casual (name only)

When composing a personal email, switch to Identity 2.
Work emails default to Identity 1.
```

## Conclusion

Signatures and identities help you communicate professionally.
Set up a clean signature and add auxiliary identities if you
manage multiple email addresses.

## Accessibility

### Keyboard Navigation

SOGo 5 supports full keyboard navigation for managing signatures and identities.

| Action | Keyboard Shortcut | Notes |
|--------|--------------------------------------|------------------------------|
| Open Settings | `Tab` to gear icon, `Enter` | Top toolbar |
| Navigate to Mail section | `Tab` through settings sidebar | Arrow keys to Mail option |
| Navigate to IMAP Accounts | `Tab` or arrow keys to IMAP Accounts link | Under Mail settings |
| Add new identity | `Tab` to New Identity button, `Enter` | Opens identity editor |
| Focus name field | `Tab` | First field in editor |
| Focus signature text area | `Tab` | Body of the signature |
| Switch to General tab | `Tab` to General tab, `Enter` | Placement options live here |
| Save changes | `Tab` to Save button, `Enter` | Applies settings |
| Switch sender identity | `Tab` to the X in the From field, `Enter` | In compose window; the identity list opens above |
| Delete identity | `Tab` to delete / remove button, `Enter` | Confirm deletion |
| Close settings | `Escape` | Returns to main interface |

### Screen Reader Workflow

**Creating an Email Signature**

**Step 1: Open Settings**
1. `Tab` to the gear icon (Settings) in the top toolbar
2. `Enter` to open settings
3. You should hear: "Settings menu"

**Step 2: Navigate to Mail → IMAP Accounts**
1. `Tab` through the settings sidebar to "Mail" option
2. `Enter` to expand Mail options
3. Arrow keys or `Tab` to "IMAP Accounts" link
4. `Enter` to open the account list
5. You should hear: "IMAP Accounts"

**Step 3: Open Your Account and Add a New Identity**
1. `Tab` to your email account in the list, `Enter` to open it
2. `Tab` to the "New Identity" button, `Enter`
3. You should hear: "New Identity, dialog" or similar

**Step 4: Name and Write Your Signature**
1. `Tab` to the name field
2. Type a name (e.g., "Professional")
3. `Tab` to the signature text area
4. Type your signature content (name, title, contact info)
5. You should hear: "Name, edit" then "Signature, content editable"

**Step 5: Set the Signature Placement**
1. `Tab` to the **General** tab of the identity and open it
2. There, choose whether and where the signature is inserted automatically
3. You should hear: "General, tab"

**Step 6: Save the Identity**
1. `Tab` to the "Save" button
2. `Enter` to apply changes
3. You should hear: "Signature saved" or "Mail Preferences Saved"

**Switching Sender Identity (When Composing)**

**Step 1: Open Compose Window**
1. From inbox, press `c` or `Tab` to Compose button, `Enter`

**Step 2: Change From Address**
1. `Tab` to the From field
2. You should hear: "From, [current address]"
3. `Tab` to the **X** next to your email address and press `Enter`
4. The list of available identities opens above it
5. Arrow keys to select a different identity
6. `Enter` to confirm selection
7. You should hear: "From, [selected identity]"

**Common Screen Reader Announcements:**

| Announcement | Meaning | Action |
|-------------------------------|----------------------|-----------------|
| "IMAP Accounts, heading" | Account/identity settings loaded | Proceed to add or edit identities |
| "New Identity, button" | Create new identity with its own signature | Press Enter to start |
| "Signature, edit" | Signature text area focused | Type your signature content |
| "Placement, combo box" | Signature insertion mode | Arrow keys to choose option |
| "Save, button" | Changes ready to apply | Press Enter to save |
| "Mail Preferences Saved" | Settings updated successfully | Continue to next task |
| "From, combo box" | Sender identity selector | Arrow keys to change identity |
| "Delete signature, button" | Remove this signature | Press Enter, confirm |

### Visual Content Descriptions

**mail-signatures.png:** This static screenshot shows creating a new email identity (with its signature) in SOGo 5.


**Screen Reader Alternative:** If you cannot view this image, please use the **Screen Reader Workflow: Creating an Email Signature** above. It provides the same information in text format suitable for screen readers.


### High Contrast Mode

SOGo 5 supports theme customization (light/dark mode) via user preferences. Workarounds for low-vision users:

**Browser/OS-Level High Contrast:**
1. **Windows:** `Win+Ctrl+C` toggles high contrast → Settings → Ease of Access → High Contrast
2. **macOS:** `System Preferences → Accessibility → Display → Increase contrast`
3. **Browser Extensions:** Dark Reader, High Contrast (Chrome)

**Signature Settings Accessibility:** All form fields (name, text area, placement) have associated labels. Use `Tab` to navigate between fields. Screen readers announce field labels and current values. The Signatures list supports standard keyboard navigation with arrow keys and Enter to activate.

- **Orientation:** if you lose your place, press `Ctrl+Home` (German keyboards:
  `Strg+Pos1`) to return to the top of the page and navigate from there.

# 📦 Publishing Joker Neon Theme to VS Code Marketplace

## Prerequisites ✅

- [x] VSCE installed (`npm install -g @vscode/vsce`)
- [x] package.json updated with metadata
- [x] Icon created (icon.png)
- [x] LICENSE file added
- [x] CHANGELOG.md created
- [ ] Publisher account created
- [ ] Personal Access Token (PAT) obtained

## Step-by-Step Publishing Guide

### 1️⃣ Create Publisher Account

1. Visit: https://marketplace.visualstudio.com/manage
2. Sign in with your Microsoft account
3. Click **"Create Publisher"**
4. Fill in:
    - **Publisher ID**: (e.g., `yourname` or `yourcompany`) - this must match `package.json`
    - **Publisher Name**: Your display name
    - **Email**: Your contact email
5. Click **Create**

### 2️⃣ Get Personal Access Token (PAT)

1. Go to: https://dev.azure.com
2. Click your profile icon → **User settings** → **Personal access tokens**
3. Click **"New Token"**
4. Configure:
    - **Name**: `vscode-marketplace`
    - **Organization**: All accessible organizations
    - **Expiration**: Custom defined (e.g., 1 year)
    - **Scopes**: Click "Show all scopes" → Select **"Marketplace" → "Manage"**
5. Click **Create**
6. **COPY THE TOKEN** (you won't see it again!)

### 3️⃣ Update package.json with Your Publisher ID

**IMPORTANT**: Open `package.json` and replace `YOUR-PUBLISHER-ID` with your actual publisher ID from step 1.

Also update the repository URLs if you create a GitHub repo:

- Replace `YOUR-USERNAME` with your GitHub username

### 4️⃣ Create .vscodeignore File

This tells VSCE which files to exclude from the package:

```
.vscode/**
.gitignore
.git/**
node_modules/**
sample-code.js
sample-code.py
joker-neon-settings.json
*.md
!README.md
!CHANGELOG.md
```

### 5️⃣ Package the Extension

Run this command in the theme folder:

```bash
cd C:\Users\Fidel\.gemini\antigravity\scratch\joker-neon-theme
vsce package
```

This creates a `.vsix` file (e.g., `joker-neon-theme-1.0.0.vsix`)

### 6️⃣ Login to VSCE

```bash
vsce login YOUR-PUBLISHER-ID
```

When prompted, paste your Personal Access Token (PAT) from step 2.

### 7️⃣ Publish to Marketplace

```bash
vsce publish
```

That's it! 🎉 Your theme will be published to the VS Code Marketplace.

---

## Quick Publish Commands

Once you have your PAT and publisher ID set up:

```bash
# Navigate to theme folder
cd C:\Users\Fidel\.gemini\antigravity\scratch\joker-neon-theme

# Login (first time only)
vsce login YOUR-PUBLISHER-ID

# Publish
vsce publish
```

---

## After Publishing

- Your theme will be available at: `https://marketplace.visualstudio.com/items?itemName=YOUR-PUBLISHER-ID.joker-neon-theme`
- It may take a few minutes to appear in search
- Users can install it by searching "Joker Neon" in VS Code Extensions

---

## Updating Your Theme

When you want to release an update:

1. Update your theme files
2. Update `CHANGELOG.md` with changes
3. Bump version in `package.json` (e.g., `1.0.0` → `1.0.1`)
4. Run: `vsce publish` (or `vsce publish patch/minor/major` to auto-increment version)

---

## Testing Before Publishing

To test the `.vsix` file locally:

1. Package it: `vsce package`
2. In VS Code: `Ctrl+Shift+P` → "Extensions: Install from VSIX..."
3. Select the `.vsix` file
4. Test thoroughly
5. Once satisfied, publish: `vsce publish`

---

## Troubleshooting

**"Publisher not found"**

- Make sure you've created a publisher account
- Ensure the publisher ID in `package.json` matches exactly

**"Missing README.md"**

- Ensure README.md exists in the root folder

**"Icon not found"**

- Verify `icon.png` exists in the root folder
- Make sure it's referenced in `package.json`

**"Invalid Personal Access Token"**

- Generate a new PAT with "Marketplace (Manage)" scope
- Run `vsce login` again

---

## Need Help?

- VS Code Publishing Guide: https://code.visualstudio.com/api/working-with-extensions/publishing-extension
- VSCE Documentation: https://github.com/microsoft/vscode-vsce

Good luck! 🃏💜💚

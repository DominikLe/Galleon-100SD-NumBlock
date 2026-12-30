# Elgato Marketplace Submission Sheet – Galleon 100 SD NumBlock

Use the texts and assets below directly in the [Elgato Maker Console](https://maker.elgato.com/).

## Basic Information
- **Product Type:** Stream Deck Plugin
- **Name:** `Galleon 100 SD NumBlock`
- **Pricing:** `Free`
- **Version:** `1.5.0.0`
- **Plugin Package (CLI-validated):** `dist/de.galleon.numblock.streamDeckPlugin`
- **Support / Website URL:** `https://github.com/DominikLe/Galleon-100SD-NumBlock`
- **Issue Tracker URL:** `https://github.com/DominikLe/Galleon-100SD-NumBlock/issues`

## Compatibility
- **Operating System:** Windows 10 / Windows 11 (x64)
- **Stream Deck Software:** 6.4 or newer
- **Recommended Hardware:** Corsair Galleon 100 SD (also compatible with Stream Deck+ / Keypad devices)

## Short Description / Tagline
> Lightweight native Windows 3×4 numpad and rotary math-dial plugin for the Corsair Galleon 100 SD — with live dial opacity, 3-way multi-function keys, and automatic EN/DE localization.

## Full Description
```markdown
Turn the integrated Stream Deck on your **Corsair Galleon 100 SD** into a full, responsive **3×4 Numpad with dual math-operator rotary dials** — completely native on Windows, with zero third-party plugins or external runtimes required.

### Key Features
- **True Windows Numpad Scan Codes:** Sends genuine `VK_NUMPAD0`–`9`, `VK_DECIMAL`, `VK_ADD`, `VK_SUBTRACT`, `VK_MULTIPLY`, `VK_DIVIDE`, and `Numpad Enter` via Win32 `SendInput` — works reliably in spreadsheets, calculators, banking apps, and games.
- **Math Operators on Both Rotary Dials:**
  - **Left Dial:** Rotate left `+`, rotate right `−`, press `=` *(fully customizable)*.
  - **Right Dial:** Rotate left `×`, rotate right `÷`, press `Esc` *(fully customizable)*.
  - **Live Opacity Slider (0–100%):** Blend dial graphics seamlessly over custom wallpapers — from transparent to smoked glass or solid panels.
  - **Smart Debouncing (180 ms default):** Prevents accidental `+++` bursts during quick turns (adjustable down to `0 ms`).
- **3-Way Multi-Function Keys:** Configure **short press**, **double-click**, and **long press** independently on every key (including smooth auto-repeat for keys like Backspace).
- **Bundled Universal Profile:** Automatically installs a ready-to-use `GalleonNumBlock` profile with 1-click jump-in (**Open NumBlock**) and **hold Enter** to snap back to your previous profile.
- **Auto-NumLock:** Automatically activates NumLock before digit input if needed *(can be disabled)*.
- **Automatic EN / DE Localization:** Actions, Property Inspector UI, and localized key icons (`.` / `,` and `HOLD: PROFILE` / `HOLD: PROFIL`) automatically match your Stream Deck language.
- **100% Offline & Open Source:** Tiny native C# binary (~24 KB), local WebSocket only (`127.0.0.1`), MIT licensed.
```

## Release Notes (v1.5.0)
```markdown
- Added automatic English and German localization (manifest, Property Inspector UI, and localized key icons).
- Validated and packaged with the official Elgato Stream Deck CLI (`@elgato/cli`).
- Updated bundled universal profile and documentation.
```

## Media Assets (`1920 × 960 px` PNG)
- **Thumbnail:** `docs/marketplace/thumbnail.png`
- **Gallery 1 (Layout & Callouts):** `docs/marketplace/gallery_01_layout.png`
- **Gallery 2 (Dial Opacity & Debounce):** `docs/marketplace/gallery_02_dials_opacity.png`
- **Gallery 3 (3-Way Multi-Function & Profile Flow):** `docs/marketplace/gallery_03_multifunction.png`
- **Gallery 4 (EN/DE Localization & Native Specs):** `docs/marketplace/gallery_04_multilang_native.png`

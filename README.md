# Galleon NumBlock – Stream Deck Plugin for Corsair Galleon 100 SD

A lightweight, native Windows plugin for the integrated Elgato Stream Deck on the **Corsair Galleon 100 SD** (3×4 LCD keys + 2 rotary dials + 5" IPS display) — with no third-party plugins or external runtimes required.

![Layout Preview](docs/preview_layout.png)

## Features

- **Full 3×4 Numpad:** Sends true Windows numpad scan codes (`VK_NUMPAD0`–`9`, `VK_DECIMAL`, `VK_ADD`, `VK_SUBTRACT`, `VK_MULTIPLY`, `VK_DIVIDE`, `Numpad Enter`) via Win32 `SendInput`.
- **Math Operators on the Rotary Dials:**
  - **Left Dial:** Rotate left = `+`, Rotate right = `−`, Press = `=` *(customizable)*.
  - **Right Dial:** Rotate left = `×`, Rotate right = `÷`, Press = `Esc` *(customizable)*.
  - **Live Opacity Slider (`0–100%`):** Adjust dial graphic opacity live via slider (from fully transparent to smoked glass or fully opaque).
  - **Dial Debouncing (`180 ms`):** Prevents accidental `+++` bursts when turning quickly (configurable down to `0 ms`).
- **3-Way Multi-Function Key (Enter / NumBlock Key):**
  - **Short press**, **double-click**, and **long press** are freely assignable (e.g., `Enter`, `Backspace` with auto-repeat, open NumBlock, return to previous profile).
- **Auto-NumLock:** Automatically turns NumLock on before entering digits if needed *(can be disabled)*.
- **Multi-Language Support (EN / DE):** Plugin actions, Property Inspector UI, and localized key icons (`.` / `,` and `HOLD: PROFILE` / `HOLD: PROFIL`) automatically adapt to your Elgato Stream Deck language.
- **Bundled Universal Profile (`GalleonNumBlock`):** Works out of the box on any Galleon 100 SD (`DeviceType: 12` / `GRETSCH`) with no personal data — including automatic jump-in and return.

## Installation

1. Download [dist/GalleonNumBlock.streamDeckPlugin](dist/GalleonNumBlock.streamDeckPlugin) (or the latest release).
2. **Double-click** `GalleonNumBlock.streamDeckPlugin` — Elgato Stream Deck automatically installs both the plugin and the bundled profile.
3. On your main page, assign a key to **"Open NumBlock"** *(1-click)* or **"Enter / Multi-Function"** *(Long press: `Open NumBlock (Plugin profile)`)*.
4. Inside the NumBlock profile, **holding Enter** automatically switches back to your previous page/profile.

## Building from Source (Windows)

Prerequisites: Windows 10/11 (`.NET Framework 4.x csc.exe` is preinstalled) + Python 3 with `Pillow` (`pip install pillow`).

```powershell
.\build.ps1
```

The script generates all icons, builds the bundled `.streamDeckProfile`, compiles `bin/GalleonNumBlock.exe`, runs the WebSocket self-test, and packages `dist/GalleonNumBlock.streamDeckPlugin`.

## AI Disclaimer

Parts of the source code, scripts, icons, and documentation in this repository were created or refined with the assistance of AI tools and subsequently reviewed and tested. As with any open-source software, please review the code before use — it is provided "as is" without warranty of any kind.

## License

MIT — see [LICENSE](LICENSE).

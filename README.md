# Galleon NumBlock – Stream Deck Plugin für Corsair Galleon 100 SD

Ein leichtgewichtiges, natives Windows-Plugin für das integrierte Elgato Stream Deck der **Corsair Galleon 100 SD** (3×4 LCD-Tasten + 2 Drehregler + 5"-IPS-Display) — ganz ohne Drittanbieter-Plugins oder externe Runtimes.

![Layout-Vorschau](docs/preview_layout.png)

## Features

- **Vollwertiges 3×4 NumBlock:** Echte Windows-Numpad-Scancodes (`VK_NUMPAD0`–`9`, `VK_DECIMAL`, `VK_ADD`, `VK_SUBTRACT`, `VK_MULTIPLY`, `VK_DIVIDE`, `Numpad Enter`) via Win32 `SendInput`.
- **Rechenzeichen auf den Drehreglern:**
  - **Linker Dial:** Links drehen = `+`, Rechts drehen = `−`, Drücken = `=` *(frei anpassbar)*.
  - **Rechter Dial:** Links drehen = `×`, Rechts drehen = `÷`, Drücken = `Esc` *(frei anpassbar)*.
  - **Live-Transparenzregler (`0–100 %`):** Deckkraft der Dial-Grafiken live per Schieberegler einstellbar (von komplett transparent bis Rauchglas oder voll deckend).
  - **Dial-Entprellung (`180 ms`):** Verhindert versehentliches `+++` beim schnellen Drehen (einstellbar bis `0 ms`).
- **3-fach-Multifunktionstaste (Enter / NumBlock Taste):**
  - **Kurz drücken**, **Doppelklick** und **Lange drücken** frei belegbar (z. B. `Enter`, `Backspace` mit Auto-Repeat, `NumBlock öffnen`, `Vorheriges Profil`).
- **Auto-NumLock:** Aktiviert NumLock bei Bedarf automatisch vor Zifferneingaben *(abschaltbar)*.
- **Eingebettetes Universal-Profil (`GalleonNumBlock`):** Funktioniert sofort out-of-the-box auf jeder Galleon 100 SD (`DeviceType: 12` / `GRETSCH`) ohne persönliche Daten — inkl. automatischem Hin- und Rücksprung.

## Installation

1. Lade [dist/GalleonNumBlock.streamDeckPlugin](dist/GalleonNumBlock.streamDeckPlugin) (oder das aktuelle Release) herunter.
2. **Doppelklick** auf `GalleonNumBlock.streamDeckPlugin` — Elgato Stream Deck installiert Plugin und Profil automatisch.
3. Auf deiner Startseite eine Taste mit **„NumBlock öffnen“** (1-Klick) oder **„Enter / Multifunktion“** (*Lange drücken: `NumBlock öffnen (Plugin-Profil)`*) belegen.
4. Im NumBlock springt **Enter lange halten** automatisch wieder zurück auf deine vorherige Seite/dein vorheriges Profil.

## Selbst bauen (Windows)

Voraussetzungen: Windows 10/11 (`.NET Framework 4.x csc.exe` ist vorinstalliert) + Python 3 mit `Pillow` (`pip install pillow`).

```powershell
.\build.ps1
```

Das Skript generiert alle Icons, baut das eingebettete `.streamDeckProfile`, kompiliert `bin/GalleonNumBlock.exe`, führt den WebSocket-Selbsttest aus und packt `dist/GalleonNumBlock.streamDeckPlugin`.

## Lizenz

MIT — siehe [LICENSE](LICENSE).

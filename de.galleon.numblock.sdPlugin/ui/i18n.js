(function () {
  const TRANSLATIONS = {
    en: {
      // Titles
      title_key: "NumBlock Key",
      title_enter: "Enter / Multi-Function",
      title_dial: "Operator Dial",

      // Common labels
      short_press: "Short press",
      double_click: "Double-click",
      long_press: "Long press",
      profile_name: "Profile name",
      profile_name_placeholder: "Exact profile name",
      target_page: "Target page",
      hold_ms: "Hold time (ms)",
      double_click_ms: "Double-click (ms)",
      repeat_on_hold_key: "Auto-repeat while holding",
      repeat_on_hold_enter: "Auto-repeat (for keys like Backspace)",
      auto_numlock: "Enable Auto-NumLock",
      use_builtin_icon: "Set matching icon automatically",
      use_builtin_dial_icon: "Set display graphic automatically",

      // Dial labels
      mode: "Mode",
      preset_plus_minus: "Left: +  |  Right: −",
      preset_mul_div: "Left: ×  |  Right: ÷",
      preset_custom: "Custom",
      rotate_left: "Rotate left",
      rotate_right: "Rotate right",
      press_dial: "Press dial",
      opacity: "Opacity",
      debounce_ms: "Debounce (ms)",
      hint_dial: "Debouncing (180 ms) prevents accidental \"+++\" when rotating quickly. Set to 0 to trigger on every detent.",
      hint_enter: "Profile switch note: The Stream Deck SDK only allows plugins to switch to their bundled profile or back to the default/previous profile (for custom user profiles, use the native \"Switch Profile\" action if needed).",

      // Key options
      opt_num_7: "7 (Numpad 7)",
      opt_num_8: "8 (Numpad 8)",
      opt_num_9: "9 (Numpad 9)",
      opt_num_4: "4 (Numpad 4)",
      opt_num_5: "5 (Numpad 5)",
      opt_num_6: "6 (Numpad 6)",
      opt_num_1: "1 (Numpad 1)",
      opt_num_2: "2 (Numpad 2)",
      opt_num_3: "3 (Numpad 3)",
      opt_num_0: "0 (Numpad 0)",
      opt_decimal: ". (Numpad Decimal)",
      opt_enter: "Enter (Numpad)",
      opt_backspace: "Backspace",
      opt_add: "+ (Numpad +)",
      opt_subtract: "− (Numpad −)",
      opt_multiply: "× (Numpad ×)",
      opt_divide: "÷ (Numpad ÷)",
      opt_equals: "=",
      opt_esc: "Esc",
      opt_esc_clear: "Esc (Clear input)",
      opt_tab: "Tab",
      opt_delete: "Delete",
      opt_numlock: "NumLock",
      opt_numlock_toggle: "Toggle NumLock",
      opt_none: "No action",
      opt_none_instant: "None (instant trigger)",
      opt_none_no_delay: "None (no delay on short press)",
      opt_none_repeat: "None (instant + repeat)",
      opt_profile_numblock: "Open NumBlock (Plugin profile)",
      opt_profile_back: "Previous / Default profile",
      opt_profile_named: "Switch profile (by name)",

      // Pages
      page_default: "Default (unchanged)",
      page_1: "Page 1 (Index 0)",
      page_2: "Page 2 (Index 1)",
      page_3: "Page 3 (Index 2)",
      page_4: "Page 4 (Index 3)",
      page_5: "Page 5 (Index 4)",
      page_6: "Page 6 (Index 5)",
      page_7: "Page 7 (Index 6)",
      page_8: "Page 8 (Index 7)",
      page_9: "Page 9 (Index 8)",
      page_10: "Page 10 (Index 9)"
    },
    de: {
      // Titles
      title_key: "NumBlock Taste",
      title_enter: "Enter / Multifunktion",
      title_dial: "Rechenzeichen-Dial",

      // Common labels
      short_press: "Kurz drücken",
      double_click: "Doppelklick",
      long_press: "Lange drücken",
      profile_name: "Profilname",
      profile_name_placeholder: "Exakter Profilname",
      target_page: "Ziel-Seite",
      hold_ms: "Haltezeit (ms)",
      double_click_ms: "Doppelklick (ms)",
      repeat_on_hold_key: "Auto-Repeat beim Gedrückthalten",
      repeat_on_hold_enter: "Auto-Repeat (bei Tasten wie Backspace)",
      auto_numlock: "Auto-NumLock aktivieren",
      use_builtin_icon: "Passendes Icon automatisch setzen",
      use_builtin_dial_icon: "Display-Grafik automatisch setzen",

      // Dial labels
      mode: "Modus",
      preset_plus_minus: "Links: +  |  Rechts: −",
      preset_mul_div: "Links: ×  |  Rechts: ÷",
      preset_custom: "Benutzerdefiniert",
      rotate_left: "Links drehen",
      rotate_right: "Rechts drehen",
      press_dial: "Dial drücken",
      opacity: "Deckkraft",
      debounce_ms: "Entprellung (ms)",
      hint_dial: "Die Entprellung (180 ms) verhindert versehentliches „+++“ beim schnellen Drehen. Auf 0 setzen für jeden einzelnen Rastpunkt.",
      hint_enter: "Hinweis zum Profilwechsel: Das Stream-Deck-SDK erlaubt Plugins standardmäßig nur den Wechsel ins Plugin-Profil oder zurück ins Standard-/vorherige Profil (bei eigenen Nutzerprofilen ggf. zusätzlich die native „Profil wechseln“-Aktion nutzen).",

      // Key options
      opt_num_7: "7 (Numpad 7)",
      opt_num_8: "8 (Numpad 8)",
      opt_num_9: "9 (Numpad 9)",
      opt_num_4: "4 (Numpad 4)",
      opt_num_5: "5 (Numpad 5)",
      opt_num_6: "6 (Numpad 6)",
      opt_num_1: "1 (Numpad 1)",
      opt_num_2: "2 (Numpad 2)",
      opt_num_3: "3 (Numpad 3)",
      opt_num_0: "0 (Numpad 0)",
      opt_decimal: ", (Numpad Komma)",
      opt_enter: "Enter (Numpad)",
      opt_backspace: "Zurück (Backspace)",
      opt_add: "+ (Numpad +)",
      opt_subtract: "− (Numpad −)",
      opt_multiply: "× (Numpad ×)",
      opt_divide: "÷ (Numpad ÷)",
      opt_equals: "=",
      opt_esc: "Esc",
      opt_esc_clear: "Esc (Eingabe löschen)",
      opt_tab: "Tab",
      opt_delete: "Entf",
      opt_numlock: "NumLock",
      opt_numlock_toggle: "NumLock umschalten",
      opt_none: "Keine Aktion",
      opt_none_instant: "Keine (sofortige Auslösung)",
      opt_none_no_delay: "Keine (kein Delay bei Kurz-Druck)",
      opt_none_repeat: "Keine (sofort + Repeat)",
      opt_profile_numblock: "NumBlock öffnen (Plugin-Profil)",
      opt_profile_back: "Vorheriges / Standard-Profil",
      opt_profile_named: "Profil wechseln (Name)",

      // Pages
      page_default: "Standard (nicht ändern)",
      page_1: "Seite 1 (Index 0)",
      page_2: "Seite 2 (Index 1)",
      page_3: "Seite 3 (Index 2)",
      page_4: "Seite 4 (Index 3)",
      page_5: "Seite 5 (Index 4)",
      page_6: "Seite 6 (Index 5)",
      page_7: "Seite 7 (Index 6)",
      page_8: "Seite 8 (Index 7)",
      page_9: "Seite 9 (Index 8)",
      page_10: "Seite 10 (Index 9)"
    }
  };

  function resolveLanguage(rawLang) {
    const lang = String(rawLang || (typeof navigator !== "undefined" ? navigator.language : "") || "en").toLowerCase();
    return lang.startsWith("de") ? "de" : "en";
  }

  function applyI18n(rawLang) {
    const lang = resolveLanguage(rawLang);
    const dict = TRANSLATIONS[lang] || TRANSLATIONS.en;
    document.documentElement.lang = lang;

    const titleKey = document.documentElement.getAttribute("data-i18n-title");
    if (titleKey && dict[titleKey]) {
      document.title = dict[titleKey];
    }

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      if (key && dict[key] !== undefined) {
        el.textContent = dict[key];
      }
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
      const key = el.getAttribute("data-i18n-placeholder");
      if (key && dict[key] !== undefined) {
        el.setAttribute("placeholder", dict[key]);
      }
    });
  }

  function applyI18nFromInfo(inInfo) {
    let appLang = "";
    try {
      const info = typeof inInfo === "string" ? JSON.parse(inInfo) : inInfo;
      if (info && info.application && info.application.language) {
        appLang = info.application.language;
      }
    } catch (_) {
      // Fallback to navigator language / English
    }
    applyI18n(appLang);
  }

  window.GalleonI18n = { applyI18n, applyI18nFromInfo, resolveLanguage };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => applyI18n());
  } else {
    applyI18n();
  }
})();

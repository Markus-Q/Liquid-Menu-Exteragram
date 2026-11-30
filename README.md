# Menu Motion for exteraGram

A plugin for exteraGram 13.2.x that adds finger-following motion to popup menus:

- **Sliding selector**: a round highlight follows your finger from row to row.
- **Finger glow and menu light**: a soft gaussian light under your finger, plus a faint light over the whole menu while touched.
- **Menu follows finger**: the whole menu moves with a rubber band in every direction and springs back.

Timing, tints and rubber band use the values measured on the ColorOS 17 popup menu (see the Iris UI library).

The plugin is plain Python. It uses no network and no file access.

- **Compact menu**: 40 dp rows, 15 text, 168 dp minimum width and a short separator, like the ColorOS menu.
- **iOS open and close**: the 3-dot header menu grows out of its button (height first, ~5 % overshoot, width follows) and pours back in 0.25 s, with a drop-shaped body, glass that bends its rim, rows that come in out of focus and vanish within 50 ms on closing (one AGSL shader over the menu; needs Android 13+). Timings are fitted to an iOS screen recording.

## Install

**Via repository (recommended):** in exteraGram open Plugins > Add Repository and enter
`github.com/Markus-Q/Liquid-Menu-Exteragram`. The plugin then shows up in the catalog.

**Manual:** download `menu_motion.plugin` and open it in exteraGram (or send it to yourself in Telegram and tap it).
Raw link:

```
https://raw.githubusercontent.com/Markus-Q/liquid-menu-exteragram/main/menu_motion.plugin
```

## Settings

Plugin settings let you turn the selector and the glow on or off and set selector speed, glow size and
stretch strength. Changes apply to the next menu you open.

## Notes

- Selector and glow work for menus you open with a long press and then slide over (for example in the
  chat list), and for any menu row you press.
- Version 0.3.0 is untested on a device. Please report errors together with the plugin log.

## Updating (for the repo owner)

After every change to `menu_motion.plugin`, run `python3 update_index.py` and commit both the plugin and
`extera-plugins.json`. The catalog checks size and SHA-256 from the index, so a stale index makes the
download fail.

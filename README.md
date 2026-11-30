# Menu Motion for exteraGram

A plugin for exteraGram 13.2.x that adds finger-following motion to popup menus:

- **Sliding selector**: a round highlight follows your finger from row to row.
- **Finger glow**: a soft light under your finger.
- **Menu stretch**: the whole menu leans toward your finger in every direction and springs back.

The plugin is plain Python. It uses no network and no file access.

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
- Version 0.2.0 is untested on a device. Please report errors together with the plugin log.

## Updating (for the repo owner)

After every change to `menu_motion.plugin`, run `python3 update_index.py` and commit both the plugin and
`extera-plugins.json`. The catalog checks size and SHA-256 from the index, so a stale index makes the
download fail.

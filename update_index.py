#!/usr/bin/env python3
"""Regenerates extera-plugins.json (name, version, sha256, size) from menu_motion.plugin.
Run this after every change to the plugin, then commit both files."""
import hashlib, json, os, re

PLUGIN = "menu_motion.plugin"
src = open(PLUGIN, encoding="utf-8").read()

def meta(key):
    m = re.search(r'^__%s__\s*=\s*["\'](.+?)["\']' % key, src, re.M)
    return m.group(1) if m else None

data = open(PLUGIN, "rb").read()
index = {
    "schema": 1,
    "name": "Liquid Menu",
    "homepage": "https://github.com/Markus-Q/Liquid-Menu-Exteragram",
    "plugins": [{
        "id": meta("id"),
        "name": meta("name"),
        "version": meta("version"),
        "description": meta("description") or "Sliding selector, finger glow and stretch for popup menus.",
        "author": meta("author"),
        "icon": meta("icon"),
        "app_version": meta("app_version"),
        "file": PLUGIN,
        "sha256": hashlib.sha256(data).hexdigest(),
        "size": len(data),
    }],
}
index["plugins"][0] = {k: v for k, v in index["plugins"][0].items() if v is not None}
with open("extera-plugins.json", "w", encoding="utf-8") as f:
    json.dump(index, f, indent=2, ensure_ascii=False)
    f.write("\n")
print(json.dumps(index, indent=2, ensure_ascii=False))

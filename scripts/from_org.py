"""Copy the profile of the MrAurevo organisation into this README, and add the private projects.

Everything above <!-- own --> is written by this script: do not edit it here.
- The organisation's part comes from ../MrAurevo-profile/profile/README.md. Its pictures and version numbers
  are served by the organisation, so they update by themselves.
- The Private section comes from private.json (pictures in assets/tree/), drawn like the organisation's tree.
What is below <!-- own --> stays (the donation section: installed apps link to #user-content-support).
After a change in the organisation's profile or in private.json: python scripts/from_org.py
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORG = ROOT.parent / "MrAurevo-profile"
README = ROOT / "README.md"
OUT = ROOT / "assets" / "tree"
MARK, END = "<!-- own -->", "<!-- /tree -->"
PAGE = "https://github.com/Mr-Aurevo-X#user-content-"

sys.dont_write_bytecode = True
sys.path.insert(0, str(ORG / "scripts"))
import tree  # noqa: E402  (the organisation's drawing code)

tree.RAW = "https://raw.githubusercontent.com/Mr-Aurevo-X/Mr-Aurevo-X/main/assets/tree/"


def save(name, width, height, body, label):
    (OUT / f"{name}.svg").write_text(tree.picture(width, height, body, label), encoding="utf-8", newline="\n")


def private_sections():
    OUT.mkdir(parents=True, exist_ok=True)
    for suffix, width, height in (("", 168, 34), ("-m", 84, 40)):  # an outline, not the gold button: nothing to open
        save("private" + suffix, width, height,
             f'<rect x="{width / 2 - 32}" y="{height / 2 - 11}" width="64" height="22" rx="11" fill="none" stroke="{tree.LINE}" stroke-width="1.5"/>'
             f'<text x="{width / 2}" y="{height / 2 + 4.5}" fill="{tree.SOFT}" font-size="12" text-anchor="middle">private</text>', "private")
    blocks = []
    for section in json.loads((ROOT / "scripts" / "private.json").read_text(encoding="utf-8")):
        link, html = PAGE + section["id"], []
        for folder in section["folders"]:
            last_folder = folder is section["folders"][-1]
            name = f"{section['id']}-{folder['name']}"
            for suffix, width, height, size in (("", 840, 34, 16), ("-m", 420, 40, 17)):
                save(name + suffix, width, height, tree.lines(height, last_folder)
                     + f'<text x="40" y="{height / 2 + 5.5}" font-size="{size}" font-weight="600" fill="{tree.GOLD}">{folder["name"]}/</text>', folder["name"])
            html.append(f'<a href="{link}">{tree.tag(name, "100%", folder["name"])}</a>')
            for app in folder["apps"]:
                for suffix, width, height, size in (("", 672, 34, 16), ("-m", 336, 40, 18)):
                    body = tree.lines(height, last_folder, app is folder["apps"][-1]) + tree.icon(app, 24, height, ORG / "scripts" / "icons")
                    body += f'<text x="98" y="{height / 2 + 5.5}" font-size="{size}" font-weight="600" fill="{tree.TEXT}">{escape(app["name"])}</text>'
                    if not suffix:
                        body += f'<text x="250" y="{height / 2 + 5}" font-size="14.5" fill="{tree.SOFT}">{escape(app["text"])}</text>'
                    save(app["repo"] + suffix, width, height, body, app["name"])
                html.append(f'<a href="{link}">{tree.tag(app["repo"], "80%", app["name"] + ": " + app["text"])}</a>')
                html.append(f'<a href="{link}">{tree.tag("private", "20%", "private")}</a>')
        blocks.append(f'<h2 id="{section["id"]}">{section["title"]}</h2>\n\n'
                      f'<details open><summary><b>{section["summary"]}</b></summary><p>{"".join(html)}</p></details>')
    return "\n\n".join(blocks)


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"expected once in the organisation's profile: {old}")
    return text.replace(old, new)


own = README.read_text(encoding="utf-8").split(MARK, 1)
if len(own) != 2:
    raise SystemExit(f"{MARK} is missing from README.md")
# The menu at the top moves inside this page; every other link goes to the organisation.
text = (ORG / "profile" / "README.md").read_text(encoding="utf-8").replace("https://github.com/MrAurevo#user-content-", PAGE)
button = tree.menu_button(OUT, "private", "Private", PAGE + "private").replace("/assets/tree/tree/", "/assets/tree/")
text = replace_once(text, "</p>\n<!-- /menu -->", button + "</p>\n<!-- /menu -->")
text = replace_once(text, END, END + "\n\n" + private_sections())
README.write_text(text.rstrip() + "\n\n" + MARK + own[1], encoding="utf-8", newline="\n")
print("README.md updated")

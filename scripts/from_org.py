"""Copy the profile of the MrAurevo organisation into this README.

Everything above <!-- own --> comes from ../MrAurevo-profile/profile/README.md: do not edit it here.
What is below stays (the donation section: installed apps link to #user-content-support).
The pictures and version numbers are served by the organisation, so they update by themselves.
After a change in the organisation's profile: python scripts/from_org.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORG = ROOT.parent / "MrAurevo-profile" / "profile" / "README.md"
README = ROOT / "README.md"
MARK = "<!-- own -->"

own = README.read_text(encoding="utf-8").split(MARK, 1)
if len(own) != 2:
    raise SystemExit(f"{MARK} is missing from README.md")
# The menu at the top moves inside this page; every other link goes to the organisation.
text = ORG.read_text(encoding="utf-8").replace("https://github.com/MrAurevo#user-content-", "https://github.com/Mr-Aurevo-X#user-content-")
README.write_text(text.rstrip() + "\n\n" + MARK + own[1], encoding="utf-8", newline="\n")
print("README.md updated")

#!/usr/bin/env python3
"""Write workflow/info.plist and package dist/Sesh.alfredworkflow."""
import argparse
import plistlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "workflow"
OUT = ROOT / "dist" / "Sesh.alfredworkflow"

VERSION = "0.1.0"

LIST = "5E5A0001-0000-4000-8000-000000000001"
CONNECT = "5E5A0001-0000-4000-8000-000000000002"
NOTIFY = "5E5A0001-0000-4000-8000-000000000003"
CONFIRM_KILL = "5E5A0001-0000-4000-8000-000000000004"
KILL = "5E5A0001-0000-4000-8000-000000000005"

CMD = 1048576

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--expect-version", help="fail unless this is the version being built")
expected = parser.parse_args().expect_version
if expected not in (None, VERSION):
    parser.error(f"expected version {expected}, but build.py has {VERSION}")


def link(uid, modifiers=0):
    return {"destinationuid": uid, "modifiers": modifiers, "modifiersubtext": "", "vitoclose": False}


def script_action(uid, scriptfile):
    return {
        "uid": uid,
        "type": "alfred.workflow.action.script",
        "version": 2,
        "config": {
            "type": 8,  # external script file
            "scriptfile": scriptfile,
            "script": "",
            "scriptargtype": 1,  # argv
            "escaping": 0,
            "concurrently": False,
        },
    }


info = {
    "name": "Sesh",
    "bundleid": "com.kloudwrangler.sesh",
    "version": VERSION,
    "createdby": "Aldo Perez",
    "description": "Connect to sesh sessions in Rex or another terminal",
    "category": "Productivity",
    "disabled": False,
    "webaddress": "https://github.com/kloudwrangler/alfred-sesh",
    "readme": (ROOT / "README.md").read_text(),
    "objects": [
        {
            "uid": LIST,
            "type": "alfred.workflow.input.scriptfilter",
            "version": 3,
            "config": {
                "keyword": "{var:keyword}",
                "title": "Sesh",
                "subtext": "Connect to a session",
                "runningsubtext": "Loading sessions…",
                "type": 8,  # external script file
                "scriptfile": "scripts/list.sh",
                "script": "",
                "scriptargtype": 1,  # argv
                "escaping": 0,
                "argumenttype": 1,  # optional
                "argumenttrimmode": 0,
                "argumenttreatemptyqueryasnil": True,
                "withspace": True,
                "alfredfiltersresults": True,
                "alfredfiltersresultsmatchmode": 2,
                "queuemode": 1,
                "queuedelaymode": 0,
                "queuedelaycustom": 3,
                "queuedelayimmediatelyinitially": True,
            },
        },
        script_action(CONNECT, "scripts/connect.sh"),
        {
            "uid": CONFIRM_KILL,
            "type": "alfred.workflow.input.scriptfilter",
            "version": 3,
            "config": {
                "keyword": "",  # only reachable from the session list
                "title": "Kill session",
                "subtext": "",
                "runningsubtext": "",
                "type": 8,
                "scriptfile": "scripts/confirm-kill.sh",
                "script": "",
                "scriptargtype": 1,
                "escaping": 0,
                "argumenttype": 2,  # none
                "argumenttrimmode": 0,
                "argumenttreatemptyqueryasnil": True,
                "withspace": False,
                "alfredfiltersresults": False,
                "alfredfiltersresultsmatchmode": 0,
                "queuemode": 1,
                "queuedelaymode": 0,
                "queuedelaycustom": 3,
                "queuedelayimmediatelyinitially": True,
            },
        },
        script_action(KILL, "scripts/kill.sh"),
        {
            "uid": NOTIFY,
            "type": "alfred.workflow.output.notification",
            "version": 1,
            "config": {
                "title": "Sesh: something went wrong",
                "text": "{query}",
                "onlyshowifquerypopulated": True,
                "lastpathcomponent": False,
                "removeextension": False,
            },
        },
    ],
    "connections": {
        LIST: [link(CONNECT), link(CONFIRM_KILL, CMD)],
        CONNECT: [link(NOTIFY)],
        CONFIRM_KILL: [link(KILL)],
        KILL: [link(NOTIFY)],
    },
    "uidata": {
        LIST: {"xpos": 50, "ypos": 50},
        CONNECT: {"xpos": 275, "ypos": 50},
        CONFIRM_KILL: {"xpos": 275, "ypos": 200},
        KILL: {"xpos": 500, "ypos": 200},
        NOTIFY: {"xpos": 725, "ypos": 50},
    },
    "userconfigurationconfig": [
        {
            "type": "textfield",
            "variable": "keyword",
            "label": "Keyword",
            "description": "Lists your sesh sessions.",
            "config": {"default": "sesh", "placeholder": "sesh", "required": True, "trim": True},
        },
        {
            "type": "filepicker",
            "variable": "terminal_app",
            "label": "Terminal app",
            "description": "Brought to the front after connecting.",
            "config": {
                "default": "/Applications/Rex.app",
                "filtermode": 2,  # files and folders
                "placeholder": "/Applications/Rex.app",
                "required": True,
            },
        },
    ],
}

(SRC / "info.plist").write_bytes(plistlib.dumps(info))
OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(SRC.rglob("*")):
        if f.is_file() and f.name != ".DS_Store":
            z.write(f, f.relative_to(SRC))
print(OUT)

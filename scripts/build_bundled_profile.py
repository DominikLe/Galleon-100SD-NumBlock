import json
import os
import shutil
import uuid
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = str(REPO_ROOT / "de.galleon.numblock.sdPlugin")
OUT_PROFILE = os.path.join(PLUGIN_DIR, "GalleonNumBlock.streamDeckProfile")

VERSION = "1.4.0.0"
PROFILE_UUID = "8A7E9B10-4D2C-4F1A-9E3B-1C2D3E4F5A6B"
PAGE_ID = "3eb7a2d2-cdb4-437c-9408-5a0e40ae1dc0"
DEFAULT_PAGE_ID = "7c91f2a4-8b10-4e3a-9d42-6a1f3c5e8b20"


def make_action(name, action_uuid, settings):
    return {
        "ActionID": str(uuid.uuid5(uuid.NAMESPACE_DNS, f"de.galleon.numblock.{action_uuid}.{json.dumps(settings, sort_keys=True)}")),
        "LinkedTitle": True,
        "Name": name,
        "Plugin": {
            "Name": "Galleon NumBlock",
            "UUID": "de.galleon.numblock",
            "Version": VERSION,
        },
        "Resources": None,
        "Settings": settings,
        "State": 0,
        "States": [
            {
                "FontFamily": "",
                "FontSize": 12,
                "FontStyle": "",
                "FontUnderline": False,
                "OutlineThickness": 2,
                "ShowTitle": False,
                "TitleAlignment": "bottom",
                "TitleColor": "#ffffff",
            }
        ],
        "UUID": action_uuid,
    }


def num_key(key_id):
    return make_action(
        "NumBlock Taste",
        "de.galleon.numblock.key",
        {
            "autoNumLock": True,
            "doubleClickKey": "none",
            "doubleClickMs": 260,
            "holdKey": "none",
            "holdMs": 350,
            "key": key_id,
            "profileName": "",
            "profilePage": -1,
            "repeatOnHold": True,
            "useBuiltinIcon": True,
        },
    )


enter_action = make_action(
    "Enter / Multifunktion",
    "de.galleon.numblock.enter",
    {
        "doubleClickKey": "none",
        "doubleClickMs": 260,
        "holdKey": "profile_back",
        "holdMs": 350,
        "key": "enter",
        "profileName": "",
        "profilePage": -1,
        "repeatOnHold": True,
        "useBuiltinIcon": True,
    },
)

dial_left = make_action(
    "Rechenzeichen-Dial",
    "de.galleon.numblock.dial",
    {
        "bgOpacity": 65,
        "debounceMs": 180,
        "leftKey": "add",
        "preset": "plus_minus",
        "pressKey": "equals",
        "profileName": "",
        "profilePage": -1,
        "rightKey": "subtract",
        "useBuiltinIcon": True,
    },
)

dial_right = make_action(
    "Rechenzeichen-Dial",
    "de.galleon.numblock.dial",
    {
        "bgOpacity": 65,
        "debounceMs": 180,
        "leftKey": "multiply",
        "preset": "mul_div",
        "pressKey": "esc",
        "profileName": "",
        "profilePage": -1,
        "rightKey": "divide",
        "useBuiltinIcon": True,
    },
)

page_manifest = {
    "Controllers": [
        {
            "Actions": {"0,0": dial_left, "1,0": dial_right},
            "Routers": {"0,0": "0,0", "1,0": "1,0"},
            "Type": "Encoder",
        },
        {
            "Actions": {
                "0,0": num_key("num_7"),
                "1,0": num_key("num_8"),
                "2,0": num_key("num_9"),
                "0,1": num_key("num_4"),
                "1,1": num_key("num_5"),
                "2,1": num_key("num_6"),
                "0,2": num_key("num_1"),
                "1,2": num_key("num_2"),
                "2,2": num_key("num_3"),
                "0,3": num_key("num_0"),
                "1,3": num_key("decimal"),
                "2,3": enter_action,
            },
            "Type": "Keypad",
        },
    ],
    "Icon": "",
    "Name": "NumBlock",
}

default_page_manifest = {
    "Controllers": [
        {"Actions": None, "Type": "Encoder"},
        {"Actions": None, "Type": "Keypad"},
    ],
    "Icon": "",
    "Name": "",
}

root_manifest = {
    "Device": {"Model": "GRETSCH", "UUID": ""},
    "Name": "GalleonNumBlock",
    "Pages": {
        "Current": PAGE_ID,
        "Default": DEFAULT_PAGE_ID,
        "Pages": [PAGE_ID],
    },
    "Version": "3.0",
}

stage = str(REPO_ROOT / "_profile_stage")
if os.path.exists(stage):
    shutil.rmtree(stage)

sd_root = os.path.join(stage, f"{PROFILE_UUID}.sdProfile")
page_dst = os.path.join(sd_root, "Profiles", PAGE_ID.upper())
def_dst = os.path.join(sd_root, "Profiles", DEFAULT_PAGE_ID.upper())
os.makedirs(os.path.join(sd_root, "Images"), exist_ok=True)
os.makedirs(os.path.join(page_dst, "Images"), exist_ok=True)
os.makedirs(os.path.join(def_dst, "Images"), exist_ok=True)

with open(os.path.join(sd_root, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(root_manifest, f, separators=(",", ":"))
with open(os.path.join(page_dst, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(page_manifest, f, separators=(",", ":"))
with open(os.path.join(def_dst, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(default_page_manifest, f, separators=(",", ":"))

if os.path.exists(OUT_PROFILE):
    os.remove(OUT_PROFILE)

with zipfile.ZipFile(OUT_PROFILE, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(stage):
        for fn in files:
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, stage).replace("\\", "/")
            zf.write(full, rel)

shutil.rmtree(stage)
print("Built clean universal profile:", OUT_PROFILE, f"({os.path.getsize(OUT_PROFILE)/1024:.1f} KB)")

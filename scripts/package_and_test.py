import base64
import hashlib
import json
import os
import socket
import struct
import subprocess
import threading
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_FOLDER = str(REPO_ROOT / "de.galleon.numblock.sdPlugin")
DIST_DIR = REPO_ROOT / "dist"
DIST_DIR.mkdir(exist_ok=True)
OUT_PKG = str(DIST_DIR / "GalleonNumBlock.streamDeckPlugin")

with open(os.path.join(PLUGIN_FOLDER, "manifest.json"), "r", encoding="utf-8") as f:
    manifest = json.load(f)
with open(os.path.join(PLUGIN_FOLDER, "layouts", "dial.json"), "r", encoding="utf-8") as f:
    layout = json.load(f)

for key in ["Icon", "CategoryIcon"]:
    p = os.path.join(PLUGIN_FOLDER, manifest[key] + ".png")
    assert os.path.exists(p), f"Missing {p}"

assert os.path.exists(os.path.join(PLUGIN_FOLDER, manifest["CodePathWin"])), "Missing exe"
for act in manifest["Actions"]:
    assert os.path.exists(os.path.join(PLUGIN_FOLDER, act["Icon"] + ".png")), f"Missing {act['Icon']}"
    if "PropertyInspectorPath" in act:
        assert os.path.exists(os.path.join(PLUGIN_FOLDER, act["PropertyInspectorPath"])), f"Missing {act['PropertyInspectorPath']}"
    for st in act["States"]:
        assert os.path.exists(os.path.join(PLUGIN_FOLDER, st["Image"] + ".png")), f"Missing {st['Image']}"
    if "Encoder" in act and "layout" in act["Encoder"]:
        assert os.path.exists(os.path.join(PLUGIN_FOLDER, act["Encoder"]["layout"])), "Missing encoder layout"
for prof in manifest.get("Profiles", []):
    assert os.path.exists(os.path.join(PLUGIN_FOLDER, prof["Name"] + ".streamDeckProfile")), f"Missing profile {prof['Name']}"

for loc_file in ("en.json", "de.json"):
    loc_path = os.path.join(PLUGIN_FOLDER, loc_file)
    assert os.path.exists(loc_path), f"Missing localization {loc_path}"
    with open(loc_path, "r", encoding="utf-8") as f:
        loc_data = json.load(f)
    for act in manifest["Actions"]:
        assert act["UUID"] in loc_data, f"Missing {act['UUID']} in {loc_file}"

assert os.path.exists(os.path.join(PLUGIN_FOLDER, "ui", "i18n.js")), "Missing ui/i18n.js"
for localized_icon in ("enter_hold_profile", "enter_hold_profile_de", "decimal", "decimal_de"):
    assert os.path.exists(os.path.join(PLUGIN_FOLDER, "imgs", "keys", f"{localized_icon}@2x.png")), f"Missing {localized_icon}@2x.png"

print("Manifest, localization & asset validation: OK")

received = []

def recv_ws_frame(conn):
    hdr = conn.recv(2)
    if len(hdr) < 2:
        return None
    length = hdr[1] & 0x7F
    masked = (hdr[1] & 0x80) != 0
    if length == 126:
        length = struct.unpack("!H", conn.recv(2))[0]
    elif length == 127:
        length = struct.unpack("!Q", conn.recv(8))[0]
    mask = conn.recv(4) if masked else b""
    data = bytearray()
    while len(data) < length:
        chunk = conn.recv(length - len(data))
        if not chunk:
            break
        data.extend(chunk)
    if masked:
        for i in range(len(data)):
            data[i] ^= mask[i % 4]
    return bytes(data).decode("utf-8", errors="replace")

def send_ws_frame(conn, text):
    payload = text.encode("utf-8")
    frame = bytearray([0x81])
    n = len(payload)
    if n < 126:
        frame.append(n)
    elif n < 65536:
        frame.append(126)
        frame.extend(struct.pack("!H", n))
    else:
        frame.append(127)
        frame.extend(struct.pack("!Q", n))
    frame.extend(payload)
    conn.sendall(bytes(frame))

def run_ws_test(lang_code):
    received = []
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.bind(("127.0.0.1", 0))
    port = srv.getsockname()[1]
    srv.listen(1)
    srv.settimeout(5)

    def server_thread():
        conn, _ = srv.accept()
        conn.settimeout(5)
        req = conn.recv(4096).decode("utf-8", errors="replace")
        key = ""
        for line in req.splitlines():
            if line.lower().startswith("sec-websocket-key:"):
                key = line.split(":", 1)[1].strip()
        accept = base64.b64encode(hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest()).decode()
        resp = (
            "HTTP/1.1 101 Switching Protocols\r\n"
            "Upgrade: websocket\r\n"
            "Connection: Upgrade\r\n"
            f"Sec-WebSocket-Accept: {accept}\r\n\r\n"
        )
        conn.sendall(resp.encode())

        received.append(json.loads(recv_ws_frame(conn)))

        send_ws_frame(conn, json.dumps({
            "event": "willAppear", "action": "de.galleon.numblock.key", "context": "ctx-key",
            "payload": {"settings": {"key": "decimal"}}
        }))
        received.append(json.loads(recv_ws_frame(conn)))

        send_ws_frame(conn, json.dumps({
            "event": "willAppear", "action": "de.galleon.numblock.enter", "context": "ctx-enter",
            "payload": {"settings": {}}
        }))
        received.append(json.loads(recv_ws_frame(conn)))

        send_ws_frame(conn, json.dumps({
            "event": "willAppear", "action": "de.galleon.numblock.dial", "context": "ctx-dial",
            "payload": {"settings": {"preset": "mul_div", "bgOpacity": 50}}
        }))
        received.append(json.loads(recv_ws_frame(conn)))

        conn.close()
        srv.close()

    t = threading.Thread(target=server_thread, daemon=True)
    t.start()

    exe_path = os.path.join(PLUGIN_FOLDER, "bin", "GalleonNumBlock.exe")
    info_payload = json.dumps({"application": {"language": lang_code}})
    proc = subprocess.Popen([exe_path, "-port", str(port), "-pluginUUID", "TEST-UUID", "-registerEvent", "registerPlugin", "-info", info_payload])
    t.join(timeout=6)
    proc.terminate()
    proc.wait(timeout=3)

    assert len(received) == 4, f"[{lang_code}] Expected 4 messages, got {len(received)}"
    assert received[0]["event"] == "registerPlugin" and received[0]["uuid"] == "TEST-UUID"
    assert received[1]["event"] == "setImage" and received[1]["context"] == "ctx-key" and received[1]["payload"]["image"].startswith("data:image/png;base64,")
    assert received[2]["event"] == "setImage" and received[2]["context"] == "ctx-enter" and received[2]["payload"]["image"].startswith("data:image/png;base64,")
    assert received[3]["event"] == "setFeedback" and received[3]["context"] == "ctx-dial" and received[3]["payload"]["bg"].startswith("data:image/png;base64,")
    return received

res_en = run_ws_test("en")
res_de = run_ws_test("de")
assert res_en[1]["payload"]["image"] != res_de[1]["payload"]["image"], "Expected different decimal icons for EN vs DE"
assert res_en[2]["payload"]["image"] != res_de[2]["payload"]["image"], "Expected different enter hold icons for EN vs DE"
print("Live WebSocket handshake & EN/DE icon/feedback test: OK (all assertions passed)")

if os.path.exists(OUT_PKG):
    os.remove(OUT_PKG)

file_count = 0
with zipfile.ZipFile(OUT_PKG, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(PLUGIN_FOLDER):
        for fn in files:
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, str(REPO_ROOT)).replace("\\", "/")
            zf.write(full, rel)
            file_count += 1

size_kb = os.path.getsize(OUT_PKG) / 1024
print(f"Packaged: {OUT_PKG} ({file_count} files, {size_kb:.1f} KB)")

using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.IO;
using System.Net.WebSockets;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using System.Threading.Tasks;
using System.Web.Script.Serialization;

namespace GalleonNumBlock
{
    internal static class NativeInput
    {
        private const uint INPUT_KEYBOARD = 1;
        private const uint KEYEVENTF_EXTENDEDKEY = 0x0001;
        private const uint KEYEVENTF_KEYUP = 0x0002;
        private const uint KEYEVENTF_UNICODE = 0x0004;

        private const ushort VK_BACK = 0x08;
        private const ushort VK_TAB = 0x09;
        private const ushort VK_RETURN = 0x0D;
        private const ushort VK_ESCAPE = 0x1B;
        private const ushort VK_DELETE = 0x2E;
        private const ushort VK_NUMPAD0 = 0x60;
        private const ushort VK_NUMPAD1 = 0x61;
        private const ushort VK_NUMPAD2 = 0x62;
        private const ushort VK_NUMPAD3 = 0x63;
        private const ushort VK_NUMPAD4 = 0x64;
        private const ushort VK_NUMPAD5 = 0x65;
        private const ushort VK_NUMPAD6 = 0x66;
        private const ushort VK_NUMPAD7 = 0x67;
        private const ushort VK_NUMPAD8 = 0x68;
        private const ushort VK_NUMPAD9 = 0x69;
        private const ushort VK_MULTIPLY = 0x6A;
        private const ushort VK_ADD = 0x6B;
        private const ushort VK_SUBTRACT = 0x6D;
        private const ushort VK_DECIMAL = 0x6E;
        private const ushort VK_DIVIDE = 0x6F;
        private const ushort VK_NUMLOCK = 0x90;

        [StructLayout(LayoutKind.Sequential)]
        private struct INPUT
        {
            public uint type;
            public INPUTUNION u;
        }

        [StructLayout(LayoutKind.Explicit)]
        private struct INPUTUNION
        {
            [FieldOffset(0)] public MOUSEINPUT mi;
            [FieldOffset(0)] public KEYBDINPUT ki;
            [FieldOffset(0)] public HARDWAREINPUT hi;
        }

        [StructLayout(LayoutKind.Sequential)]
        private struct MOUSEINPUT
        {
            public int dx;
            public int dy;
            public uint mouseData;
            public uint dwFlags;
            public uint time;
            public IntPtr dwExtraInfo;
        }

        [StructLayout(LayoutKind.Sequential)]
        private struct KEYBDINPUT
        {
            public ushort wVk;
            public ushort wScan;
            public uint dwFlags;
            public uint time;
            public IntPtr dwExtraInfo;
        }

        [StructLayout(LayoutKind.Sequential)]
        private struct HARDWAREINPUT
        {
            public uint uMsg;
            public ushort wParamL;
            public ushort wParamH;
        }

        [DllImport("user32.dll", SetLastError = true)]
        private static extern uint SendInput(uint nInputs, INPUT[] pInputs, int cbSize);

        [DllImport("user32.dll")]
        private static extern uint MapVirtualKey(uint uCode, uint uMapType);

        [DllImport("user32.dll")]
        private static extern short GetKeyState(int nVirtKey);

        private static void TapVk(ushort vk, bool extended)
        {
            ushort scan = (ushort)MapVirtualKey(vk, 0);
            uint ext = extended ? KEYEVENTF_EXTENDEDKEY : 0u;
            var inputs = new INPUT[2];
            inputs[0].type = INPUT_KEYBOARD;
            inputs[0].u.ki = new KEYBDINPUT { wVk = vk, wScan = scan, dwFlags = ext };
            inputs[1].type = INPUT_KEYBOARD;
            inputs[1].u.ki = new KEYBDINPUT { wVk = vk, wScan = scan, dwFlags = ext | KEYEVENTF_KEYUP };
            SendInput((uint)inputs.Length, inputs, Marshal.SizeOf(typeof(INPUT)));
        }

        private static void TapUnicode(char ch)
        {
            var inputs = new INPUT[2];
            inputs[0].type = INPUT_KEYBOARD;
            inputs[0].u.ki = new KEYBDINPUT { wVk = 0, wScan = (ushort)ch, dwFlags = KEYEVENTF_UNICODE };
            inputs[1].type = INPUT_KEYBOARD;
            inputs[1].u.ki = new KEYBDINPUT { wVk = 0, wScan = (ushort)ch, dwFlags = KEYEVENTF_UNICODE | KEYEVENTF_KEYUP };
            SendInput((uint)inputs.Length, inputs, Marshal.SizeOf(typeof(INPUT)));
        }

        private static void EnsureNumLockOn()
        {
            if ((GetKeyState(VK_NUMLOCK) & 0x0001) == 0)
            {
                TapVk(VK_NUMLOCK, true);
            }
        }

        public static bool IsProfileAction(string actionId)
        {
            return actionId == "profile_back" || actionId == "profile_named" || actionId == "profile_numblock";
        }

        public static void SendKey(string keyId, bool autoNumLock)
        {
            if (string.IsNullOrEmpty(keyId) || keyId == "none" || IsProfileAction(keyId)) return;

            bool needsNumLock = keyId.StartsWith("num_") || keyId == "decimal";
            if (needsNumLock && autoNumLock)
            {
                EnsureNumLockOn();
            }

            switch (keyId)
            {
                case "num_0": TapVk(VK_NUMPAD0, false); break;
                case "num_1": TapVk(VK_NUMPAD1, false); break;
                case "num_2": TapVk(VK_NUMPAD2, false); break;
                case "num_3": TapVk(VK_NUMPAD3, false); break;
                case "num_4": TapVk(VK_NUMPAD4, false); break;
                case "num_5": TapVk(VK_NUMPAD5, false); break;
                case "num_6": TapVk(VK_NUMPAD6, false); break;
                case "num_7": TapVk(VK_NUMPAD7, false); break;
                case "num_8": TapVk(VK_NUMPAD8, false); break;
                case "num_9": TapVk(VK_NUMPAD9, false); break;
                case "decimal": TapVk(VK_DECIMAL, false); break;
                case "enter": TapVk(VK_RETURN, true); break;
                case "backspace": TapVk(VK_BACK, false); break;
                case "add": TapVk(VK_ADD, false); break;
                case "subtract": TapVk(VK_SUBTRACT, false); break;
                case "multiply": TapVk(VK_MULTIPLY, false); break;
                case "divide": TapVk(VK_DIVIDE, true); break;
                case "equals": TapUnicode('='); break;
                case "esc": TapVk(VK_ESCAPE, false); break;
                case "tab": TapVk(VK_TAB, false); break;
                case "delete": TapVk(VK_DELETE, true); break;
                case "numlock": TapVk(VK_NUMLOCK, true); break;
            }
        }
    }

    internal class ContextState
    {
        public string Action = "";
        public string Device = "";
        public Dictionary<string, object> Settings = new Dictionary<string, object>();
        public Timer HoldTimer;
        public Timer RepeatTimer;
        public Timer DoubleClickTimer;
        public bool LongTriggered;
        public bool PendingDoubleClick;
        public bool SecondTapConsumed;
        public DateTime LastDialEventUtc = DateTime.MinValue;
        public readonly object Sync = new object();

        public string GetStr(string key, string def)
        {
            object v;
            if (Settings != null && Settings.TryGetValue(key, out v) && v != null)
            {
                string s = v.ToString();
                if (!string.IsNullOrEmpty(s)) return s;
            }
            return def;
        }

        public int GetInt(string key, int def)
        {
            object v;
            if (Settings != null && Settings.TryGetValue(key, out v) && v != null)
            {
                int n;
                if (int.TryParse(v.ToString(), out n)) return n;
            }
            return def;
        }

        public bool GetBool(string key, bool def)
        {
            object v;
            if (Settings != null && Settings.TryGetValue(key, out v) && v != null)
            {
                if (v is bool) return (bool)v;
                bool b;
                if (bool.TryParse(v.ToString(), out b)) return b;
            }
            return def;
        }

        public void StopHoldAndRepeatTimers()
        {
            if (HoldTimer != null) { HoldTimer.Dispose(); HoldTimer = null; }
            if (RepeatTimer != null) { RepeatTimer.Dispose(); RepeatTimer = null; }
        }

        public void StopAllTimers()
        {
            StopHoldAndRepeatTimers();
            if (DoubleClickTimer != null) { DoubleClickTimer.Dispose(); DoubleClickTimer = null; }
            PendingDoubleClick = false;
        }
    }

    internal class Program
    {
        private const string ACTION_KEY = "de.galleon.numblock.key";
        private const string ACTION_ENTER = "de.galleon.numblock.enter";
        private const string ACTION_DIAL = "de.galleon.numblock.dial";
        private const string ACTION_OPEN = "de.galleon.numblock.open";
        private const string BUNDLED_PROFILE_NAME = "GalleonNumBlock";

        private static ClientWebSocket _ws;
        private static string _pluginUuid = "";
        private static readonly SemaphoreSlim _sendLock = new SemaphoreSlim(1, 1);
        private static readonly JavaScriptSerializer _json = new JavaScriptSerializer();
        private static readonly ConcurrentDictionary<string, ContextState> _contexts = new ConcurrentDictionary<string, ContextState>();
        private static readonly ConcurrentDictionary<string, string> _imageCache = new ConcurrentDictionary<string, string>();
        private static string _pluginDir;
        private static string _language = "en";

        private static void Main(string[] args)
        {
            _pluginDir = Path.GetFullPath(Path.Combine(AppDomain.CurrentDomain.BaseDirectory, ".."));
            if (!Directory.Exists(Path.Combine(_pluginDir, "imgs")))
            {
                _pluginDir = AppDomain.CurrentDomain.BaseDirectory;
            }

            string port = null, pluginUuid = null, registerEvent = null, infoJson = null;
            for (int i = 0; i < args.Length - 1; i++)
            {
                if (args[i] == "-port") port = args[i + 1];
                else if (args[i] == "-pluginUUID") pluginUuid = args[i + 1];
                else if (args[i] == "-registerEvent") registerEvent = args[i + 1];
                else if (args[i] == "-info") infoJson = args[i + 1];
            }

            _language = DetectLanguage(infoJson);

            if (string.IsNullOrEmpty(port) || string.IsNullOrEmpty(pluginUuid) || string.IsNullOrEmpty(registerEvent))
            {
                return;
            }

            _pluginUuid = pluginUuid;
            RunAsync(port, pluginUuid, registerEvent).GetAwaiter().GetResult();
        }

        private static string DetectLanguage(string infoJson)
        {
            if (string.IsNullOrEmpty(infoJson)) return "en";
            try
            {
                var info = _json.DeserializeObject(infoJson) as Dictionary<string, object>;
                if (info != null && info.ContainsKey("application"))
                {
                    var app = info["application"] as Dictionary<string, object>;
                    string lang = GetString(app, "language");
                    if (!string.IsNullOrEmpty(lang) && lang.StartsWith("de", StringComparison.OrdinalIgnoreCase))
                    {
                        return "de";
                    }
                }
            }
            catch
            {
                // Default to English on parse error
            }
            return "en";
        }

        private static async Task RunAsync(string port, string pluginUuid, string registerEvent)
        {
            _ws = new ClientWebSocket();
            await _ws.ConnectAsync(new Uri("ws://127.0.0.1:" + port), CancellationToken.None);

            await SendJsonAsync(new Dictionary<string, object>
            {
                { "event", registerEvent },
                { "uuid", pluginUuid }
            });

            var buffer = new byte[65536];
            var ms = new MemoryStream();

            while (_ws.State == WebSocketState.Open)
            {
                var result = await _ws.ReceiveAsync(new ArraySegment<byte>(buffer), CancellationToken.None);
                if (result.MessageType == WebSocketMessageType.Close)
                {
                    break;
                }
                ms.Write(buffer, 0, result.Count);
                if (result.EndOfMessage)
                {
                    string raw = Encoding.UTF8.GetString(ms.ToArray());
                    ms.SetLength(0);
                    try
                    {
                        HandleMessage(raw);
                    }
                    catch
                    {
                        // Keep event loop alive
                    }
                }
            }
        }

        private static async Task SendJsonAsync(object obj)
        {
            if (_ws == null || _ws.State != WebSocketState.Open) return;
            string payload = _json.Serialize(obj);
            byte[] bytes = Encoding.UTF8.GetBytes(payload);
            await _sendLock.WaitAsync();
            try
            {
                if (_ws.State == WebSocketState.Open)
                {
                    await _ws.SendAsync(new ArraySegment<byte>(bytes), WebSocketMessageType.Text, true, CancellationToken.None);
                }
            }
            finally
            {
                _sendLock.Release();
            }
        }

        private static void FireAndForget(Task task)
        {
            if (task != null)
            {
                task.ContinueWith(t => { var ignored = t.Exception; }, TaskContinuationOptions.OnlyOnFaulted);
            }
        }

        private static void ExecuteAction(ContextState st, string actionId, bool autoNumLock)
        {
            if (string.IsNullOrEmpty(actionId) || actionId == "none") return;

            if (actionId == "profile_back")
            {
                int page = st.GetInt("profilePage", -1);
                SwitchProfile(st.Device, null, page);
                return;
            }

            if (actionId == "profile_numblock")
            {
                int page = st.GetInt("profilePage", -1);
                SwitchProfile(st.Device, BUNDLED_PROFILE_NAME, page);
                return;
            }

            if (actionId == "profile_named")
            {
                string profileName = st.GetStr("profileName", "");
                int page = st.GetInt("profilePage", -1);
                SwitchProfile(st.Device, string.IsNullOrEmpty(profileName) ? null : profileName, page);
                return;
            }

            NativeInput.SendKey(actionId, autoNumLock);
        }

        private static void SwitchProfile(string deviceId, string profileName, int page)
        {
            if (string.IsNullOrEmpty(deviceId)) return;
            var payload = new Dictionary<string, object>();
            if (!string.IsNullOrEmpty(profileName))
            {
                payload["profile"] = profileName;
            }
            if (page >= 0)
            {
                payload["page"] = page;
            }

            FireAndForget(SendJsonAsync(new Dictionary<string, object>
            {
                { "event", "switchToProfile" },
                { "context", _pluginUuid },
                { "device", deviceId },
                { "payload", payload }
            }));
        }

        private static void HandleMessage(string raw)
        {
            var msg = _json.DeserializeObject(raw) as Dictionary<string, object>;
            if (msg == null) return;

            string ev = GetString(msg, "event");
            string context = GetString(msg, "context");
            string action = GetString(msg, "action");
            string device = GetString(msg, "device");
            var payload = msg.ContainsKey("payload") ? msg["payload"] as Dictionary<string, object> : null;

            if (string.IsNullOrEmpty(context)) return;

            switch (ev)
            {
                case "willAppear":
                {
                    var st = _contexts.GetOrAdd(context, _ => new ContextState());
                    st.Action = action;
                    if (!string.IsNullOrEmpty(device)) st.Device = device;
                    if (payload != null && payload.ContainsKey("settings"))
                    {
                        st.Settings = payload["settings"] as Dictionary<string, object> ?? new Dictionary<string, object>();
                    }
                    UpdateVisuals(context, st);
                    break;
                }
                case "didReceiveSettings":
                {
                    var st = _contexts.GetOrAdd(context, _ => new ContextState());
                    if (!string.IsNullOrEmpty(action)) st.Action = action;
                    if (!string.IsNullOrEmpty(device)) st.Device = device;
                    if (payload != null && payload.ContainsKey("settings"))
                    {
                        st.Settings = payload["settings"] as Dictionary<string, object> ?? new Dictionary<string, object>();
                    }
                    UpdateVisuals(context, st);
                    break;
                }
                case "willDisappear":
                {
                    ContextState removed;
                    if (_contexts.TryRemove(context, out removed))
                    {
                        lock (removed.Sync) { removed.StopAllTimers(); }
                    }
                    break;
                }
                case "keyDown":
                {
                    ContextState st;
                    if (_contexts.TryGetValue(context, out st))
                    {
                        if (!string.IsNullOrEmpty(device)) st.Device = device;
                        HandleKeyDown(st);
                    }
                    break;
                }
                case "keyUp":
                {
                    ContextState st;
                    if (_contexts.TryGetValue(context, out st))
                    {
                        if (!string.IsNullOrEmpty(device)) st.Device = device;
                        HandleKeyUp(st);
                    }
                    break;
                }
                case "dialRotate":
                {
                    ContextState st;
                    if (_contexts.TryGetValue(context, out st) && payload != null)
                    {
                        if (!string.IsNullOrEmpty(device)) st.Device = device;
                        int ticks = 0;
                        if (payload.ContainsKey("ticks") && payload["ticks"] != null)
                        {
                            int.TryParse(payload["ticks"].ToString(), out ticks);
                        }
                        HandleDialRotate(st, ticks);
                    }
                    break;
                }
                case "dialDown":
                {
                    ContextState st;
                    if (_contexts.TryGetValue(context, out st))
                    {
                        if (!string.IsNullOrEmpty(device)) st.Device = device;
                        HandleDialDown(st);
                    }
                    break;
                }
            }
        }

        private static void GetKeyConfig(ContextState st, out string primaryKey, out string doubleClickKey, out string holdKey, out int holdMs, out int doubleClickMs, out bool repeatOnHold, out bool autoNumLock)
        {
            autoNumLock = st.GetBool("autoNumLock", true);
            holdMs = Math.Max(150, st.GetInt("holdMs", 350));
            doubleClickMs = Math.Max(120, st.GetInt("doubleClickMs", 260));
            repeatOnHold = st.GetBool("repeatOnHold", true);

            if (st.Action == ACTION_OPEN)
            {
                primaryKey = "profile_numblock";
                doubleClickKey = "none";
                holdKey = "none";
            }
            else if (st.Action == ACTION_ENTER)
            {
                primaryKey = st.GetStr("key", "enter");
                doubleClickKey = st.GetStr("doubleClickKey", "none");
                holdKey = st.GetStr("holdKey", "profile_back");
            }
            else
            {
                primaryKey = st.GetStr("key", "num_5");
                doubleClickKey = st.GetStr("doubleClickKey", "none");
                holdKey = st.GetStr("holdKey", "none");
            }
        }

        private static void HandleKeyDown(ContextState st)
        {
            lock (st.Sync)
            {
                string primaryKey, doubleClickKey, holdKey;
                int holdMs, doubleClickMs;
                bool repeatOnHold, autoNumLock;
                GetKeyConfig(st, out primaryKey, out doubleClickKey, out holdKey, out holdMs, out doubleClickMs, out repeatOnHold, out autoNumLock);

                // If second tap arrives inside double-click window -> fire doubleClickKey immediately
                if (st.PendingDoubleClick && doubleClickKey != "none")
                {
                    st.StopAllTimers();
                    st.SecondTapConsumed = true;
                    ExecuteAction(st, doubleClickKey, autoNumLock);
                    return;
                }

                st.StopHoldAndRepeatTimers();
                st.LongTriggered = false;
                st.SecondTapConsumed = false;

                bool hasHold = holdKey != "none";
                bool hasDouble = doubleClickKey != "none";

                if (!hasHold && !hasDouble)
                {
                    // Instant trigger on keyDown for snappy typing
                    ExecuteAction(st, primaryKey, autoNumLock);
                    if (repeatOnHold && !NativeInput.IsProfileAction(primaryKey))
                    {
                        st.RepeatTimer = new Timer(_ =>
                        {
                            ExecuteAction(st, primaryKey, autoNumLock);
                        }, null, 420, 75);
                    }
                }
                else if (hasHold)
                {
                    // Start hold timer; if held past holdMs, fire holdKey
                    st.HoldTimer = new Timer(_ =>
                    {
                        lock (st.Sync)
                        {
                            st.LongTriggered = true;
                            ExecuteAction(st, holdKey, autoNumLock);
                            if (repeatOnHold && !NativeInput.IsProfileAction(holdKey))
                            {
                                st.RepeatTimer = new Timer(__ =>
                                {
                                    ExecuteAction(st, holdKey, autoNumLock);
                                }, null, 180, 85);
                            }
                        }
                    }, null, holdMs, Timeout.Infinite);
                }
            }
        }

        private static void HandleKeyUp(ContextState st)
        {
            lock (st.Sync)
            {
                st.StopHoldAndRepeatTimers();

                if (st.SecondTapConsumed)
                {
                    st.SecondTapConsumed = false;
                    return;
                }

                string primaryKey, doubleClickKey, holdKey;
                int holdMs, doubleClickMs;
                bool repeatOnHold, autoNumLock;
                GetKeyConfig(st, out primaryKey, out doubleClickKey, out holdKey, out holdMs, out doubleClickMs, out repeatOnHold, out autoNumLock);

                bool hasHold = holdKey != "none";
                bool hasDouble = doubleClickKey != "none";

                if (st.LongTriggered)
                {
                    st.LongTriggered = false;
                    return;
                }

                if (hasDouble)
                {
                    // Wait doubleClickMs to see if a second tap arrives
                    st.PendingDoubleClick = true;
                    st.DoubleClickTimer = new Timer(_ =>
                    {
                        lock (st.Sync)
                        {
                            if (!st.PendingDoubleClick) return;
                            st.PendingDoubleClick = false;
                            if (st.DoubleClickTimer != null) { st.DoubleClickTimer.Dispose(); st.DoubleClickTimer = null; }
                            ExecuteAction(st, primaryKey, autoNumLock);
                        }
                    }, null, doubleClickMs, Timeout.Infinite);
                }
                else if (hasHold)
                {
                    // No double-click configured -> fire primaryKey immediately on release
                    ExecuteAction(st, primaryKey, autoNumLock);
                }
            }
        }

        private static void HandleDialRotate(ContextState st, int ticks)
        {
            if (ticks == 0) return;

            string preset = st.GetStr("preset", "plus_minus");
            string leftKey, rightKey;
            ResolveDialKeys(st, preset, out leftKey, out rightKey);

            int debounceMs = Math.Max(0, st.GetInt("debounceMs", 180));
            bool autoNumLock = st.GetBool("autoNumLock", true);
            string targetKey = ticks < 0 ? leftKey : rightKey;

            lock (st.Sync)
            {
                if (debounceMs > 0)
                {
                    var now = DateTime.UtcNow;
                    if ((now - st.LastDialEventUtc).TotalMilliseconds < debounceMs)
                    {
                        return;
                    }
                    st.LastDialEventUtc = now;
                    ExecuteAction(st, targetKey, autoNumLock);
                }
                else
                {
                    int count = Math.Min(Math.Abs(ticks), 5);
                    for (int i = 0; i < count; i++)
                    {
                        ExecuteAction(st, targetKey, autoNumLock);
                    }
                }
            }
        }

        private static void HandleDialDown(ContextState st)
        {
            string preset = st.GetStr("preset", "plus_minus");
            string defaultPress = (preset == "mul_div") ? "esc" : "equals";
            string pressKey = st.GetStr("pressKey", defaultPress);
            bool autoNumLock = st.GetBool("autoNumLock", true);
            ExecuteAction(st, pressKey, autoNumLock);
        }

        private static void ResolveDialKeys(ContextState st, string preset, out string leftKey, out string rightKey)
        {
            if (preset == "plus_minus")
            {
                leftKey = "add";
                rightKey = "subtract";
            }
            else if (preset == "mul_div")
            {
                leftKey = "multiply";
                rightKey = "divide";
            }
            else
            {
                leftKey = st.GetStr("leftKey", "add");
                rightKey = st.GetStr("rightKey", "subtract");
            }
        }

        private static void UpdateVisuals(string context, ContextState st)
        {
            bool useCustomIcon = st.GetBool("useBuiltinIcon", true);
            if (!useCustomIcon) return;

            if (st.Action == ACTION_ENTER || st.Action == ACTION_KEY)
            {
                string keyId = (st.Action == ACTION_ENTER) ? st.GetStr("key", "enter") : st.GetStr("key", "num_5");
                string holdKey = (st.Action == ACTION_ENTER) ? st.GetStr("holdKey", "profile_back") : st.GetStr("holdKey", "none");

                string imgName = keyId;
                if (keyId == "enter")
                {
                    if (holdKey == "profile_back" || holdKey == "profile_named" || holdKey == "profile_numblock")
                        imgName = (_language == "de") ? "enter_hold_profile_de" : "enter_hold_profile";
                    else if (holdKey == "backspace")
                        imgName = "enter_hold_back";
                    else
                        imgName = "enter";
                }
                else if (keyId == "decimal")
                {
                    imgName = (_language == "de") ? "decimal_de" : "decimal";
                }

                string dataUri = LoadImageDataUri(Path.Combine("imgs", "keys", imgName + "@2x.png"));
                if (dataUri != null)
                {
                    FireAndForget(SendJsonAsync(new Dictionary<string, object>
                    {
                        { "event", "setImage" },
                        { "context", context },
                        { "payload", new Dictionary<string, object> { { "image", dataUri }, { "target", 0 } } }
                    }));
                }
            }
            else if (st.Action == ACTION_DIAL)
            {
                string preset = st.GetStr("preset", "plus_minus");
                string defaultPress = (preset == "mul_div") ? "esc" : "equals";
                string pressKey = st.GetStr("pressKey", defaultPress);

                string prefix = (preset == "mul_div") ? "mul_div" : "plus_minus";
                string suffix = "";
                if (pressKey == "equals") suffix = "_eq";
                else if (pressKey == "esc") suffix = "_esc";
                else if (pressKey == "backspace") suffix = "_back";

                int bgOpacity = Math.Max(0, Math.Min(100, st.GetInt("bgOpacity", 65)));
                string dataUri = RenderDialDataUri(prefix + suffix, bgOpacity);
                if (dataUri != null)
                {
                    FireAndForget(SendJsonAsync(new Dictionary<string, object>
                    {
                        { "event", "setFeedback" },
                        { "context", context },
                        { "payload", new Dictionary<string, object> { { "bg", dataUri } } }
                    }));
                }
            }
        }

        private static string RenderDialDataUri(string dialBaseName, int bgOpacityPercent)
        {
            string cacheKey = "dial:" + dialBaseName + ":" + bgOpacityPercent;
            return _imageCache.GetOrAdd(cacheKey, _ =>
            {
                string fgPath = Path.Combine(_pluginDir, "imgs", "dials", "fg_" + dialBaseName + "@2x.png");
                if (!File.Exists(fgPath))
                {
                    return LoadImageDataUri(Path.Combine("imgs", "dials", dialBaseName + "@2x.png"));
                }

                const int W = 400;
                const int H = 200;
                using (var bmp = new Bitmap(W, H, PixelFormat.Format32bppArgb))
                using (var g = Graphics.FromImage(bmp))
                {
                    g.SmoothingMode = SmoothingMode.AntiAlias;
                    g.CompositingQuality = CompositingQuality.HighQuality;
                    g.Clear(Color.Transparent);

                    if (bgOpacityPercent > 0)
                    {
                        int fillAlpha = (int)Math.Round(bgOpacityPercent * 2.55);
                        int borderAlpha = (int)Math.Round(Math.Min(255, bgOpacityPercent * 1.6 + 35));
                        const int pad = 10;
                        const int radius = 26;
                        using (var path = CreateRoundedRectPath(new RectangleF(pad, pad, W - pad * 2, H - pad * 2), radius))
                        using (var brush = new SolidBrush(Color.FromArgb(fillAlpha, 22, 24, 30)))
                        using (var pen = new Pen(Color.FromArgb(borderAlpha, 110, 120, 140), 3f))
                        {
                            g.FillPath(brush, path);
                            g.DrawPath(pen, path);
                        }
                    }

                    using (var fg = Image.FromFile(fgPath))
                    {
                        g.DrawImage(fg, 0, 0, W, H);
                    }

                    using (var ms = new MemoryStream())
                    {
                        bmp.Save(ms, ImageFormat.Png);
                        return "data:image/png;base64," + Convert.ToBase64String(ms.ToArray());
                    }
                }
            });
        }

        private static GraphicsPath CreateRoundedRectPath(RectangleF rect, float radius)
        {
            float d = radius * 2f;
            var path = new GraphicsPath();
            path.AddArc(rect.X, rect.Y, d, d, 180, 90);
            path.AddArc(rect.Right - d, rect.Y, d, d, 270, 90);
            path.AddArc(rect.Right - d, rect.Bottom - d, d, d, 0, 90);
            path.AddArc(rect.X, rect.Bottom - d, d, d, 90, 90);
            path.CloseFigure();
            return path;
        }

        private static string LoadImageDataUri(string relativePath)
        {
            return _imageCache.GetOrAdd(relativePath, rp =>
            {
                string full = Path.Combine(_pluginDir, rp);
                if (!File.Exists(full)) return null;
                byte[] bytes = File.ReadAllBytes(full);
                return "data:image/png;base64," + Convert.ToBase64String(bytes);
            });
        }

        private static string GetString(Dictionary<string, object> d, string key)
        {
            object v;
            return (d != null && d.TryGetValue(key, out v) && v != null) ? v.ToString() : "";
        }
    }
}

"""nouez's Stop hook for spoken replies: py -3 -I speak.py <the plugin's data folder>

Runs after each reply of every session with the plugin, so it is kept small: loading server.py takes
about a second, this about a tenth of that. When no session has spoken replies on (no voice.json in
nouez's folder: nouez removes it once none is on), it exits before loading anything else; otherwise it hands its input to `server.py speak`
in the data folder, which reads this session's reply aloud when it has them on (and is the process
ended when a newer reply or "off" stops the reading). Windows only;
standard library only; always exits 0.
"""
import os
import sys
import time


def nouez_folder():
    """%LOCALAPPDATA%\\nouez as Windows knows it (server.py's dispatcher_dir), or None."""
    import ctypes
    from ctypes import wintypes

    class GUID(ctypes.Structure):
        _fields_ = [("a", wintypes.DWORD), ("b", wintypes.WORD), ("c", wintypes.WORD), ("d", ctypes.c_ubyte * 8)]

    local_appdata = GUID(0xF1B32785, 0x6FBA, 0x4FCF, (ctypes.c_ubyte * 8)(0x9D, 0x55, 0x7B, 0x8E, 0x7F, 0x15, 0x70, 0x91))
    path = ctypes.c_wchar_p()
    shell32, ole32 = ctypes.windll.shell32, ctypes.windll.ole32
    shell32.SHGetKnownFolderPath.argtypes = [ctypes.POINTER(GUID), wintypes.DWORD, wintypes.HANDLE,
                                             ctypes.POINTER(ctypes.c_wchar_p)]
    try:
        if shell32.SHGetKnownFolderPath(ctypes.byref(local_appdata), 0, None, ctypes.byref(path)) != 0:
            return None
        return os.path.join(path.value, "nouez")
    finally:
        ole32.CoTaskMemFree(path)


def main():
    since = time.time_ns()  # the reply's end, as near as can be: the newest reply's reading wins
    try:
        data = sys.stdin.buffer.read()
    except (OSError, AttributeError, ValueError):
        return 0
    if os.name != "nt" or len(sys.argv) != 2:
        return 0
    try:
        voice = os.path.join(nouez_folder(), "voice.json")
        if not os.path.isfile(voice):
            return 0
        import json
        import subprocess
        with open(voice, encoding="utf-8") as f:
            if not json.load(f).get("on"):
                return 0
    except (OSError, ValueError, TypeError, AttributeError, ImportError):
        return 0
    server = os.path.join(sys.argv[1], "app", "server.py")
    if os.path.isfile(server):
        try:
            subprocess.run([sys.executable, "-I", server, "speak", str(since)], input=data, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

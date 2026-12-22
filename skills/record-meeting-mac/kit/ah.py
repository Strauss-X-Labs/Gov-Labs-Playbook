#!/usr/bin/env python3
"""mac-record test kit V2 - controls the Audio Hijack 4 session "mac-record" from the shell.

Usage (run on the Mac, from Claude Code or a terminal):
  python3 ah.py preflight                 checks before the first test
  python3 ah.py start                     start the session
  python3 ah.py status                    running / stopped + seconds
  python3 ah.py stop                      stop and print the new recording files
  python3 ah.py relaunch                  quit + reopen Audio Hijack (resets the trial's 10-minute limit)
  python3 ah.py check <file> [seconds]    duration, channels, mean volume; fails if unreadable, silent or short
  python3 ah.py test t1                   start - status - stop
  python3 ah.py test t2 [seconds]         basic recording (default 120 s)
  python3 ah.py test t3                   SIGKILL after 60 s, files must survive
  python3 ah.py test t4 [seconds]         parallel with Timeless (start a Timeless recording by hand first)

Standard library only. The .ahcommand files next to this script are JavaScript because that is the only
language Audio Hijack's built-in scripting engine runs.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

KIT = Path(__file__).resolve().parent
AHCMD = KIT / "ahcommand"
INBOX = Path.home() / "ivrit-config" / "inbox"
STATUS = INBOX / ".ah-status"
DONE = INBOX / "done.log"
MARK = INBOX / ".ah-start-mark"
BUNDLE = "com.rogueamoeba.audiohijack"
APP = Path("/Applications/Audio Hijack.app")
PROC = "Audio Hijack"


# ---------- small helpers ----------
def sh(cmd, timeout=30):
    """run a command, return (code, stdout, stderr) - never raises"""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout.strip(), p.stderr.strip()
    except FileNotFoundError:
        return 127, "", f"not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"


def say(level, msg):
    print(f"{level:<5} {msg}")


def running(name=PROC):
    return sh(["pgrep", "-x", name])[0] == 0


def timeless_running():
    code, out, _ = sh(["pgrep", "-il", "timeless"])
    return out if code == 0 else ""


# Inputs the session expects besides the built-in mic and system audio. Override with AH_EXPECT_INPUTS="a,b" (empty = none).
EXPECT_INPUTS = [s.strip() for s in os.environ.get("AH_EXPECT_INPUTS", "Wireless Mic Rx").split(",") if s.strip()]


def input_devices():
    """names of the audio input devices macOS sees right now (ffmpeg avfoundation list)"""
    _, out, err = sh(["ffmpeg", "-hide_banner", "-f", "avfoundation", "-list_devices", "true", "-i", ""], timeout=5)
    text = out + "\n" + err
    part = text.split("AVFoundation audio devices:", 1)
    if len(part) < 2:
        return None
    return [re.sub(r"^\[[^\]]*\]\s*\[\d+\]\s*", "", ln).split("  [uid")[0].strip() for ln in part[1].splitlines() if "] [" in ln]


def missing_inputs():
    """expected inputs that are not connected. None when the device list could not be read"""
    devs = input_devices()
    if devs is None:
        return None
    return [e for e in EXPECT_INPUTS if not any(e.lower() in d.lower() for d in devs)]


def warn_missing_inputs():
    """warn only - the recording still starts (measured 2026-12-22: Audio Hijack records the other channels)"""
    miss = missing_inputs()
    if miss is None:
        say("WARN", "could not read the list of audio devices - cannot check the DJI")
    for m in (miss or []):
        say("WARN", f"input '{m}' is NOT connected - this recording will have no file for it. Connect it and restart if you need it.")
    return miss or []


def open_app(wait=4):
    if not running():
        sh(["open", "-b", BUNDLE])
        time.sleep(wait)
    return running()


SESSION_FILE = INBOX / ".ah-session"
SESSION_FULL, SESSION_NODJI = "mac-record", "mac-record-nodji"


def current_session():
    """the session ah.py started last (mac-record, or mac-record-nodji when the DJI was not connected)"""
    try:
        s = SESSION_FILE.read_text().strip()
    except OSError:
        return SESSION_FULL
    return s if s in (SESSION_FULL, SESSION_NODJI) else SESSION_FULL


def run_ahcommand(name):
    if current_session() == SESSION_NODJI and name.startswith("mac-record-") and "nodji" not in name:
        name = "mac-record-nodji-" + name[len("mac-record-"):]
    f = AHCMD / name
    if not f.exists():
        say("FAIL", f"missing {f}")
        return False
    return sh(["open", "-b", BUNDLE, str(f)])[0] == 0


def read_status(wait=5.0):
    """ask Audio Hijack for the session state. returns 'running 12' / 'stopped 0' / 'error: ...'"""
    INBOX.mkdir(parents=True, exist_ok=True)
    STATUS.unlink(missing_ok=True)
    run_ahcommand("mac-record-status.ahcommand")
    t0 = time.time()
    while time.time() - t0 < wait:
        if STATUS.exists() and STATUS.stat().st_size > 0:
            return STATUS.read_text().strip()
        time.sleep(0.2)
    return "error: no answer from Audio Hijack - is it running, and is 'Allow execution of external scripts' on?"


def done_lines():
    return DONE.read_text().splitlines() if DONE.exists() else []


def new_files_since_mark():
    """recording files written after the last start (fallback when fileDidEnd did not fire, e.g. after a kill)"""
    if not MARK.exists():
        return []
    t = MARK.stat().st_mtime
    return sorted(str(p) for p in INBOX.glob("*.mp4") if p.stat().st_mtime >= t - 1)


# ---------- commands ----------
def cmd_preflight():
    ok = True
    if APP.exists():
        _, ver, _ = sh(["defaults", "read", str(APP / "Contents/Info.plist"), "CFBundleShortVersionString"])
        say("PASS", f"Audio Hijack installed, version {ver}")
    else:
        say("FAIL", "Audio Hijack not found in /Applications"); ok = False
    _, mac, _ = sh(["sw_vers", "-productVersion"])
    _, chip, _ = sh(["sysctl", "-n", "machdep.cpu.brand_string"])
    say("INFO", f"macOS {mac}, {chip}")
    if shutil.which("ffprobe"):
        say("PASS", "ffprobe found")
    else:
        say("WARN", "ffprobe missing - run: brew install ffmpeg (needed by 'check')")
    say("PASS" if open_app() else "FAIL", "Audio Hijack is running" if running() else "Audio Hijack did not start")
    tl = timeless_running()
    say("WARN" if tl else "PASS", f"Timeless is running ({tl})" if tl else "Timeless is not running")
    # output device: BlackHole / Multi-Output breaks the volume keys
    out = ""
    if shutil.which("SwitchAudioSource"):
        out = sh(["SwitchAudioSource", "-c", "-t", "output"])[1]
    else:
        _, prof, _ = sh(["system_profiler", "SPAudioDataType"], timeout=60)
        dev = ""
        for line in prof.splitlines():
            if re.match(r"^ {8}\S.*:$", line):
                dev = line.strip().rstrip(":")
            if "Default Output Device: Yes" in line:
                out = dev; break
    say("INFO", f"default output device: {out or 'unknown'}")
    if re.search(r"multi-output|blackhole", out, re.I):
        say("WARN", "output goes through BlackHole / Multi-Output - volume keys will not work; switch the output to the speakers")
    # sleep settings - the DR assumes caffeinate is needed unless pmset says the Mac never sleeps
    _, pm, _ = sh(["pmset", "-g", "custom"])
    sleep_lines = [l.strip() for l in pm.splitlines() if re.match(r"\s*(sleep|disksleep|displaysleep|hibernatemode)\s", l) or l.strip().endswith("Power:")]
    say("INFO", "pmset: " + " | ".join(sleep_lines) if sleep_lines else "pmset: could not read")
    free_gb = shutil.disk_usage(Path.home()).free / 1e9
    say("PASS" if free_gb >= 2 else "FAIL", f"free disk: {free_gb:.1f} GB")
    say("INFO", f"session status: {read_status()}")
    return ok


def cmd_start():
    INBOX.mkdir(parents=True, exist_ok=True)
    # choose the session by what is connected: with the DJI -> mac-record (3 files); without -> mac-record-nodji (2 files, no popup)
    miss = missing_inputs()
    if miss:
        SESSION_FILE.write_text(SESSION_NODJI)
        say("INFO", f"{', '.join(miss)} not connected - using session {SESSION_NODJI} (mic + sys, no DJI file)")
    else:
        SESSION_FILE.write_text(SESSION_FULL)
        if miss is None:
            say("WARN", "could not read the list of audio devices - using the full session mac-record")
    if not open_app():
        say("FAIL", "Audio Hijack did not start"); return False
    MARK.write_text(str(time.time()))
    run_ahcommand("mac-record-start.ahcommand")
    time.sleep(1.5)
    s = read_status()
    print(s)
    if s.startswith("running"):
        # keep the Mac awake while recording (harmless if pmset already says 'never sleep')
        # caffeinate -i stops idle sleep for up to 4 hours; stop() kills it. Harmless if pmset already says 'never sleep'.
        subprocess.Popen(["bash", "-c", f"caffeinate -i -t 14400 >/dev/null 2>&1 & echo $! > '{INBOX}/.caffeinate.pid'"])
        return True
    return False


def cmd_stop(wait=20.0):
    before = len(done_lines())
    run_ahcommand("mac-record-stop.ahcommand")
    # how many files to wait for: mic + sys, plus one per expected input that is connected
    full = current_session() == SESSION_FULL
    expected_files = 2 + (len(EXPECT_INPUTS) if full else 0)
    t0 = time.time()
    while time.time() - t0 < wait and len(done_lines()) < before + expected_files:
        time.sleep(0.5)
    pidf = INBOX / ".caffeinate.pid"
    if pidf.exists():
        sh(["kill", pidf.read_text().strip()]); pidf.unlink(missing_ok=True)
    print("status:", read_status())
    new = done_lines()[before:]
    if not new:
        new = new_files_since_mark()
        if new:
            say("WARN", "fileDidEnd did not report the files - found them by time instead")
    for f in new:
        print(f)
    if not new:
        say("WARN", "no recording files found - was a recording running?")
        return new
    kinds = {k for k in ("mic", "dji", "sys") if any(f"mac-record-{k}" in f for f in new)}
    for k in ("mic", "sys"):
        if k not in kinds:
            say("WARN", f"no '{k}' file was found for this recording")
    if full and EXPECT_INPUTS and "dji" not in kinds:
        say("WARN", "no 'dji' file was found for this recording")
    return new


def cmd_status():
    print(read_status()); return True


def cmd_relaunch():
    sh(["osascript", "-e", 'tell application "Audio Hijack" to quit'])
    for _ in range(20):
        if not running(): break
        time.sleep(0.5)
    if running():
        sh(["pkill", "-x", PROC]); time.sleep(1)
    sh(["open", "-b", BUNDLE]); time.sleep(4)
    say("PASS" if running() else "FAIL", "relaunched" if running() else "Audio Hijack did not start")
    return running()


def cmd_check(path, expected=0):
    p = Path(path)
    if not p.exists():
        say("FAIL", f"missing: {p}"); return False
    size = p.stat().st_size
    _, dur, _ = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)])
    if not dur:
        say("FAIL", f"ffprobe cannot read {p} ({size} bytes)"); return False
    _, stream, _ = sh(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
                       "stream=codec_name,sample_rate,channels", "-of", "csv=p=0", str(p)])
    _, _, err = sh(["ffmpeg", "-nostats", "-i", str(p), "-af", "volumedetect", "-f", "null", "-"], timeout=600)
    m = re.search(r"mean_volume:\s*(-?[\d.]+) dB", err)
    vol = float(m.group(1)) if m else None
    say("INFO", f"{p.name}: {size} B, {float(dur):.1f} s, {stream}, mean volume {vol} dB")
    if vol is None or vol < -60:
        say("FAIL", f"silent file (mean volume {vol} dB)"); return False
    if expected and float(dur) < expected * 0.9:
        say("FAIL", f"duration {float(dur):.1f} s is shorter than expected {expected} s"); return False
    say("PASS", "file ok"); return True


# ---------- tests ----------
def test_t1():
    print("== T1 scripts: start - status - stop ==")
    ok = cmd_start(); time.sleep(5); cmd_status()
    files = cmd_stop()
    return ok and len(files) >= 2


def test_t2(seconds=120):
    print(f"== T2 basic recording, {seconds} s. Speak, and play a video with speech ==")
    if not cmd_start(): return False
    time.sleep(seconds)
    files = cmd_stop()
    if not files:
        say("FAIL", "no files"); return False
    return all(cmd_check(f, seconds) for f in files)


def test_t3():
    print("== T3 kill test: SIGKILL after 60 s ==")
    if not cmd_start(): return False
    time.sleep(60)
    sh(["pkill", "-9", "-x", PROC]); print("killed with SIGKILL"); time.sleep(2)
    files = new_files_since_mark()
    if not files:
        say("FAIL", "no recording files found after the kill"); return False
    ok = all(cmd_check(f, 55) for f in files)
    open_app(); print("Audio Hijack restarted:", read_status())
    return ok


def test_t4(seconds=90):
    print("== T4 parallel with Timeless ==")
    tl = timeless_running()
    if not tl:
        say("FAIL", "Timeless is not running - open it and start a recording by hand first"); return False
    print("Timeless:", tl)
    ok = test_t2(seconds)
    print("== now stop the Timeless recording by hand and check that its transcript is complete ==")
    return ok


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__); return 0
    cmd, args = argv[1], argv[2:]
    if cmd == "preflight": ok = cmd_preflight()
    elif cmd == "start": ok = cmd_start()
    elif cmd == "stop": ok = bool(cmd_stop())
    elif cmd == "status": ok = cmd_status()
    elif cmd == "relaunch": ok = cmd_relaunch()
    elif cmd == "check": ok = cmd_check(args[0], int(args[1]) if len(args) > 1 else 0)
    elif cmd == "test":
        t = args[0].lower() if args else ""
        n = int(args[1]) if len(args) > 1 else None
        if t == "t1": ok = test_t1()
        elif t == "t2": ok = test_t2(n or 120)
        elif t == "t3": ok = test_t3()
        elif t == "t4": ok = test_t4(n or 90)
        else: print(__doc__); return 2
        print("RESULT", t.upper(), "PASS" if ok else "FAIL")
    else:
        print(__doc__); return 2
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

# mac-record test kit V2 (Audio Hijack 4, free trial)

One Python file, standard library only: `ah.py`. The three `.ahcommand` files and the session script are
JavaScript because Audio Hijack's built-in scripting engine runs only JavaScript.

One-time setup (DR document, appendix A):
1. Install Audio Hijack; Settings > Advanced > "Allow execution of external scripts".
2. Build the session "mac-record": Input Device (mic) -> Recorder (AAC, .mp4) and System Audio -> Recorder (AAC, .mp4),
   both saving to ~/ivrit-config/inbox/.
3. Add the session script ahcommand/session-script-fileDidEnd.js, triggered on fileDidEnd.
4. brew install ffmpeg   (ffprobe is used by `check`)

Run in Claude Code on the Mac, from this folder:
  python3 ah.py preflight
  python3 ah.py test t1
  python3 ah.py relaunch
  python3 ah.py test t2 120
  python3 ah.py relaunch
  python3 ah.py test t3
  python3 ah.py relaunch
  python3 ah.py test t4 90       # start a Timeless recording by hand first; run twice (Timeless first / Audio Hijack first)

Trial limit: noise after 10 minutes of capture per launch - keep each test under 5 minutes and relaunch between tests.

# QACaptureKit

Menu-bar QA capture (SwiftBar/xbar plugin). Region/window/full screenshot + screen recording,
saved to `~/Documents/QASnap/images/` (video → `video/`) and (screenshots) copied to the clipboard so they paste straight
into a GH/Linear issue. Uses macOS `screencapture`; stdlib + pyobjc (AppKit).

**v1 = capture only.** Annotation (crop/text/arrow) is v2 — it needs a local HTML editor flow.

## Install (SwiftBar)
```bash
ln -sf "$PWD/qacapturekit.py" \
  "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/qacapturekit.py"
```
Refresh SwiftBar. Video recording needs Screen Recording permission for SwiftBar
(System Settings → Privacy & Security → Screen Recording).

## Menu
- Capture Region / Window / Full Screen → PNG saved + copied to clipboard
- Record Video → .mov (stop from the menu-bar stop button)
- Open QASnap Folder

CLI: `python3 qacapture.py region|full|window|video|open` · `--selftest`

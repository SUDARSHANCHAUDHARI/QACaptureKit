#!/usr/bin/env python3
"""
qacapture.py — QACaptureKit capture helper (SudarshanTechLabs)

Captures the screen for QA/bug reports and saves to ~/Documents/QASnap, copying images
to the clipboard so they paste straight into a GH/Linear issue. Uses macOS `screencapture`
(the OS handles the selection UI + permissions). Stdlib + pyobjc (AppKit, already installed).

Modes:
  region   screencapture -i     (drag a region)
  full     screencapture         (whole screen)
  window   screencapture -iW    (click a window)
  video    screencapture -v      (record; stop from the menu bar stop button)

Usage:
  python3 qacapture.py region|full|window|video
  python3 qacapture.py open        # reveal the output folder in Finder
  python3 qacapture.py --selftest  # verify save + clipboard without screenshotting
"""
import sys
import subprocess
from pathlib import Path
from datetime import datetime

OUT = Path.home() / "Documents" / "QASnap"
IMG_DIR = OUT / "images"
VID_DIR = OUT / "video"

# 1x1 transparent PNG (for --selftest, avoids Pillow + avoids grabbing the real screen)
_PNG_1x1 = bytes.fromhex(
    "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4"
    "890000000d49444154789c6360000002000100ffff03000006000557bff8250000"
    "000049454e44ae426082"
)


def notify(title: str, msg: str):
    # pass text as argv, never spliced into AppleScript source
    subprocess.run(["osascript", "-e",
                    "on run argv\ndisplay notification (item 2 of argv) with title (item 1 of argv)\nend run",
                    title, msg], check=False)


def unique_path(directory: Path, stem: str, ext: str) -> Path:
    # screencapture overwrites; two captures in the same second must not clobber each other
    path = directory / f"{stem}{ext}"
    n = 2
    while path.exists():
        path = directory / f"{stem}-{n}{ext}"
        n += 1
    return path


def copy_image(path: Path) -> bool:
    try:
        from AppKit import NSPasteboard, NSImage
    except ImportError:
        return False
    img = NSImage.alloc().initWithContentsOfFile_(str(path))
    if img is None:
        return False
    pb = NSPasteboard.generalPasteboard()
    pb.clearContents()
    return bool(pb.writeObjects_([img]))


def capture(mode: str) -> int:
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    flags = {"region": ["-i"], "full": [], "window": ["-iW"]}
    if mode == "video":
        VID_DIR.mkdir(parents=True, exist_ok=True)
        path = unique_path(VID_DIR, f"rec-{ts}", ".mov")
        subprocess.run(["screencapture", "-v", str(path)], check=False)
        if path.exists() and path.stat().st_size > 0:
            notify("QACaptureKit", f"Recording saved: video/{path.name}")
            subprocess.run(["open", "-R", str(path)], check=False)
            return 0
        return 1
    if mode not in flags:
        print(f"unknown mode: {mode}")
        return 2
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    path = unique_path(IMG_DIR, f"shot-{ts}", ".png")
    subprocess.run(["screencapture", *flags[mode], str(path)], check=False)
    if not (path.exists() and path.stat().st_size > 0):
        return 1  # user cancelled the selection
    copied = copy_image(path)
    notify("QACaptureKit", f"Saved images/{path.name}" + (" · copied to clipboard" if copied else ""))
    return 0


def selftest() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "selftest.png"
    p.write_bytes(_PNG_1x1)
    ok = copy_image(p)
    print(f"  save: OK ({p})")
    print(f"  clipboard copy: {'OK' if ok else 'FAILED (pyobjc/AppKit issue)'}")
    p.unlink(missing_ok=True)
    return 0 if ok else 1


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "region"
    if arg == "--about":
        print("\n  QACaptureKit v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
              "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")
        return
    if arg == "--selftest":
        sys.exit(selftest())
    if arg == "open":
        OUT.mkdir(parents=True, exist_ok=True)
        subprocess.run(["open", str(OUT)], check=False)
        sys.exit(0)
    sys.exit(capture(arg))


if __name__ == "__main__":
    main()

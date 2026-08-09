#!/usr/bin/env python3
# <xbar.title>QACaptureKit</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>Menu-bar QA capture: region/full/window screenshot + screen recording, saved & copied for issues.</xbar.desc>
# <xbar.dependencies>python3</xbar.dependencies>
"""QACaptureKit — SwiftBar/xbar plugin. Menu items shell out to qacapture.py."""
import os
import sys

HELPER = os.path.join(os.path.dirname(os.path.realpath(__file__)), "qacapture.py")
PY = sys.executable or "/usr/bin/python3"


def item(label, mode):
    # terminal=false so no Terminal window; refresh keeps the menu responsive
    print(f"{label} | shell={PY} param1={HELPER} param2={mode} terminal=false")


print("📸")
print("---")
item("Capture Region", "region")
item("Capture Window", "window")
item("Capture Full Screen", "full")
print("---")
item("Record Video", "video")
print("---")
item("Open QASnap Folder", "open")
print("---")
print("About QACaptureKit")
print("-- Version: 1.0")
print("-- Author: Sudarshan Chaudhari")
print("-- Company: SudarshanTechLabs")
print("-- © 2026 SudarshanTechLabs. All rights reserved.")
print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
print("Refresh | refresh=true")

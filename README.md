<h1 align="center">QACaptureKit</h1>

<p align="center">Captures the screen for QA/bug reports and saves to ~/Desktop/QASnap, copying images to the clipboard so they…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Captures the screen for QA/bug reports and saves to ~/Desktop/QASnap, copying images to the clipboard so they paste straight into a GH/Linear issue. Uses macOS `screencapture` (the OS handles the selection UI + permissions). Stdlib + pyobjc (AppKit, already installed).

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="QACaptureKit screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/QACaptureKit.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/QACaptureKit/qacapturekit.py" "$HOME/Library/Application Support/SwiftBar/Plugins/qacapturekit.py"
```

## Usage

```bash
python3 qacapture.py region|full|window|video
python3 qacapture.py open        # reveal the output folder in Finder
python3 qacapture.py --selftest  # verify save + clipboard without screenshotting
```

## Requirements

- [SwiftBar](https://github.com/swiftbar/SwiftBar) or xbar (menu-bar plugin)
- macOS `screencapture` (built in); Screen Recording permission for video capture
- pyobjc Cocoa/AppKit ships with macOS Python for the clipboard copy (no extra install)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**QACaptureKit** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).

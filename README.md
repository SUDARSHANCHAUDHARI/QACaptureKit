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

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/QACaptureKit.git
cd QACaptureKit
```

## Usage

```bash
python3 qacapture.py region|full|window|video
python3 qacapture.py open        # reveal the output folder in Finder
python3 qacapture.py --selftest  # verify save + clipboard without screenshotting
```

## Requirements

- pyobjc Vision/Quartz — `python3 -m pip install --user pyobjc-framework-Vision pyobjc-framework-Quartz`

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**QACaptureKit** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).

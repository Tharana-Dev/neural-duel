# THARANA_OS // Neural Duel

[![Code Quality (Ruff)](https://github.com)](https://github.com)
[![License: MIT](https://shields.io)](LICENSE)
[![Python 3.12](https://shields.io)](https://python.org)

A real-time gestural combat game built with **Python**, **PySide6**, **OpenCV**, **MediaPipe**, and a **Variable-Length Markov Model (VLMM)** AI opponent.

## Overview
**Neural Duel** turns your webcam into a tactical spellcasting sensor using computer vision (`OpenCV` + `MediaPipe`) to recognize 5 hand gestures (`FIST`, `PALM`, `PEACE`, `POINT`, `PINCH`). An adaptive AI (`VLMM`) and Finite State Machine (`FSM`) power the combat engine, displayed via a multi-threaded `PySide6` cyberpunk desktop HUD.

## Project Structure

```text
neural-duel/
├── .github/
│   └── workflows/
│       └── lint.yaml                # Automated Ruff CI pipeline
├── app/
│   ├── core/
│   │   ├── markov_engine.py         # Variable-Length Markov Model predictor
│   │   ├── combat_fsm.py            # Finite State Machine for combat & energy
│   │   └── telemetry_db.py          # SQLite match history & accuracy logger
│   ├── vision/
│   │   ├── camera_worker.py         # Non-blocking QThread webcam pipeline
│   │   └── gesture_classifier.py    # Vector-normalized hand gesture classifier
│   ├── ui/
│   │   ├── main_window.py           # Main PySide6 tactical HUD window
│   │   ├── hud_widgets.py           # Custom QPainter reticles & status bars
│   │   └── analytics_dialog.py      # Post-match AI accuracy charts
│   └── assets/
│       ├── sounds/                  # UI & combat audio cues
│       └── styles/                  # Qt Style Sheets (QSS)
├── tests/                           # Unit tests for AI and combat logic
├── main.py                          # Main game entry point
├── verify_requirements_satisfied.py # Environment diagnostic script
├── pyproject.toml                   # Ruff linting & formatting configuration
├── requirements.txt                 # Python dependencies
├── LICENSE                          # MIT License
└── README.md
```

## Installation & Setup (Windows)

1. **Clone & Setup:**
   ```powershell
   git clone https://github.com
   cd neural-duel
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Verify & Launch:**
   ```powershell
   python verify_requirements_satisfied.py
   python main.py
   ```

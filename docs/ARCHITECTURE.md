# THARANA_OS // Neural Duel

A real-time gestural combat game built with **Python**, **PySide6**, **OpenCV**, **MediaPipe**, and a **Variable-Length Markov Model (VLMM)** AI opponent.

## Overview
Instead of traditional keyboard controls, **Neural Duel** turns your webcam into a tactical spellcasting sensor. As you cast hand gestures in real time, an adaptive Markov Chain AI studies your move history, predicts your next action, and displays live confidence probabilities on a cyberpunk desktop HUD.

### Key Features
- **Computer Vision Input (`OpenCV` + `MediaPipe`):** Scale-invariant hand landmark tracking recognizing 5 distinct gestures (`FIST`, `PALM`, `PEACE`, `POINT`, `PINCH`).
- **Adaptive Opponent AI (`VLMM`):** Variable-Length Markov Model with exponential time decay that learns your habits and counters repeated patterns.
- **Tactical Combat Engine (`FSM`):** Finite State Machine managing turn lock-in windows, energy economy, and counter-spell damage resolution.
- **Desktop Telemetry HUD (`PySide6`):** Multi-threaded dark-mode interface with live camera reticles, HP/Energy bars, and post-match SQLite analytics.

---

## Project Structure

```text
neural-duel/
├── app/
│   ├── core/
│   │   ├── markov_engine.py       # Variable-Length Markov Model predictor
│   │   ├── combat_fsm.py          # Finite State Machine for combat & energy
│   │   └── telemetry_db.py        # SQLite match history & accuracy logger
│   ├── vision/
│   │   ├── camera_worker.py       # Non-blocking QThread webcam pipeline
│   │   └── gesture_classifier.py  # Vector-normalized hand gesture classifier
│   ├── ui/
│   │   ├── main_window.py         # Main PySide6 tactical HUD window
│   │   ├── hud_widgets.py         # Custom QPainter reticles & status bars
│   │   └── analytics_dialog.py    # Post-match AI accuracy charts
│   └── assets/
│       ├── sounds/                # UI & combat audio cues
│       └── styles/                # Qt Style Sheets (QSS)
├── tests/                         # Unit tests for AI and combat logic
├── docs/                          # Architecture notes
├── main.py                        # Main game entry point
├── verify_requirements_satisfied.py # Environment diagnostic script
├── requirements.txt               # Python dependencies
└── README.md
```

---

## Installation & Setup (Windows)

1. **Clone the repository:**
   ```powershell
   git clone https://github.com
   cd neural-duel
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Verify your environment:**
   Run the diagnostic check to confirm PySide6, OpenCV, and MediaPipe load properly on your machine:
   ```powershell
   python verify_requirements_satisfied.py
   ```

5. **Launch the application:**
   ```powershell
   python main.py
   ```

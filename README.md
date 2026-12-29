# Tower of Hanoi Solver

An interactive Python application that solves and visualizes the Tower of Hanoi puzzle using a recursive algorithm.

## Overview
The app generates the optimal sequence of moves for a selected number of disks and lets users inspect the puzzle state at every step.

## Features
- Choose between 1 and 8 disks.
- Calculate the minimum number of moves automatically.
- Visualize all three pegs and the current disk positions.
- Inspect the solution using a step slider.
- View the move list and download it as a CSV file.
- Learn the recursive strategy through an in-app explanation.

## Tech Stack
- Python 3.9+
- Streamlit
- pandas

All dependencies are free and open source. No API keys or internet connection are required after installation.

## Project Structure
```text
tower_of_hanoi_solver/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── README.md
```

## Setup and Run

1. Create and activate a virtual environment (recommended):

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the application:

   ```bash
   streamlit run app.py
   ```

4. Open the local URL printed in the terminal (usually `http://localhost:8501`).

## Algorithm
For `n` disks, the recursive solver:
1. Moves `n - 1` disks from the source peg to the auxiliary peg.
2. Moves the largest disk to the destination peg.
3. Moves the `n - 1` disks from the auxiliary peg to the destination peg.

The minimum number of moves is `2^n - 1`.

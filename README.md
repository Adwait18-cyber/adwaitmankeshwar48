# Student STEM Lab

[![Python tests](https://github.com/Adwait18-cyber/adwaitmankeshwar48/actions/workflows/tests.yml/badge.svg)](https://github.com/Adwait18-cyber/adwaitmankeshwar48/actions/workflows/tests.yml)

A beginner-friendly Python project for exploring **Class 11–12 mathematics and physics** through small, testable programs.

This repository is intended as a learning workspace: read the code, run the examples, check the tests, and extend the tools as you study. It is not a substitute for textbook derivations or teacher guidance.

## Current tools

| Tool | Concept | What it does |
|---|---|---|
| Quadratic solver | Algebra | Finds real or complex roots of a quadratic equation |
| Projectile calculator | Kinematics | Calculates time of flight, maximum height, and horizontal range |
| Speed converter | Units | Converts metres per second and kilometres per hour |

## Requirements

- Python 3.11 or newer
- No third-party runtime packages

## Run locally

```bash
git clone https://github.com/Adwait18-cyber/adwaitmankeshwar48.git
cd adwaitmankeshwar48

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install -e .
```

Examples:

```bash
stem-lab quadratic 1 -5 6
stem-lab quadratic 1 2 5
stem-lab projectile 20 45
stem-lab convert-speed 10 --to kmh
```

You can also run the program without installing it:

```bash
python -m stem_lab quadratic 1 -5 6
python -m stem_lab projectile 20 45
```

## Run tests

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

GitHub Actions runs the test suite on supported Python versions.

## Physics assumptions

The projectile calculator assumes:
- The projectile launches and lands at the same vertical height.
- Air resistance is ignored.
- Gravitational acceleration is constant.
- The launch angle is measured above the horizontal.
- Inputs use SI units: speed in m/s, height and range in metres, and gravity in m/s².

These are ideal textbook assumptions. Real motion can differ.

## Project structure

```text
src/stem_lab/
  __init__.py
  __main__.py
  solvers.py
tests/
  test_solvers.py
docs/
  learning-log-template.md
.github/workflows/
  tests.yml
```

## How to make this project genuinely yours

1. Run every example and the complete test suite on your own computer.
2. Derive the equations on paper and explain each assumption in your own words.
3. Add a test for an edge case before adding a new feature.
4. Improve one feature yourself and describe the change in a dated learning-log entry.
5. Keep a record of what you personally tested; do not claim results you have not checked.

See [the learning log template](docs/learning-log-template.md) for a simple format.

## Learning goals

- Practise Python functions, modules, command-line arguments, and automated tests.
- Connect programming with algebra, trigonometry, and introductory mechanics.
- Learn input validation, readable documentation, and reproducible development.

## Responsible and honest presentation

This is a student learning project, not a scientific calculator for high-stakes engineering use. Check results independently. Keep your repository free of personal information, passwords, API keys, and other secrets.

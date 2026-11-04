# Python Project Portfolio

> A collection of 21 hands-on Python projects covering foundational to intermediate programming concepts — from arithmetic operators and string slicing to PyQt5 GUI apps and Luhn checksum validation. Built while following the Bro Code Python tutorial series.

## Key Features

- **21 standalone projects** — each focused on a specific Python concept, with minimal cross-file coupling (`hangman.py` imports word definitions from `word_list.py`)
- **CLI, GUI & multimedia** — terminal-based tools, PyQt5 desktop apps, and a pygame alarm clock
- **Input validation & defensive checks** — `try`/`except` blocks, range verification, and state tracking
- **Real algorithms** — Luhn checksum (credit card validation), substitution cipher, compound interest calculations
- **Console rendering & ASCII art** — dice roller with multi-line ASCII faces, hangman with progressive gallows art

## Prerequisites

- **Python 3.10+** (tested on 3.13)
- **Linux with a display server** (X11/Wayland) for GUI scripts
- **`pip`** for dependency installation

## Installation

```bash
# 1. Clone the repository
git clone https://codeberg.org/tushar-k-ray/python_project_broCode.git
cd python_project_broCode

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Runtime Assets & Configuration

Some scripts require external assets or configuration files not committed to the repository:

| Script | Required File | Purpose | Note |
|---|---|---|---|
| `digital_clock.py` | `DS-DIGIT.TTF` | Custom 7-segment digital font | Optional; falls back to system monospace if missing |
| `alarm_clock.py` | `music.opus` | Alarm sound file (Opus audio) | Place any supported audio file in project root |
| `weather.py` | `.env` | OpenWeatherMap API key | Copy `.env.example` to `.env` and set `WEATHER_API_KEY` |

```bash
# Setup weather API configuration
cp .env.example .env
# Edit .env to add your free OpenWeatherMap API key
```

## Usage

All scripts can be executed directly from the project root:

```bash
python <script>.py
```

### Terminal CLI tools (no external dependencies)

| Script | What it does |
|---|---|
| `calculator.py` | Basic arithmetic (`+`, `-`, `*`, `/`) with precision rounding and zero-division guard |
| `weight_converter.py` | Convert between pounds and kilograms |
| `temperature.py` | Convert between Celsius and Fahrenheit |
| `email_mine.py` | Slice an email address into username and domain |
| `compound_interest.py` | Compute compound interest and total balance over time |
| `countdown.py` | `HH:MM:SS` countdown timer with `time.sleep` |
| `shopping_cart.py` | Build a cart of items with prices and show the total |
| `quiz.py` | Multi-choice quiz with scoring and percentage calculation |
| `menu.py` | Concession stand menu with dictionary lookups |
| `number_guess.py` | Guess a number between 1 and 100 with high/low hints |
| `rockPaperScissor.py` | Play rock-paper-scissors against the computer |
| `diceRoller.py` | Roll N dice with ASCII art faces |
| `encryption.py` | Substitution cipher — encrypt and decrypt messages |
| `credit_card.py` | Validate a credit card number using the Luhn algorithm |
| `banking.py` | Simple banking menu — deposit, withdraw, show balance |
| `slot_machine.py` | Slot machine with symbols, betting, and payouts |
| `hangman.py` | Hangman word game (uses `word_list.py` as word dataset) |

```bash
# Example — run the calculator
python calculator.py

# Example — run the hangman game
python hangman.py
```

### GUI apps (PyQt5)

> Requires a display server. GUI apps will fail with `Could not connect to display` if run in a headless environment.

| Script | Description |
|---|---|
| `digital_clock.py` | Real-time digital clock (uses `DS-DIGIT.TTF` font if present, or monospace fallback) |
| `stop_watch.py` | Stopwatch with Start / Stop / Reset controls and 10ms precision |
| `weather.py` | OpenWeatherMap weather fetcher (requires `WEATHER_API_KEY` in `.env`) |

```bash
python digital_clock.py
python stop_watch.py
python weather.py
```

### Multimedia

| Script | Description |
|---|---|
| `alarm_clock.py` | Accepts a target time (`HH:MM:SS`), polls the system clock, and plays `music.opus` on match |

```bash
python alarm_clock.py
```

## Troubleshooting

| Problem | Likely cause / fix |
|---|---|
| `ModuleNotFoundError: No module named 'PyQt5'` | Activate virtual environment or run `pip install -r requirements.txt` |
| `ModuleNotFoundError: No module named 'pygame'` | Run `pip install -r requirements.txt` |
| `Could not connect to display` | GUI scripts require an active X11/Wayland display; use terminal scripts if headless |
| `DS-DIGIT.TTF` not found | Add the TTF font to root for digital look (script falls back to monospace automatically) |
| `pygame.error: Couldn't open 'music.opus'` | Ensure `music.opus` (or your chosen sound file) is placed in the project root |
| `weather.py` displays "API Key Missing" | Copy `.env.example` to `.env` and assign a valid OpenWeatherMap API key |

## Project Index

| # | Script | Core concepts |
|---|---|---|
| 01 | `calculator.py` | User input, typecasting, conditional logic, division safety |
| 02 | `weight_converter.py` | Bounded input, unit conversions, precision rounding |
| 03 | `temperature.py` | Exception handling (`try`/`except`), string normalization |
| 04 | `email_mine.py` | String indexing, slicing, membership testing |
| 05 | `compound_interest.py` | Input validation loops, math exponents (`**`), formatting |
| 06 | `countdown.py` | Temporal delays (`time.sleep`), modulus math, zero-padding |
| 07 | `shopping_cart.py` | Dynamic list mutation, `append` patterns, formatting |
| 08 | `quiz.py` | Multi-dimensional tuples, iteration matrices, scoring |
| 09 | `menu.py` | Dictionary hash-mapping, key-value lookups |
| 10 | `number_guess.py` | Randomization, range validation, retry loops |
| 11 | `rockPaperScissor.py` | Tuple membership testing, input normalization, conditional maps |
| 12 | `diceRoller.py` | Multi-line string constants, matrix slicing, 2D grid console rendering |
| 13 | `encryption.py` | Substitution cipher, `random.shuffle()`, bi-directional pipelines |
| 14 | `credit_card.py` | Luhn checksum algorithm, string sanitation, backward slicing (`[::-1]`) |
| 15 | `banking.py` | Functional decomposition, transaction validation, structural `match`-`case` |
| 16 | `slot_machine.py` | List comprehensions, payout calculations, game loop with balance tracking |
| 17 | `hangman.py` | Set membership, multi-stage ASCII art, modular data separation (`word_list.py`) |
| 18 | `digital_clock.py` | PyQt5 widgets, `QTimer`, custom font loading with fallback |
| 19 | `stop_watch.py` | PyQt5 event-driven UI, millisecond timer precision |
| 20 | `weather.py` | PyQt5 UI, REST API requests, environment variables (`.env`) |
| 21 | `alarm_clock.py` | `pygame` audio playback, system clock polling, time formatting |

## Author

Built by [sharry](https://codeberg.org/sharry02) ([Tushar Kanti Ray](https://codeberg.org/tushar-k-ray)) — follow along at [Bro Code on YouTube](https://www.youtube.com/@BroCodez).

---

*Happy coding!*

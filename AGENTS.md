# AGENTS.md

> Flat Python learning project repo (Bro Code tutorial series). Standalone scripts with no tests or CI.

## Run any script

```sh
python <script>.py
```

All scripts are standalone, with the single exception of `hangman.py` which imports the word dataset from `word_list.py`.

## Dependencies & Environment

Install project dependencies using `requirements.txt`:
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Scripts requiring dependencies:
- **`digital_clock.py`** — requires `PyQt5` (falls back to monospace if `DS-DIGIT.TTF` is absent)
- **`stop_watch.py`** — requires `PyQt5`
- **`weather.py`** — requires `PyQt5`, `requests`, `python-dotenv`, and a `WEATHER_API_KEY` in `.env` (see `.env.example`)
- **`alarm_clock.py`** — requires `pygame` + `music.opus` audio file in CWD

## Gotchas

- `digital_clock.py`, `stop_watch.py`, and `weather.py` are PyQt5 GUI apps — **will fail headless** (no `$DISPLAY`)
- `DS-DIGIT.TTF`, `music.opus`, and `.env` are gitignored — supply your own copies in CWD
- `alarm_clock.py` polls `datetime` every second until the system clock matches input time — blocks until the target time
- Non-GUI scripts are predominantly flat CLI scripts designed to be run directly as `python <script>.py`

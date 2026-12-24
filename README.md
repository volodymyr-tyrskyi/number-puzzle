# Number puzzle: the longest chain

## Requirements
Python 3.10 or newer. The program itself needs no third-party libraries.

## Usage
    python3 main.py path_to_file.txt

Without an argument, `file_test.txt` is read.
On Windows, use `py` instead of `python3`.

Fragments in the file: numbers with at least two digits,
separated by spaces or new lines. Other values are skipped.

## Tests (Linux / macOS)
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install pytest
    python -m pytest -v

On Windows, the first two commands are: `py -m venv .venv` and `.venv\Scripts\activate`.
On Ubuntu / Debian you may need `sudo apt install python3-venv`.

## Limitations
The search is exact but exponential in the worst case,
so it can run for a very long time on large or dense inputs.


## Sources
- Depth-first search with backtracking: https://www.datacamp.com/tutorial/depth-first-search-in-python
- Hierholzer's algorithm: a classic algorithm, which I studied with the help of an AI assistant.
- Claude AI assistant (Anthropic): code review, tests and README.
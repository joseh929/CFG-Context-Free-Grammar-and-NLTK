# CFG Context-Free Grammar and NLTK

This project demonstrates parsing strings with a context-free grammar using NLTK's `EarleyChartParser`.

The script defines a grammar over the symbols `a` and `b`, parses sample strings, prints the number of parse trees found, and displays up to three parse trees for each string.

## File

- `main.py` - defines the grammar, runs the parser, and prints parse trees.

## Requirements

- Python 3.12 or newer
- NLTK

Install the dependency with:

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Sample Strings

The script currently tests:

```text
abb
aabbb
aabbbb
aaabbbbb
aaaabbbbbb
```

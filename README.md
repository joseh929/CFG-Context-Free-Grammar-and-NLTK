# CFG Context-Free Grammar and NLTK

This project demonstrates parsing strings with a context-free grammar using NLTK's `EarleyChartParser`.

The script defines a grammar over the symbols `a` and `b`, parses sample strings from `test_cases.txt`, prints the number of parse trees found, and displays up to three compact parse trees for each string.

## File

- `main.py` - defines the grammar, runs the parser, and prints parse trees.
- `test_cases.txt` - contains the test strings parsed by the program.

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

## Test Cases

Add one test string per line in `test_cases.txt`:

```text
abb
aabbb
aabbbb
aaabbbbb
aaaabbbbbb
```

## Expected Output

View the expected output in Google Colab:

https://colab.research.google.com/notebooks/intro.ipynb#scrollTo=iMEScMhc7UFU&fullscreenOutput=true

## License

This project is licensed under the MIT License. See `LICENSE` for details.

from nltk import CFG
from nltk.parse import EarleyChartParser


TEST_CASES_FILE = "test_cases.txt"

cfg = CFG.fromstring("""
S -> A | B
A -> 'a' A 'b' | 'a' B | A 'a' | 'a'
B -> 'b' B 'a' | 'b' B | B 'b' | 'b'
""")

parser = EarleyChartParser(cfg)


def load_test_strings(filename=TEST_CASES_FILE):
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip() and not line.lstrip().startswith("#")]


def format_tree(tree, level=0):
    indent = "  " * level

    if isinstance(tree, str):
        return f"{indent}- {tree}"

    lines = [f"{indent}{tree.label()}"]
    for child in tree:
        lines.append(format_tree(child, level + 1))
    return "\n".join(lines)


def show_trees(string, label, max_trees=3):
    tokens = list(string)
    trees = list(parser.parse(tokens))
    if not trees:
        print(f"No parse tree for {label}")
        return
    print(f"\nString: {label}")
    print(f"Parse trees found: {len(trees)}")
    print("-" * 40)
    for i, tree in enumerate(trees[:max_trees], 1):
        print(f"Tree {i}")
        print(tree.pformat(margin=100))
        print(format_tree(tree))
        print()


def main():
    test_strings = load_test_strings()

    for s in test_strings:
        show_trees(s, repr(s))


if __name__ == "__main__":
    main()

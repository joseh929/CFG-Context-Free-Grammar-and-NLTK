from nltk import CFG, Tree
from nltk.parse import EarleyChartParser

cfg = CFG.fromstring("""
S -> A | B
A -> 'a' A 'b' | 'a' B | A 'a' | 'a'
B -> 'b' B 'a' | 'b' B | B 'b' | 'b'
""")

parser = EarleyChartParser(cfg)

def show_trees(string, label, max_trees=3):
    tokens = list(string)
    trees = list(parser.parse(tokens))
    if not trees:
        print(f"No parse tree for {label}")
        return
    print(f"\n{'=' * 60}")
    print(f"  String: {label}  |  Parse trees: {len(trees)}")
    print(f"{'=' * 60}")
    for i, tree in enumerate(trees[:max_trees], 1):
        print(f"\n  Tree #{i}:")
        print(f"  {tree}")
        print()
        tree.pretty_print(unicodelines=True, nodedist=1)

test_strings = ["abb", "aabbb", "aabbbb", "aaabbbbb", "aaaabbbbbb"]

for s in test_strings:
    show_trees(s, repr(s))

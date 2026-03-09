# project4.py
#
# ICS 33 Winter 2026
# Project 4: Still Looking for Something

from parser import load_grammar


def main() -> None:
    grammar_path = input()
    sentence_count = int(input())
    start_variable = input()

    grammar = load_grammar(grammar_path)

    for _ in range(sentence_count):
        print(" ".join(grammar.generate(start_variable)))


if __name__ == "__main__":
    main()

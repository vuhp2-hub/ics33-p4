#!/usr/bin/env python3

from core import Grammar, Option, Rule, Variable, Terminal


def parse_symbol(token: str):
    """Symbol is either Terminal or Variable"""
    if token.startswith("[") and token.endswith("]"):
        return Variable(token[1:-1])
    else:
        return Terminal(token)


def parse_option_line(line: str) -> Option:
    """
    Form option where its weight is the first the character and the subsequent characters are:
    either terminals or variables denoted with '[NAME]'
    """
    parts = line.split()
    weight = int(parts[0])
    symbol_tokens = parts[1:]
    symbols = [parse_symbol(token) for token in symbol_tokens]
    return Option(weight, symbols)


def load_grammar(path: str) -> Grammar:
    """Main function: sets up Grammar"""

    # Open up file and look at look through the lines.
    # If line starts with {, then that's the beginning of a rule

    with open(path, "r") as file:
        lines = [line.rstrip("\n") for line in file]

    rules = {}

    i = 0
    while i < len(lines):
        if lines[i] == "{":
            # First line after '{' should be variable name
            variable_name = lines[i + 1]
            i += 2

            options = []
            while lines[i] != "}":
                options.append(parse_option_line(lines[i]))
                i += 1

            rules[variable_name] = Rule(variable_name, options)

        i += 1

    return Grammar(rules)

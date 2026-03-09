#!/usr/bin/env python3
"""
This module contains project4's implementation for generating random sentences from a grammar:
The top-level class is Grammar:

Usage:

Grammar({
    'HowIsBoo': Rule(
        'HowIsBoo', [
            Option(1, [
                Terminal('Boo'),
                Terminal('is'),
                Variable('Adjective'),
                Terminal('today')
            ])
        ]
    ),
    'Adjective': Rule('Adjective', [
        Option(3, [Terminal("happy")]),
        Option(3, [Terminal("perfect")]),
        Option(2, [Terminal("excited")])
    ])
})

Why this usage is correct:
1. Each rule describes a variable.
2. That variable can use other variables
3. The other variables can have options for a degree of weighted randomness.
"""


class Terminal:
    """Symbols that cannot be replaced, direct output"""

    def __init__(self, value: str):
        self._value = value

    def get_value(self):
        return self._value


class Variable:
    """Symbols meant to be replaced by options, referring to a rule by name"""

    def __init__(self, name: str):
        self.name = name


class Option:
    """A (weighted) possible replacement for variable(s) in a rule."""

    def __init__(self, weight: int, symbols: list[Terminal | Variable]):
        self._weight = weight
        self._symbols = symbols

    def get_weight(self):
        return self._weight

    def get_symbols(self):
        return self._symbols


class Rule:
    """Rule for one variable, with one or more options"""

    def __init__(self, variable_name: str, options: list[Option]):
        self._variable_name = variable_name
        self._options = options

    def get_variable_name(self):
        return self._variable_name

    def get_options(self):
        return self._options


class Grammar:
    """Rules application: mapping variable names to rules."""

    def __init__(self, rules: dict):
        self._rules = rules

    def get_rules(self):
        return self._rules

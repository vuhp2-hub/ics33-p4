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

core.py implements this algorithm:
    - To generate a sentence from a grammar, it will look up the rule corresponding to the start variable, then ask that rule to generate a sentence fragment.
    - To generate a sentence fragment from a rule, one of its options will be chosen at random (in accordance with their weights), which will then be asked to generate a sentence fragment.
    - To generate a sentence fragment from an option, iterate through its symbols, generating sentence fragments from each one.
    - To generate a sentence fragment from a variable symbol, ask the grammar for the rule corresponding to that variable, then ask that rule to generate a sentence fragment.
    - To generate a sentence fragment from a terminal symbol, yield only the value of that terminal; that's its sentence fragment.

"""

import random


class Terminal:
    """Symbols that cannot be replaced, direct output"""

    def __init__(self, value: str):
        self._value = value

    def get_value(self):
        return self._value

    def get_name(self):
        """Should not be implemented. Defined here as Terminal is part of option's symbols"""
        raise NotImplemented

    def generate(self, _: Grammar, __=random.choices):
        yield self._value


class Variable:
    """Symbols meant to be replaced by options, referring to a rule by name"""

    def __init__(self, name: str):
        self._name = name

    def get_name(self):
        return self._name

    def get_value(self):
        """Should not be implemented. Defined here as Variable is part of option's symbols"""
        raise NotImplemented

    def generate(self, grammar: Grammar, chooser=random.choices):
        """Call the rule that describes this variable name"""
        rule = grammar.get_rule(self._name)
        yield from rule.generate(grammar, chooser)


class Option:
    """A (weighted) possible replacement for variable(s) in a rule."""

    def __init__(self, weight: int, symbols: list[Terminal | Variable]):
        self._weight = weight
        self._symbols = symbols

    def get_weight(self):
        return self._weight

    def get_symbols(self):
        return self._symbols

    def generate(self, grammar: Grammar, chooser=random.choices):
        for symbol in self._symbols:
            yield from symbol.generate(grammar, chooser)


class Rule:
    """Rule for one variable, with one or more options"""

    def __init__(self, variable_name: str, options: list[Option]):
        self._variable_name = variable_name
        self._options = options

    def get_variable_name(self):
        return self._variable_name

    def get_options(self):
        return self._options

    def generate(self, grammar: Grammar, chooser=random.choices):
        """Generate a rule"""
        weights = [option.get_weight() for option in self._options]
        # random.choices: k=1 (number of selections), weights=sequence of relative weights for each item in list; higher means
        # greater chance
        chosen = chooser(self._options, weights=weights, k=1)[0]
        yield from chosen.generate(grammar, chooser)


class Grammar:
    """Rules application: mapping variable names to rules."""

    def __init__(self, rules: dict):
        self._rules = rules

    def get_rules(self):
        return self._rules

    def get_rule(self, variable_name: str):
        return self._rules[variable_name]

    def generate(self, start_variable: str, chooser=random.choices):
        """Generate the starter rule"""
        rule = self.get_rule(start_variable)
        yield from rule.generate(self, chooser)

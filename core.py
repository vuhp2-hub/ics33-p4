#!/usr/bin/env python3

class Terminal:
    """Symbols that cannot be replaced, direct output"""
    def __init__(self):
        pass


class Variable:
    """Symbols meant to be replaced by options, referring to a rule by name"""
    def __init__(self):
        pass

class Option:
    """A (weighted) possible replacement for variable(s) in a rule."""
    def __init__(self):
        pass

class Rule:
    """Rule for one variable, with one or more options"""
    def __init__(self):
        pass

class Grammar:
    """Rules application: mapping variable names to rules."""
    def __init__(self):
        pass

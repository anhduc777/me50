
import nltk
import sys

TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""

NONTERMINALS = """
S -> NP VP | NP VP Conj VP | NP VP Conj S | NP VP PP | NP VP PP PP | NP Adv VP | NP VP Adv | NP Adv VP Adv
AP -> Adj | Adj AP
NP -> N | Det NP | Det AP NP | NP PP | Det N PP
PP -> P NP
VP -> V | V NP | V NP PP | Adv V NP | V Adv
"""

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)
parser = nltk.ChartParser(grammar)


def main():
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            sentence = f.read()
    else:
        sentence = input("Sentence: ")
    words = nltk.word_tokenize(sentence)
    try:
        for tree in parser.parse(words):
            tree.pretty_print()
    except ValueError:
        print("No parse tree possible.")


if __name__ == "__main__":
    main()

from logic import Symbol, And, Or, Implication, Biconditional, model_check

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")
BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")
CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

# Puzzle 0
knowledge0 = And(
    Or(AKnight, AKnave),
    Or(BKnight, BKnave),
    Or(CKnight, CKnave),
    Implication(AKnight, And(AKnight, AKnave)),
    Implication(AKnave, Not(And(AKnight, AKnave))),
    Biconditional(BKnight, Implication(AKnight, AKnave)),
    Biconditional(BKnave, Implication(AKnight, AKnight)),
    Biconditional(CKnight, Biconditional(AKnight, AKnight)),
)

# Puzzle 1
knowledge1 = And(
    Or(AKnight, AKnave), Or(BKnight, BKnave),
    Biconditional(AKnight, And(AKnave, BKnave)),
    Biconditional(AKnave, Or(AKnight, AKnave)),
)

# Puzzle 2
knowledge2 = And(
    Or(AKnight, AKnave), Or(BKnight, BKnave),
    Biconditional(AKnight, Biconditional(BKnight, BKnave)),
    Biconditional(BKnight, Biconditional(AKnight, BKnave)),
)

# Puzzle 3
knowledge3 = And(
    Or(AKnight, AKnave), Or(BKnight, BKnave), Or(CKnight, CKnave),
    Biconditional(AKnight, Or(AKnave, BKnight)),
    Biconditional(BKnight, Or(BKnave, CKnight)),
    Biconditional(CKnight, Or(CKnave, AKnight)),
)


def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    for i, knowledge in enumerate([knowledge0, knowledge1, knowledge2, knowledge3]):
        print(f"Puzzle {i}")
        if model_check(knowledge, symbols):
            for s in symbols:
                if model_check(knowledge, s):
                    print(f"    {s}")
        else:
            print("    No solution")


if __name__ == "__main__":
    main()

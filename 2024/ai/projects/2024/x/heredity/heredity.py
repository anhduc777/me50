import sys
from itertools import product

PROBS = {
    "trait": {
        "gene": {2: {True: 0.95, False: 0.05}, 1: {True: 0.49, False: 0.51}, 0: {True: 0.01, False: 0.99}},
        "no_gene": {True: 0.01, False: 0.99},
    },
    "mutation": 0.01,
}


def main():
    people = load_data()
    probabilities = {
        person: {gene: {True: 0, False: 0} for gene in [0, 1, 2]}
        for person in people
    }
    for person in people:
        for genes in [0, 1, 2]:
            for trait in [True, False]:
                probabilities[person][genes][trait] = joint_probability(people, person, genes, trait)

    normalize(probabilities)


def load_data():
    people = {}
    for line in sys.stdin:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) == 4:
            name, _, has_trait, _ = parts
            people[name] = {"mother": None, "father": None, "trait": has_trait == "True"}
        else:
            name, mother, father = parts[:3]
            people[name] = {"mother": mother, "father": father, "trait": None}
    return people


def joint_probability(people, person, one_gene, two_genes, have_trait):
    if person not in people:
        return 0

    mother = people[person]["mother"]
    father = people[person]["father"]

    if mother is None and father is None:
        gene_prob = PROBS["gene"][{0: 0, 1: 1, 2: 2}[one_gene + two_genes]][True]
    else:
        gene_prob = 1
        for parent in [mother, father]:
            parent_genes = sum(1 for g in ["Harry", None] if g in people)
            if parent in people:
                if one_gene == 1:
                    gene_prob *= 0.5
                else:
                    gene_prob *= (1 if (one_gene + two_genes) == 2 else 0)
            else:
                gene_prob *= 0.5

    trait_prob = PROBS["trait"]["gene" if (mother or father) else "no_gene"][one_gene + two_genes][have_trait]
    return gene_prob * trait_prob


def normalize(probabilities):
    for person in probabilities:
        for genes in probabilities[person]:
            total = sum(probabilities[person][genes].values())
            for trait in probabilities[person][genes]:
                probabilities[person][genes][trait] /= total
        for genes in probabilities[person]:
            print(f"{person}: Gene {genes} - {probabilities[person][genes]}")


if __name__ == "__main__":
    main()

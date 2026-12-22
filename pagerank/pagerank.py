import os
import random
import re
import sys

DAMPING = 0.85
SAMPLES = 10000


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python pagerank.py corpus")
    corpus = crawl(sys.argv[1])
    ranks = sample_pagerank(corpus, DAMPING, SAMPLES)
    print(f"PageRank Results from Sampling (n={SAMPLES})")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")
    ranks = iterate_pagerank(corpus, DAMPING)
    print(f"PageRank Results from Iteration")
    for page in sorted(ranks):
        print(f"  {page}: {ranks[page]:.4f}")


def crawl(directory):
    pages = {}
    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue
        with open(os.path.join(directory, filename)) as f:
            content = f.read()
            links = re.findall(r'<a\s+(?:[^>]*?)href="([^"]*)"', content)
            pages[filename] = set(links) - {filename}
    return pages


def transition_model(corpus, page, damping_factor):
    prob = {}
    total_pages = len(corpus)
    link_count = len(corpus[page])
    if link_count == 0:
        for p in corpus:
            prob[p] = 1 / total_pages
        return prob
    for p in corpus:
        prob[p] = (1 - damping_factor) / total_pages
    for linked in corpus[page]:
        prob[linked] += damping_factor / link_count
    return prob


def sample_pagerank(corpus, damping_factor, n):
    samples = {}
    page = random.choice(list(corpus.keys()))
    for _ in range(n):
        samples[page] = samples.get(page, 0) + 1
        model = transition_model(corpus, page, damping_factor)
        page = random.choices(list(model.keys()), weights=model.values(), k=1)[0]
    return {p: samples[p] / n for p in corpus}


def iterate_pagerank(corpus, damping_factor):
    total = len(corpus)
    ranks = {p: 1 / total for p in corpus}
    while True:
        new_ranks = {}
        for page in corpus:
            rank = (1 - damping_factor) / total
            for linking_page, links in corpus.items():
                if links and page in links:
                    rank += damping_factor * ranks[linking_page] / len(links)
                elif not links:
                    rank += damping_factor * ranks[linking_page] / total
            new_ranks[page] = rank
        if all(abs(new_ranks[p] - ranks[p]) < 0.001 for p in corpus):
            return new_ranks
        ranks = new_ranks


if __name__ == "__main__":
    main()

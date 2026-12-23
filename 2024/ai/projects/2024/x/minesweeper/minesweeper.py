import itertools
import random


class Minesweeper:
    def __init__(self, height=8, width=8, mines=8):
        self.height = height
        self.width = width
        self.mines = set()
        self.board = [[False] * width for _ in range(height)]
        self.cells = {(i, j) for i in range(height) for j in range(width)}
        self.knowledge = []

    def nearby_mines(self, cell):
        return sum(1 for n in self.neighbors(cell) if n in self.mines)

    def neighbors(self, cell):
        i, j = cell
        return {(i + di, j + dj) for di in [-1, 0, 1] for dj in [-1, 0, 1]
                if (di, dj) != (0, 0) and 0 <= i + di < self.height and 0 <= j + dj < self.width}

    def mark_mine(self, cell):
        self.mines.add(cell)
        for sentence in self.knowledge:
            sentence.mark_mine(cell)

    def mark_safe(self, cell):
        for sentence in self.knowledge:
            sentence.mark_safe(cell)

    def add_knowledge(self, cell, count):
        self.mark_safe(cell)
        undetermined = {n for n in self.neighbors(cell) if n not in self.mines and n not in self.safes}
        new_sentence = Sentence(undetermined, count)
        self.knowledge.append(new_sentence)
        self.update_knowledge()

    def update_knowledge(self):
        new_sentences = []
        for s1, s2 in itertools.combinations(self.knowledge, 2):
            if s1 == s2:
                continue
            if s1.cells.issubset(s2.cells):
                new = Sentence(s2.cells - s1.cells, s2.count - s1.count)
                if new not in self.knowledge and new not in new_sentences:
                    new_sentences.append(new)
            if s2.cells.issubset(s1.cells):
                new = Sentence(s1.cells - s2.cells, s1.count - s2.count)
                if new not in self.knowledge and new not in new_sentences:
                    new_sentences.append(new)
        self.knowledge.extend(new_sentences)

        for sentence in self.knowledge[:]:
            if sentence.cells == set():
                self.knowledge.remove(sentence)
            mines = sentence.known_mines()
            safes = sentence.known_safes()
            if mines:
                for m in mines: self.mark_mine(m)
            if safes:
                for s in safes: self.mark_safe(s)

    def make_safe_move(self):
        for cell in self.cells - self.mines:
            if cell not in self.safes:
                return cell
        return None

    def make_random_move(self):
        choices = list(self.cells - self.mines - self.safes)
        if not choices:
            return None
        return random.choice(choices)


class Sentence:
    def __init__(self, cells, count):
        self.cells = set(cells)
        self.count = count
        self.mines = set()
        self.safes = set()

    def __eq__(self, other):
        return self.cells == other.cells and self.count == other.count

    def __str__(self):
        return f"{self.cells} = {self.count}"

    def known_mines(self):
        if len(self.cells) == self.count:
            return self.cells.copy()
        return set()

    def known_safes(self):
        if self.count == 0:
            return self.cells.copy()
        return set()

    def mark_mine(self, cell):
        if cell in self.cells:
            self.cells.remove(cell)
            self.count -= 1

class Variable:
    def __init__(self, i, j, direction, length):
        self.i = i
        self.j = j
        self.direction = direction
        self.length = length
        self.cells = set()
        for k in range(length):
            if direction == "across":
                self.cells.add((i, j + k))
            else:
                self.cells.add((i + k, j))

    def __hash__(self):
        return hash((self.i, self.j, self.direction, self.length))

    def __eq__(self, other):
        return (self.i, self.j, self.direction, self.length) == (other.i, other.j, other.direction, other.length)


class Crossword:
    def __init__(self, structure_file, words_file):
        with open(structure_file) as f:
            contents = f.read().splitlines()
        self.height = len(contents)
        self.width = max(len(line) for line in contents)
        self.structure = []
        for line in contents:
            self.structure.append(line.ljust(self.width))

        self.words = set()
        with open(words_file) as f:
            for line in f:
                self.words.add(line.strip())

        self.variables = set()
        for i in range(self.height):
            for j in range(self.width):
                if self.structure[i][j] == "_":
                    if j + 1 < self.width and self.structure[i][j + 1] == "_":
                        length = 1
                        while j + length < self.width and self.structure[i][j + length] == "_":
                            length += 1
                        self.variables.add(Variable(i, j, "across", length))
                    if i + 1 < self.height and self.structure[i + 1][j] == "_":
                        length = 1
                        while i + length < self.height and self.structure[i + length][j] == "_":
                            length += 1
                        self.variables.add(Variable(i, j, "down", length))

        self.overlaps = {}
        for v1 in self.variables:
            for v2 in self.variables:
                if v1 != v2 and self._overlap(v1, v2):
                    self.overlaps.setdefault(v1, set()).add(v2)

    def _overlap(self, v1, v2):
        shared = v1.cells & v2.cells
        if len(shared) == 1:
            i, j = shared.pop()
            if v1.direction == "across":
                v1_idx = j - v1.j
                v2_idx = i - v2.i
            else:
                v1_idx = i - v1.i
                v2_idx = j - v2.j
            return (v1_idx, v2_idx)
        return None

    def neighbors(self, var):
        return self.overlaps.get(var, set())


def main():
    structure_file = "data/structure0.txt"
    words_file = "data/words0.txt"
    crossword = Crossword(structure_file, words_file)

    assignment = {}
    result = solve(crossword, assignment)
    if result is None:
        print("No solution")
    else:
        print("Solution found")


def solve(crossword, assignment):
    if len(assignment) == len(crossword.variables):
        return assignment
    var = select_unassigned_variable(crossword, assignment)
    for value in crossword.words:
        if value not in assignment and len(value) == var.length:
            assignment[var] = value
            if is_consistent(var, value, assignment, crossword):
                result = solve(crossword, assignment)
                if result is not None:
                    return result
            del assignment[var]
    return None


def select_unassigned_variable(crossword, assignment):
    unassigned = [v for v in crossword.variables if v not in assignment]
    return min(unassigned, key=lambda v: (len(crossword.neighbors(v) - set(assignment)), -len(v.cells)))


def is_consistent(var, value, assignment, crossword):
    for neighbor in crossword.neighbors(var):
        if neighbor in assignment:
            shared = var.cells & neighbor.cells
            if shared:
                i, j = shared.pop()
                if var.direction == "across":
                    v_idx = j - var.j
                    n_idx = i - neighbor.i
                else:
                    v_idx = i - var.i
                    n_idx = j - neighbor.j
                if value[v_idx] != assignment[neighbor][n_idx]:
                    return False
    return True


if __name__ == "__main__":
    main()

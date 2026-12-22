import math
import random
import time


class Nim:
    def __init__(self, initial=[1, 3, 5, 7]):
        self.piles = initial[:]
        self.player = 0
        self.winner = None

    @property
    def terminal(self):
        return all(p == 0 for p in self.piles)

    def move(self, pile, count):
        if count > self.piles[pile]:
            raise ValueError
        self.piles[pile] -= count
        self.player = 1 - self.player
        if self.terminal:
            self.winner = 1 - self.player


class AI:
    def __init__(self, alpha=0.5, epsilon=0.1):
        self.q = {}
        self.alpha = alpha
        self.epsilon = epsilon

    def update(self, state_old, action, state_new, reward):
        old = self.get_q(state_old, action)
        self.q[(state_old, action)] = old + self.alpha * (reward + self.max_q(state_new) - old)

    def get_q(self, state, action):
        return self.q.get((state, action), 0)

    def max_q(self, state):
        actions = [(i, n) for i, pile in enumerate(state) for n in range(1, pile + 1)]
        if not actions:
            return 0
        return max(self.get_q(state, a) for a in actions)

    def choose_action(self, state):
        actions = [(i, n) for i, pile in enumerate(state) for n in range(1, pile + 1)]
        if random.random() < self.epsilon:
            return random.choice(actions)
        return max(actions, key=lambda a: self.get_q(state, a))


def train(n):
    ai = AI()
    for _ in range(n):
        game = Nim()
        states = []
        while not game.terminal:
            state = tuple(game.piles)
            action = ai.choose_action(state)
            states.append((state, action))
            pile, count = action
            game.move(pile, count)
        reward = 1 if game.winner == 0 else -1
        for state, action in reversed(states[1:]):
            ai.update(state, action, state, 0)
            reward = -reward
        if states:
            ai.update(states[0][0], states[0][1], states[0][0], reward)
    return ai


def play(ai, human_player=None):
    game = Nim()
    while True:
        print(f"Piles: {game.piles}")
        if game.player == human_player:
            pile = int(input("Choose pile: "))
            count = int(input("Choose count: "))
            game.move(pile, count)
        else:
            pile, count = ai.choose_action(tuple(game.piles))
            game.move(pile, count)
            print(f"AI removes {count} from pile {pile}")
        if game.terminal:
            break
    print(f"Winner: Player {game.winner}")


if __name__ == "__main__":
    ai = train(10000)
    play(ai, human_player=1)

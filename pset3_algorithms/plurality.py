#!/usr/bin/python3
# PSet 3: Plurality - anhduc777
# Run an election using the plurality voting method

import sys

# Update votes only if candidate is valid, and is not already voted for
def vote(votes, name, voter):
    if name in voter:
        votes[name] += 1
        return True
    return False

def print_winner(votes, candidates):
    max_votes = 0
    winners = []
    for candidate in candidates:
        if votes[candidate] > max_votes:
            max_votes = votes[candidate]
            winners = [candidate]
        elif votes[candidate] == max_votes:
            winners.append(candidate)
    
    for winner in winners:
        print(winner)

def print_board(votes, candidates):
    for candidate in candidates:
        print(f"{candidate}: {votes[candidate]} votes")
    print()

def tabulate(votes, candidates, ballots):
    for ballot in ballots:
        vote(votes, ballot[0], candidates)

def main():
    # Check for invalid number of command line arguments
    if len(sys.argv) != 3 and len(sys.argv) != 4:
        print("Usage: plurality [candidate ...]")
        sys.exit(1)

    candidates = sys.argv[1:-1]
    ballots = sys.argv[-1].split(",") if len(sys.argv) > 2 else []

    # Keep track of vote totals
    votes = {candidate: 0 for candidate in candidates}

    # Tabulate votes
    tabulate(votes, candidates, ballots)

    # Print the board
    print_board(votes, candidates)

    # Print the winner
    print_winner(votes, candidates)

if __name__ == "__main__":
    main()

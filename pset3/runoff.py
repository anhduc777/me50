#!/usr/bin/python3
# PSet 3: Runoff - anhduc777
# Run an election using the runoff voting method

import sys
import copy

USAGE = "python3 runoff.py [candidate ...]"

def main():
    # Check for invalid number of command line arguments
    if len(sys.argv) < 4:
        print(USAGE)
        sys.exit(1)

    # Check for invalid voter preferences
    for i in range(2, len(sys.argv)):
        for j in range(i + 1, len(sys.argv)):
            if sys.argv[i] == sys.argv[j]:
                print("Candidates must be unique.")
                sys.exit(1)

    candidates = sys.argv[1:-1]
    voters = sys.argv[-1].split(",")
    
    # Initialize voter preferences as a 2D list
    voter_preferences = []
    for i in range(2, len(sys.argv) - len(candidates)):
        pref = sys.argv[i].split("_")
        for candidate in pref:
            if candidate not in candidates:
                print("Invalid voter preferences.")
                sys.exit(1)
        voter_preferences.append(pref)

    # Keep track of vote totals
    num_voters = len(voter_preferences)
    num_candidates = len(candidates)
    votes = {candidate: 0 for candidate in candidates}
    eliminated = {candidate: False for candidate in candidates}

    # Run elections until we have a winner
    while True:
        # Count votes for each remaining candidate
        for voter in voter_preferences:
            for candidate in voter:
                if not eliminated[candidate]:
                    votes[candidate] += 1
                    break

        # Check if someone has more than 50% of the votes
        max_vote_count = 0
        has_winner = False
        for candidate in candidates:
            if votes[candidate] > max_vote_count:
                max_vote_count = votes[candidate]
            if votes[candidate] > num_voters / 2:
                has_winner = True
                break
        
        if has_winner:
            for candidate in candidates:
                if votes[candidate] > num_voters / 2:
                    print(candidate)
                    break
            return

        # Find the minimum number of votes
        min_vote_count = num_voters
        for candidate in candidates:
            if not eliminated[candidate] and votes[candidate] < min_vote_count:
                min_vote_count = votes[candidate]

        # Eliminate candidates with the fewest votes
        for candidate in candidates:
            if votes[candidate] == min_vote_count:
                eliminated[candidate] = True
        
        # Reset vote counts
        for candidate in candidates:
            votes[candidate] = 0

        # Check if only one candidate remains
        if sum(1 for c in candidates if not eliminated[c]) == 1:
            for candidate in candidates:
                if not eliminated[candidate]:
                    print(candidate)
                    return

if __name__ == "__main__":
    main()

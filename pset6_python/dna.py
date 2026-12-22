# PSet 6: DNA - anhduc777
# Find longest consecutive repeat of STRs

import csv
import sys

def main():
    if len(sys.argv) != 3:
        print("Usage: python dna.py data.csv sequence.txt")
        sys.exit(1)
    
    # Read database
    with open(sys.argv[1], 'r') as f:
        reader = csv.reader(f)
        headers = next(reader)
        STRs = headers[1:]
        people = []
        for row in reader:
            people.append(dict(zip(headers, row)))
    
    # Read DNA sequence
    with open(sys.argv[2], 'r') as f:
        sequence = f.read().strip()
    
    # Find longest run of each STR
    str_counts = {}
    for str_name in STRs:
        max_count = 0
        str_len = len(str_name)
        for i in range(len(sequence)):
            count = 0
            while sequence[i:i+str_len] == str_name:
                count += 1
                i += str_len
            if count > max_count:
                max_count = count
        str_counts[str_name] = str(max_count)
    
    # Match against database
    for person in people:
        match = True
        for str_name in STRs:
            if int(person[str_name]) != str_counts[str_name]:
                match = False
                break
        if match:
            print(person['name'])
            return
    
    print("No match")

if __name__ == "__main__":
    main()

import sys
import csv
from collections import deque

names = {}
people = {}

with open("small/people.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        people[row["id"]] = {"name": row["name"], "birth": row["birth"], "movies": set()}
        names[row["name"].lower()] = row["id"]

with open("small/movies.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        for pid in row["stars"].split():
            people[pid]["movies"].add(row["id"])

with open("small/stars.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            people[row["person_id"]]["movies"].add(row["movie_id"])
        except KeyError:
            pass


def main():
    source_id = person_id_for_name(input("Name: "))
    if source_id is None:
        sys.exit("Person not found")
    target_id = person_id_for_name(input("Name: "))
    if target_id is None:
        sys.exit("Person not found")

    path = shortest_path(source_id, target_id)
    if path is None:
        print("Not connected.")
    else:
        degrees_count = len(path)
        print(f"{degrees_count} degrees of separation.")
        for i, (a, b) in enumerate(path):
            movie = next(m for m in people[a]["movies"] if m in people[b]["movies"])
            print(f"{i + 1}: {people[a]['name']} and {people[b]['name']} starred in {movie}")


def shortest_path(source, target):
    frontier = deque([(source, [])])
    visited = {source}
    while frontier:
        person, path = frontier.popleft()
        for movie_id in people[person]["movies"]:
            for other_id in people:
                if other_id == person or other_id in visited:
                    continue
                if movie_id not in people[other_id]["movies"]:
                    continue
                new_path = path + [(person, other_id)]
                if other_id == target:
                    return new_path
                visited.add(other_id)
                frontier.append((other_id, new_path))
    return None


def person_id_for_name(name):
    person_ids = list(names.get(name.lower(), set()))
    if len(person_ids) == 0:
        return None
    elif len(person_ids) > 1:
        print(f"Which '{name}'?")
        for person_id in person_ids:
            person = people[person_id]
            name = person["name"]
            birth = person["birth"]
            print(f"ID: {person_id}, Name: {name}, Birth: {birth}")
        try:
            person_id = input("Intended Person ID: ")
            if person_id in person_ids:
                return person_id
        except ValueError:
            pass
        return None
    else:
        return person_ids[0]


if __name__ == "__main__":
    main()

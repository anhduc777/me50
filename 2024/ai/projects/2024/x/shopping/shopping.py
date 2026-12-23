import csv
import sys
from sklearn.neighbors import KNeighborsClassifier

TESTING_DATA = "shopping/testing.csv"
TRAINING_DATA = "shopping/training.csv"


def load_data(filename):
    data, labels = [], []
    with open(filename) as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            evidence = [
                int(row[0]), float(row[1]), int(row[2]), float(row[3]),
                int(row[4]), float(row[5]), float(row[6]), float(row[7]),
                int(row[8]), float(row[9]), int(row[10]),
                row[11].count("."), row[12].count("."), int(row[13]), int(row[14]),
            ]
            labels.append(1 if row[15] == "TRUE" else 0)
            data.append(evidence)
    return data, labels


def train_model(evidence, labels):
    return KNeighborsClassifier(n_neighbors=1).fit(evidence, labels)


def evaluate(model, evidence, labels):
    predictions = model.predict(evidence)
    correct = sum(p == l for p, l in zip(predictions, labels))
    positive_id = [i for i, l in enumerate(labels) if l == 1]
    negative_id = [i for i, l in enumerate(labels) if l == 0]
    true_positive = sum(model.predict([evidence[i]]) == labels[i] for i in positive_id)
    true_negative = sum(model.predict([evidence[i]]) == labels[i] for i in negative_id)
    sensitivity = true_positive / len(positive_id) if positive_id else 0
    specificity = true_negative / len(negative_id) if negative_id else 0
    return correct / len(labels), sensitivity, specificity


def main():
    evidence, labels = load_data(TRAINING_DATA)
    model = train_model(evidence, labels)
    test_evidence, test_labels = load_data(TESTING_DATA)
    accuracy, sensitivity, specificity = evaluate(model, test_evidence, test_labels)
    print(f"Correct: {accuracy * 100:.2f}%")
    print(f"True Positive Rate: {sensitivity * 100:.2f}%")
    print(f"True Negative Rate: {specificity * 100:.2f}%")


if __name__ == "__main__":
    main()

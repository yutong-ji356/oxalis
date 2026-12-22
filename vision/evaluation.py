def evaluate(scores, labels, threshold):
    tp = fp = tn = fn = 0

    for score, label in zip(scores, labels):
        prediction = score >= threshold

        if prediction and label:
            tp += 1 #true positive

        elif prediction and not label:
            fp += 1 #false positive

        elif not prediction and label:
            fn += 1 #true negative

        else:
            tn += 1 #false negative

    accuracy = (tp + tn) / len(scores)

    precision = tp / (tp + fp) if tp + fp else 0

    recall = tp / (tp + fn) if tp + fn else 0

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn
    }


if __name__ == "__main__":
    scores = [
        0.98, 0.92, 0.88, 0.82, 0.79,
        0.87, 0.81, 0.72, 0.65, 0.59
    ]

    labels = [
        True, True, True, True, True,
        False, False, False, False, False
    ]

    for threshold in [0.75, 0.80, 0.85, 0.90, 0.95]:
        result = evaluate(scores, labels, threshold)

        print("\nThreshold:", threshold)

        for key, value in result.items():
            print(key, ":", value)



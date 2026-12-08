"""Calculate common evaluation metrics for a binary classifier.

Run from the repository root with:
    python ML/classification_metrics.py
"""


def binary_classification_metrics(y_true, y_pred):
    """Return accuracy, precision, recall, and F1 for labels 0 and 1."""
    y_true = list(y_true)
    y_pred = list(y_pred)

    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have the same length")
    if not y_true:
        raise ValueError("at least one prediction is required")
    if any(label not in (0, 1) for label in (*y_true, *y_pred)):
        raise ValueError("labels must be 0 or 1")

    true_positive = sum(actual == 1 and predicted == 1
                        for actual, predicted in zip(y_true, y_pred))
    true_negative = sum(actual == 0 and predicted == 0
                        for actual, predicted in zip(y_true, y_pred))
    false_positive = sum(actual == 0 and predicted == 1
                         for actual, predicted in zip(y_true, y_pred))
    false_negative = sum(actual == 1 and predicted == 0
                         for actual, predicted in zip(y_true, y_pred))

    accuracy = (true_positive + true_negative) / len(y_true)
    precision = (true_positive / (true_positive + false_positive)
                 if true_positive + false_positive else 0.0)
    recall = (true_positive / (true_positive + false_negative)
              if true_positive + false_negative else 0.0)
    f1 = (2 * precision * recall / (precision + recall)
          if precision + recall else 0.0)

    return {
        "true_positive": true_positive,
        "true_negative": true_negative,
        "false_positive": false_positive,
        "false_negative": false_negative,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }


if __name__ == "__main__":
    actual = [1, 0, 1, 1, 0, 0, 1, 0]
    predicted = [1, 0, 1, 0, 0, 1, 1, 0]

    for metric, value in binary_classification_metrics(actual, predicted).items():
        if metric in {"accuracy", "precision", "recall", "f1"}:
            print(f"{metric.replace('_', ' ').title()}: {value:.2f}")
        else:
            print(f"{metric.replace('_', ' ').title()}: {value}")

"""Train a Random Forest classifier on scikit-learn's breast cancer dataset.

Run from the repository root with:
    python ML/random_forest_classifier.py

Requires scikit-learn.
"""

from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


def main():
    dataset = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        dataset.data,
        dataset.target,
        test_size=0.2,
        random_state=42,
        stratify=dataset.target,
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced",
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Test accuracy: {accuracy:.2%}")

    top_features = sorted(
        zip(model.feature_importances_, dataset.feature_names), reverse=True
    )[:5]
    print("\nTop five features by importance:")
    for importance, feature_name in top_features:
        print(f"  {feature_name}: {importance:.3f}")


if __name__ == "__main__":
    main()

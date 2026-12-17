"""Demonstrate Extra Trees ensembles for classification and regression."""

from math import sqrt

from sklearn.datasets import make_classification, make_regression
from sklearn.ensemble import ExtraTreesClassifier, ExtraTreesRegressor
from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


def run_classification() -> None:
    """Fit randomized decision trees and report classification accuracy."""
    features, target = make_classification(
        n_samples=600,
        n_features=20,
        n_informative=8,
        n_redundant=3,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.3, random_state=42, stratify=target
    )
    model = ExtraTreesClassifier(
        n_estimators=200,
        max_features="sqrt",
        random_state=42,
        n_jobs=-1,
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print(f"Classification accuracy: {accuracy_score(y_test, predictions):.3f}")


def run_regression() -> None:
    """Fit randomized decision trees and report regression errors."""
    features, target = make_regression(
        n_samples=600,
        n_features=20,
        n_informative=8,
        noise=20,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.3, random_state=42
    )
    model = ExtraTreesRegressor(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    rmse = sqrt(mean_squared_error(y_test, predictions))
    print(f"Regression R²: {r2_score(y_test, predictions):.3f}")
    print(f"Regression RMSE: {rmse:.2f}")
    print(f"Regression MAE: {mean_absolute_error(y_test, predictions):.2f}")


if __name__ == "__main__":
    run_classification()
    run_regression()

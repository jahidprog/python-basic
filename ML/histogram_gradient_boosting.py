"""Demonstrate histogram-based gradient boosting for two prediction tasks."""

from math import sqrt

from sklearn.datasets import make_classification, make_regression
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


def run_classification() -> None:
    """Fit a histogram gradient boosting classifier."""
    features, target = make_classification(
        n_samples=800,
        n_features=20,
        n_informative=8,
        n_redundant=3,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.25, random_state=42, stratify=target
    )

    model = HistGradientBoostingClassifier(
        max_iter=150,
        max_leaf_nodes=15,
        learning_rate=0.1,
        random_state=42,
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print(f"Classification accuracy: {accuracy_score(y_test, predictions):.3f}")


def run_regression() -> None:
    """Fit a histogram gradient boosting regressor."""
    features, target = make_regression(
        n_samples=800,
        n_features=20,
        n_informative=8,
        noise=20,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.25, random_state=42
    )

    model = HistGradientBoostingRegressor(
        max_iter=150,
        max_leaf_nodes=15,
        learning_rate=0.1,
        random_state=42,
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    rmse = sqrt(mean_squared_error(y_test, predictions))
    print(f"Regression R²: {r2_score(y_test, predictions):.3f}")
    print(f"Regression RMSE: {rmse:.2f}")
    print(f"Regression MAE: {mean_absolute_error(y_test, predictions):.2f}")


if __name__ == "__main__":
    run_classification()
    run_regression()

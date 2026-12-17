"""Demonstrate voting ensembles for classification and regression."""

from math import sqrt

from sklearn.datasets import make_classification, make_regression
from sklearn.ensemble import VotingClassifier, VotingRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC, SVR
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor


def run_classification() -> None:
    """Train and report a hard-voting classifier."""
    features, target = make_classification(
        n_samples=500,
        n_features=20,
        n_informative=5,
        n_redundant=2,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.3,
        random_state=42,
        stratify=target,
    )

    model = VotingClassifier(
        estimators=[
            ("logistic", make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))),
            ("svc", make_pipeline(StandardScaler(), SVC())),
            ("tree", DecisionTreeClassifier(max_depth=3, random_state=42)),
        ],
        voting="hard",
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print("Classification accuracy:", f"{accuracy_score(y_test, predictions):.3f}")


def run_regression() -> None:
    """Train and report a voting regressor."""
    features, target = make_regression(
        n_samples=500,
        n_features=20,
        n_informative=5,
        noise=20,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.3, random_state=42
    )

    model = VotingRegressor(
        estimators=[
            ("linear", make_pipeline(StandardScaler(), LinearRegression())),
            ("svr", make_pipeline(StandardScaler(), SVR())),
            ("tree", DecisionTreeRegressor(max_depth=3, random_state=42)),
        ]
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    rmse = sqrt(mean_squared_error(y_test, predictions))
    print("Regression R²:", f"{r2_score(y_test, predictions):.3f}")
    print("Regression RMSE:", f"{rmse:.2f}")
    print("Regression MAE:", f"{mean_absolute_error(y_test, predictions):.2f}")


if __name__ == "__main__":
    run_classification()
    run_regression()

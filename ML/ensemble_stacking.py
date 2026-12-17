"""Demonstrate stacking ensembles for classification and regression."""

from math import sqrt

from sklearn.datasets import make_classification, make_regression
from sklearn.ensemble import StackingClassifier, StackingRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC, SVR
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor


def run_classification() -> None:
    """Fit base classifiers and a logistic regression meta-model."""
    features, target = make_classification(
        n_samples=600,
        n_features=20,
        n_informative=8,
        n_redundant=3,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.3,
        random_state=42,
        stratify=target,
    )

    model = StackingClassifier(
        estimators=[
            ("logistic", make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))),
            ("svc", make_pipeline(StandardScaler(), SVC(probability=True))),
            ("tree", DecisionTreeClassifier(max_depth=4, random_state=42)),
        ],
        final_estimator=LogisticRegression(max_iter=1000),
        cv=5,
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print(f"Classification accuracy: {accuracy_score(y_test, predictions):.3f}")


def run_regression() -> None:
    """Fit base regressors and a ridge meta-model."""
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

    model = StackingRegressor(
        estimators=[
            ("ridge", make_pipeline(StandardScaler(), Ridge())),
            ("svr", make_pipeline(StandardScaler(), SVR())),
            ("tree", DecisionTreeRegressor(max_depth=4, random_state=42)),
        ],
        final_estimator=Ridge(),
        cv=5,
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

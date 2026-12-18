"""Compare classification and regression models with cross-validation."""

from sklearn.datasets import make_classification, make_regression
from sklearn.ensemble import (
    HistGradientBoostingClassifier,
    HistGradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor,
)
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def compare_classifiers() -> None:
    """Report mean and standard deviation of five-fold accuracy scores."""
    features, target = make_classification(
        n_samples=800,
        n_features=20,
        n_informative=8,
        n_redundant=3,
        random_state=42,
    )
    models = {
        "Logistic regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "Random forest": RandomForestClassifier(n_estimators=150, random_state=42),
        "Histogram gradient boosting": HistGradientBoostingClassifier(random_state=42),
    }
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    print("Classification: five-fold accuracy")
    for name, model in models.items():
        scores = cross_val_score(model, features, target, cv=folds, scoring="accuracy")
        print(f"{name}: {scores.mean():.3f} ± {scores.std():.3f}")


def compare_regressors() -> None:
    """Report mean and standard deviation of five-fold R² scores."""
    features, target = make_regression(
        n_samples=800,
        n_features=20,
        n_informative=8,
        noise=20,
        random_state=42,
    )
    models = {
        "Ridge regression": make_pipeline(StandardScaler(), Ridge()),
        "Random forest": RandomForestRegressor(n_estimators=150, random_state=42),
        "Histogram gradient boosting": HistGradientBoostingRegressor(random_state=42),
    }
    folds = KFold(n_splits=5, shuffle=True, random_state=42)

    print("\\nRegression: five-fold R²")
    for name, model in models.items():
        scores = cross_val_score(model, features, target, cv=folds, scoring="r2")
        print(f"{name}: {scores.mean():.3f} ± {scores.std():.3f}")


if __name__ == "__main__":
    compare_classifiers()
    compare_regressors()

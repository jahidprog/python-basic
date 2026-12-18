"""Rank regression features with permutation importance."""

from sklearn.datasets import make_regression
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split


def main() -> None:
    """Fit a regressor, score it, and rank features by importance."""
    features, target = make_regression(
        n_samples=800,
        n_features=12,
        n_informative=6,
        noise=18,
        random_state=42,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.25, random_state=42
    )

    model = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    print(f"Test R²: {r2_score(y_test, predictions):.3f}")

    result = permutation_importance(
        model, x_test, y_test, n_repeats=10, random_state=42, n_jobs=-1
    )
    ranked_features = sorted(
        enumerate(result.importances_mean), key=lambda item: item[1], reverse=True
    )
    print("\nPermutation importance (larger means more useful to this model):")
    for feature_index, importance in ranked_features:
        print(f"Feature {feature_index}: {importance:.4f}")


if __name__ == "__main__":
    main()

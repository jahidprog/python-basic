"""Reduce the Iris dataset to two principal components with PCA.

Run from the repository root with:
    python ML/principal_component_analysis.py

Requires scikit-learn.
"""

from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def main():
    iris = load_iris()
    features = StandardScaler().fit_transform(iris.data)

    pca = PCA(n_components=2)
    reduced_features = pca.fit_transform(features)

    print(f"Original feature count: {features.shape[1]}")
    print(f"Reduced feature count: {reduced_features.shape[1]}")
    print("Variance retained by each component:")
    for component, ratio in enumerate(pca.explained_variance_ratio_, start=1):
        print(f"  Component {component}: {ratio:.1%}")
    print(f"Total variance retained: {pca.explained_variance_ratio_.sum():.1%}")

    print("\nFirst five rows after reduction:")
    for row, label in zip(reduced_features[:5], iris.target[:5]):
        print(f"  {row[0]:7.3f} {row[1]:7.3f}  (class: {iris.target_names[label]})")


if __name__ == "__main__":
    main()

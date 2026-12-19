"""Cluster simple two-dimensional data with K-means.

Run from the repository root with:
    python ML/k_means_clustering.py

Requires NumPy and scikit-learn.
"""

import numpy as np
from sklearn.cluster import KMeans


def main():
    # Each row is one point with x and y coordinates. The groups are not
    # provided to K-means; the algorithm discovers them from the coordinates.
    points = np.array([
        [1.0, 1.5], [1.5, 2.0], [2.0, 1.0], [2.2, 1.8],
        [7.0, 7.5], [7.5, 8.0], [8.0, 7.0], [8.2, 7.8],
        [4.0, 10.0], [4.5, 10.5], [5.0, 9.5], [5.2, 10.2],
    ])

    model = KMeans(n_clusters=3, random_state=42, n_init=10)
    cluster_labels = model.fit_predict(points)

    print("Cluster centers:")
    for cluster_id, center in enumerate(model.cluster_centers_):
        print(f"  Cluster {cluster_id}: ({center[0]:.2f}, {center[1]:.2f})")

    print("\nPoint assignments:")
    for point, cluster_id in zip(points, cluster_labels):
        print(f"  ({point[0]:.1f}, {point[1]:.1f}) -> cluster {cluster_id}")

    print(f"\nInertia: {model.inertia_:.2f}")
    print("Inertia is the sum of squared distances from points to their cluster centers.")


if __name__ == "__main__":
    main()

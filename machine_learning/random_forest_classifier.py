"""Random Forest Classifier example with a deterministic accuracy helper."""

from __future__ import annotations

import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


def evaluate_random_forest_accuracy(
    n_samples: int = 200,
    n_features: int = 6,
    test_size: float = 0.25,
    n_estimators: int = 50,
    random_state: int = 42,
) -> float:
    """Train a RandomForestClassifier with a fixed seed and return accuracy.

    >>> acc = evaluate_random_forest_accuracy(random_state=42)
    >>> acc > 0.8
    True
    >>> evaluate_random_forest_accuracy(n_samples=1)
    Traceback (most recent call last):
        ...
    ValueError: n_samples must be at least 4 to split into train and test sets.
    >>> evaluate_random_forest_accuracy(test_size=1.5)
    Traceback (most recent call last):
        ...
    ValueError: test_size must be strictly between 0.0 and 1.0.
    """
    if n_samples < 4:
        raise ValueError("n_samples must be at least 4 to split into train and test sets.")
    if not (0.0 < test_size < 1.0):
        raise ValueError("test_size must be strictly between 0.0 and 1.0.")
    if n_estimators < 1:
        raise ValueError("n_estimators must be at least 1.")

    features, target = make_classification(
        n_samples=n_samples,
        n_features=n_features,
        n_informative=min(4, n_features),
        n_redundant=0,
        random_state=random_state,
    )
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=test_size,
        random_state=random_state,
        stratify=target,
    )
    classifier = RandomForestClassifier(
        n_estimators=n_estimators,
        random_state=random_state,
    )
    classifier.fit(x_train, y_train)
    predictions: np.ndarray = classifier.predict(x_test)
    return float(accuracy_score(y_test, predictions))


def main() -> None:
    """Run a demonstration of the Random Forest Classifier."""
    accuracy = evaluate_random_forest_accuracy(random_state=42)
    print(f"Random Forest accuracy: {accuracy:.4f}")


if __name__ == "__main__":
    main()

"""
SEFR (Simple, Effective and Fast linear classifieR)

SEFR trains a linear classifier in a single pass over the data. It has no
iterations, no learning rate and no hyperparameters, which is why it can train on
very small devices such as microcontrollers.

For two classes, every feature is first min-max scaled to [0, 1] with the training
data. With p and n the means of a feature over the positive and the negative
samples, its weight is

    w = (p - n) / (p + n)

so every weight lies in [-1, 1]. The threshold b is the average of the two classes'
mean scores w . x, each weighted by the size of the other class. A sample is
positive when w . x - b > 0.

With more than two classes, one weight vector is trained per class (one-vs-rest)
and the class with the largest score w . x - b is predicted.

Time Complexity:  O(n_samples * n_features * n_classes) to train,
                  O(n_features * n_classes) to predict one sample
Space Complexity: O(n_features * n_classes) for the model

Reference:
    H. Keshavarz, M. S. Abadeh, R. Rawassizadeh, "SEFR: A Fast Linear-Time
    Classifier for Ultra-Low Power Devices", https://arxiv.org/abs/2006.04620
"""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class SefrModel:
    """Weights, thresholds and scaling of a fitted SEFR classifier."""

    classes: np.ndarray
    weights: np.ndarray
    bias: np.ndarray
    feature_min: np.ndarray
    feature_range: np.ndarray


def fit(features: np.ndarray, labels: np.ndarray) -> SefrModel:
    """
    Train SEFR on rows of features with one label per row.

    The weights are worked out by hand in this example. After scaling, class 0 has
    rows [0, 0] and [0, 1], class 1 has [1, 0] and [1, 1], so p = [1, 0.5],
    n = [0, 0.5], w = [1, 0], the scores are 0, 0, 1, 1 and the threshold is 0.5.

    >>> x = np.array([[2, 10], [2, 20], [4, 10], [4, 20]])
    >>> model = fit(x, np.array([0, 0, 1, 1]))
    >>> model.weights.tolist()
    [[1.0, 0.0]]
    >>> model.bias.tolist()
    [0.5]

    Two classes give one weight vector, more classes give one per class.

    >>> fit(np.eye(3), np.array([0, 1, 2])).weights.shape
    (3, 3)

    >>> fit(np.array([[1.0], [2.0]]), np.array([0, 0]))
    Traceback (most recent call last):
        ...
    ValueError: SEFR needs at least two classes.
    >>> fit(np.array([[1.0], [2.0]]), np.array([0]))
    Traceback (most recent call last):
        ...
    ValueError: features and labels must have the same number of rows.
    >>> fit(np.array([[1.0], [np.nan]]), np.array([0, 1]))
    Traceback (most recent call last):
        ...
    ValueError: features must be a 2D array of finite numbers.
    """
    features = np.asarray(features, dtype=float)
    labels = np.asarray(labels)
    if features.ndim != 2 or features.shape[1] == 0 or not np.isfinite(features).all():
        raise ValueError("features must be a 2D array of finite numbers.")
    if labels.shape != (features.shape[0],):
        raise ValueError("features and labels must have the same number of rows.")
    classes = np.unique(labels)
    if len(classes) < 2:
        raise ValueError("SEFR needs at least two classes.")

    feature_min = features.min(axis=0)
    feature_range = features.max(axis=0) - feature_min
    feature_range[feature_range == 0] = 1.0  # a constant feature ends up at 0
    scaled = (features - feature_min) / feature_range

    # Two classes need a single weight vector, scored for the second class.
    positives = classes[1:] if len(classes) == 2 else classes
    weights = np.zeros((len(positives), features.shape[1]))
    bias = np.zeros(len(positives))
    for k, positive in enumerate(positives):
        is_positive = labels == positive
        pos_mean = scaled[is_positive].mean(axis=0)
        neg_mean = scaled[~is_positive].mean(axis=0)
        total = pos_mean + neg_mean
        safe_total = np.where(total > 0, total, 1.0)
        weights[k] = np.where(total > 0, (pos_mean - neg_mean) / safe_total, 0.0)
        scores = scaled @ weights[k]
        n_pos, n_neg = is_positive.sum(), (~is_positive).sum()
        bias[k] = (
            n_neg * scores[is_positive].mean() + n_pos * scores[~is_positive].mean()
        ) / (n_pos + n_neg)
    return SefrModel(classes, weights, bias, feature_min, feature_range)


def decision_function(model: SefrModel, features: np.ndarray) -> np.ndarray:
    """
    Return the scores w . x - b, one row per sample and one column per weight
    vector. With two classes a positive score means the second class.

    >>> x = np.array([[2, 10], [2, 20], [4, 10], [4, 20]])
    >>> model = fit(x, np.array([0, 0, 1, 1]))
    >>> decision_function(model, np.array([[4, 15], [2, 15]])).tolist()
    [[0.5], [-0.5]]
    >>> decision_function(model, np.array([[1, 2, 3]]))
    Traceback (most recent call last):
        ...
    ValueError: features must have 2 columns, like the training data.
    """
    features = np.atleast_2d(np.asarray(features, dtype=float))
    if features.shape[1] != model.weights.shape[1]:
        n_columns = model.weights.shape[1]
        msg = f"features must have {n_columns} columns, like the training data."
        raise ValueError(msg)
    scaled = (features - model.feature_min) / model.feature_range
    return scaled @ model.weights.T - model.bias


def predict(model: SefrModel, features: np.ndarray) -> np.ndarray:
    """
    Predict a label for each row of features.

    >>> x = np.array([[1, 2], [2, 1], [2, 3], [8, 9], [9, 8], [7, 9]])
    >>> y = np.array(["a", "a", "a", "b", "b", "b"])
    >>> predict(fit(x, y), np.array([[1.5, 1.5], [8.5, 8.5]])).tolist()
    ['a', 'b']

    Three classes, one-vs-rest:

    >>> x = np.array([[0, 0], [1, 0], [0, 1], [10, 0], [11, 1], [10, 1],
    ...               [0, 10], [1, 11], [1, 10]])
    >>> y = np.array([0, 0, 0, 1, 1, 1, 2, 2, 2])
    >>> predict(fit(x, y), np.array([[0.5, 0.5], [10.5, 0.5], [0.5, 10.5]])).tolist()
    [0, 1, 2]
    """
    scores = decision_function(model, features)
    if len(model.classes) == 2:
        return np.where(scores[:, 0] > 0, model.classes[1], model.classes[0])
    return model.classes[scores.argmax(axis=1)]


if __name__ == "__main__":
    import doctest

    from sklearn.datasets import load_iris
    from sklearn.model_selection import train_test_split

    doctest.testmod()

    iris = load_iris()
    x_train, x_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.3, random_state=42
    )
    iris_model = fit(x_train, y_train)
    accuracy = (predict(iris_model, x_test) == y_test).mean()
    print(f"Iris test accuracy: {accuracy:.2f}")


import numpy as np
import pandas as pd

from sklearn.feature_selection import (
    mutual_info_regression,
    mutual_info_classif
)
from sklearn.impute import SimpleImputer


def select_filter_wrapper(
    train,
    features,
    target,
    task,
    score_fn,
    k_filter=10,
    max_features=6
):
    """
    Filter + wrapper feature selection.

    train: training data only (never the outer test season)
    features: candidate input columns
    target: target column
    task: 'regression' or 'classification'
    score_fn: function(train, validation, selected_features)
              returning a score (lower is better)

    Uses the last 3 available training seasons as chronological
    validation folds.
    """

    years = sorted(train["year"].unique())
    validation_years = years[-3:]

    folds = []
    filter_ranks = []

    for year in validation_years:
        fold_train = train[train["year"] < year].copy()
        fold_val = train[train["year"] == year].copy()

        fold_train = fold_train.dropna(subset=[target])
        fold_val = fold_val.dropna(subset=[target])

        if len(fold_train) == 0 or len(fold_val) == 0:
            continue

        X = fold_train[features].replace(
            [np.inf, -np.inf], np.nan
        )

        imputer = SimpleImputer(strategy="median")
        X = pd.DataFrame(
            imputer.fit_transform(X),
            columns=features,
            index=fold_train.index
        )

        y = fold_train[target]

        if task == "classification":
            mi = mutual_info_classif(
                X, y.astype(int), random_state=0
            )
        else:
            mi = mutual_info_regression(
                X, y, random_state=0
            )

        filter_ranks.append(
            pd.Series(mi, index=features)
        )

        folds.append((fold_train, fold_val))

    if not folds:
        raise ValueError("Not enough seasons for feature selection.")

    # Average filter scores across chronological training folds.
    filter_scores = pd.concat(
        filter_ranks, axis=1
    ).mean(axis=1).sort_values(ascending=False)

    # Keep only the best filter candidates.
    candidates = list(filter_scores.head(
        min(k_filter, len(features))
    ).index)

    # Wrapper: greedily add features that improve validation score.
    selected = []
    remaining = candidates.copy()
    history = []

    best_score = np.inf

    while remaining and len(selected) < max_features:
        results = {}

        for feature in remaining:
            trial = selected + [feature]

            scores = [
                score_fn(tr, va, trial)
                for tr, va in folds
            ]

            results[feature] = np.mean(scores)

        best_feature = min(results, key=results.get)
        candidate_score = results[best_feature]

        if candidate_score >= best_score:
            break

        selected.append(best_feature)
        remaining.remove(best_feature)
        best_score = candidate_score

        history.append({
            "number_features": len(selected),
            "added_feature": best_feature,
            "validation_score": best_score
        })

    return {
        "filter_ranking": filter_scores,
        "wrapper_features": selected,
        "wrapper_history": pd.DataFrame(history)
    }

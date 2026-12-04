import numpy as np
import pandas as pd

from sklearn.feature_selection import (
    mutual_info_regression,
    mutual_info_classif
)
from sklearn.impute import SimpleImputer


def remove_correlated_features(train, features, threshold=0.90, target=None):
    """Prune redundant inputs using absolute Spearman correlation on train only.

    When two columns exceed the limit, the one that relates more to the target
    (absolute Spearman with the target, same training rows) is kept and the
    other is dropped. Without a target, the input order is the priority order.
    """
    if not 0 < threshold <= 1:
        raise ValueError("threshold must be in (0, 1].")

    features = list(features)
    if len(features) < 2:
        return {
            "kept": features,
            "dropped": {},
            "correlation": pd.DataFrame(index=features, columns=features),
        }

    values = train.loc[:, features].apply(pd.to_numeric, errors="coerce")
    values = values.replace([np.inf, -np.inf], np.nan)
    correlation = values.corr(method="spearman").abs()

    relevance = None
    if target is not None:
        y = pd.to_numeric(train[target], errors="coerce")
        relevance = values.corrwith(y, method="spearman").abs().fillna(0)
        # most relevant first: in a redundant pair, the more relevant one is kept
        features = sorted(features, key=lambda f: -relevance[f])

    kept = []
    dropped = {}
    for feature in features:
        redundant_with = next(
            (
                prior for prior in kept
                if pd.notna(correlation.loc[prior, feature])
                and correlation.loc[prior, feature] >= threshold
            ),
            None,
        )
        if redundant_with is None:
            kept.append(feature)
        else:
            dropped[feature] = {
                "kept_instead": redundant_with,
                "abs_spearman": float(correlation.loc[redundant_with, feature]),
            }
            if relevance is not None:
                dropped[feature]["relevance_kept"] = float(relevance[redundant_with])
                dropped[feature]["relevance_dropped"] = float(relevance[feature])

    return {"kept": kept, "dropped": dropped, "correlation": correlation,
            "relevance": relevance}


def select_filter_wrapper(
    train,
    features,
    target,
    task,
    score_fn,
    k_filter=10,
    max_features=6,
    correlation_limit=0.90,
):
    """Correlation filter + mutual-information filter + forward wrapper.

    train: training data only (never the outer test season)
    features: candidate input columns
    target: target column
    task: 'regression' or 'classification'
    score_fn: function(train, validation, selected_features)
              returning a score (lower is better)

    Redundancy is measured by absolute Spearman correlation on earlier
    training seasons, before the last 3 seasons reserved for chronological
    validation. Neither validation nor outer test rows determine that filter.
    """
    years = sorted(train["year"].unique())
    validation_years = years[-3:]
    correlation_fit_years = years[:-3]
    if not correlation_fit_years:
        raise ValueError("Need at least one pre-validation training season.")

    correlation_train = train[
        train["year"].isin(correlation_fit_years)
    ]
    redundancy = remove_correlated_features(
        correlation_train, features, threshold=correlation_limit, target=target
    )
    features = redundancy["kept"]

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

    filter_scores = pd.concat(
        filter_ranks, axis=1
    ).mean(axis=1).sort_values(ascending=False)

    candidates = list(filter_scores.head(
        min(k_filter, len(features))
    ).index)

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
        "redundancy": redundancy,
        "filter_ranking": filter_scores,
        "wrapper_features": selected,
        "wrapper_history": pd.DataFrame(history)
    }

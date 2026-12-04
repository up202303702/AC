"""Training-only demographic regression fill for first-season player PIM."""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder


DEMOGRAPHIC_NUMERIC = ["age", "height", "weight"]
DEMOGRAPHIC_CATEGORICAL = ["pos"]
DEMOGRAPHIC_FEATURES = DEMOGRAPHIC_NUMERIC + DEMOGRAPHIC_CATEGORICAL


def add_player_demographics(players, master):
    master_features = master.loc[
        master["playerID"].notna(),
        ["playerID", "height", "weight", "birthYear"],
    ].drop_duplicates("playerID")
    result = players.merge(
        master_features,
        on="playerID",
        how="left",
        validate="many_to_one",
    )
    result["age"] = result["year"] - result["birthYear"]
    return result


def rookie_position_median_fill(train, test):
    rookies = train.loc[
        (train["first_season"] == 1)
        & (train["GP"] > 0)
        & train["PIM"].notna()
    ]
    if rookies.empty:
        return pd.Series(train["PIM"].median(), index=test.index)
    overall = rookies["PIM"].median()
    return test["pos"].map(rookies.groupby("pos")["PIM"].median()).fillna(overall)


def rookie_pim_regression_fill(train, test, min_training_rookies=30):
    """Predict first-season total PIM from training-rookie rate and demographics.

    The forest learns PIM per game relative to that season's league rate from
    first-season players in ``train`` only. For ``test``, it converts that rate
    to season PIM using the last known league rate and training-only, position-
    specific median games played. Missing demographics are imputed inside the
    regression pipeline. Sparse training cohorts fall back to position medians.
    """
    rookies = train.loc[
        (train["first_season"] == 1)
        & (train["GP"] > 0)
        & train["PIM"].notna()
        & train["league_rate"].gt(0)
    ].copy()

    fallback = rookie_position_median_fill(train, test)
    if len(rookies) < min_training_rookies:
        return fallback

    numeric = make_pipeline(SimpleImputer(strategy="median"))
    categorical = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore"),
    )
    preprocess = ColumnTransformer(
        [
            ("numeric", numeric, DEMOGRAPHIC_NUMERIC),
            ("position", categorical, DEMOGRAPHIC_CATEGORICAL),
        ]
    )
    model = make_pipeline(
        preprocess,
        RandomForestRegressor(
            n_estimators=150,
            min_samples_leaf=20,
            max_features=1.0,
            random_state=0,
            n_jobs=-1,
        ),
    )
    target_rate = (rookies["PIM"] / rookies["GP"]) / rookies["league_rate"]
    model.fit(rookies[DEMOGRAPHIC_FEATURES], target_rate)

    normalized_rate = np.clip(
        model.predict(test[DEMOGRAPHIC_FEATURES]), 0, None
    )
    expected_games = test["pos"].map(rookies.groupby("pos")["GP"].median())
    expected_games = expected_games.fillna(rookies["GP"].median())
    last_league_rate = test["league_rate_last"].fillna(
        rookies["league_rate"].median()
    )
    prediction = normalized_rate * last_league_rate * expected_games
    return pd.Series(prediction, index=test.index)

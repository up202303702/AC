# Experiment log

Every modeling attempt, in order: the goal (why we tried it), what we did, the result, and the decision. All results use the same test: 9 test seasons (2000–2009, no 2004), each predicted only from earlier seasons (`src/evaluation.py`). "Significant" = Wilcoxon p below 0.05 against the stated baseline.

## Task (a): ranking

| # | Goal | What we did | Result | Decision |
|---|---|---|---|---|
| A1 | Know what "good" means | Random order and same order as last season (per division) | Random 1.55, simple guess 1.07 positions off | Simple guess is the baseline to beat |
| A2 | Beat the simple guess with a model | Linear (3 and all inputs) and random forest, learning relative position `rank / div_size` | Linear 3 inputs 1.02; all inputs 1.07; forest 1.07 | Keep linear; fewer inputs did better (overlapping inputs) |
| A3 | Choose fairly, without looking at the test season | Practice test (last 3 training seasons) chooses the version before each season | Linear chose 3 inputs in 9/9 seasons: 1.02, p = 0.16 | 1.02 is honest; not proven |
| A4 | Check for memorising | Training vs test error | First forest: 0.57 training vs 1.07 test (overfitting); limited trees (leaf 20–40, depth 3–6): 1.02 vs 1.07 | Limit tree detail with the practice test |
| A5 | Add information that explains changes from last season | 3-season average, roster change, new coach; practice test chooses | 0.985 (first below 1), 6/2/1 better/equal/worse, p = 0.08 | Promising, not proven; fragile (1.04 with the inputs fixed) |
| A6 | Try model types with different ways of learning | Tree, kNN, gradient boosting, linear with 5 inputs | Linear 1.04, kNN 1.07, boosting 1.07 (training 0.84: memorises), tree 1.14 | None beats linear; none proven |
| A7 | Understand the models | Tree drawn, permutation importance | Last season's points +0.22 positions off when scrambled, 3-season average +0.09, rest ≈ 0 | Last season says most of what is known |
| A8 | Follow the professor's clarification | Rank per conference with the NHL rules (division winners first); models predict points | Random 4.87, simple guess 3.33 | New baseline; all (a) results redone |
| A9 | Use a better sign of real strength | Linear + last season's goal difference | 3.16, 6/2/1, p = 0.27 | Best for (a); not proven |
| A10 | Model types again, per conference | Tree, kNN, boosting with practice test | kNN 3.18, boosting 3.20, tree 3.37; no memorising | No model type proven better: the limit is pre-season information |
| A11 | How much data is needed? | Learning curve: last 1–20 seasons or all | Flat (3.13–3.20) | 1979 start is more than enough for a 3-input linear model |
| A12 | Show overfitting and the effect of a setting | Tree depth 1–12 | Best depth 3; depth 12: 1.3 training vs 3.9 test | Shallow trees only |
| A14 | Learn the order directly, not points (T03) | Pairwise ranking: logistic regression on team differences, "A above B?" | 3.19 (3 or 5 inputs); weights: 3-season average 0.48, last points 0.39, goal difference 0.24 | Same as regression: kept as an alternative view, not as the final model |
| A15 | Cancel different models' mistakes (T05) | Voting: average of linear, kNN, boosting | 3.13, better than the rule in 5/9, p = 0.57 | Lowest number, not proven: the models make mostly the same mistakes |
| A16 | Use playing style, not only strength (T07) | K-means team styles (k by practice test) as input | 3.24; groups re-describe strength (`team_styles.png`) | Not kept as input; the groups are kept as a data understanding finding |
| A17 | Adapt to the changing game (data streams idea) | Recent seasons weighted, decay by practice test | 3.20; "all seasons equal" chosen in 6/9 | Not kept: old seasons do not hurt once values are vs the season average |
| A13 | Checkpoint feedback: more interesting baselines | Hockey rules with no learning: Pythagorean expectation, goal difference, 3-season average, roster strength | Pythagorean 3.16 = best model (p = 0.82); roster alone 4.06 | The model adds nothing beyond the hockey idea; Pythagorean becomes the real baseline |

| A18 | Fewer, non-overlapping inputs (P3) | Redundancy rule (Spearman ≥ 0.90, keep the input more related to points), then filter (mutual information) and wrapper (add one input at a time, scored on the 3 practice seasons), inside each training period | 3.44; better than the best model in 3/9 (p = 0.45); chosen inputs change almost every season | Not kept: 3 practice seasons are too few to choose inputs |

## Task (b): coach change

| # | Goal | What we did | Result | Decision |
|---|---|---|---|---|
| B1 | Baseline | New coach if the team missed the playoffs | Accuracy 0.57; recall 56%, precision 26%; AUC 0.56 | Use AUC for all, because only 26% are changes |
| B2 | First model | Logistic regression, 4 inputs (tenure, last coach win %, last points, coaches last season), class weights | AUC 0.62, 6/9 better, p = 0.20 | Not proven; look for better inputs |
| B3 | Use what the data understanding showed (coach plot: no changes above 70% playoff wins) | + made playoffs; + coach playoff win % | 0.61; 0.60 | No gain alone |
| B4 | Capture "worse than expected", not just "bad" | + `pts_vs_usual` (last season minus 3-season average) | 0.69, 8/9, p = 0.012 | First significant result |
| B5 | Separate playoff and regular-season success | "split win%" set | 0.67, 9/9, p = 0.004 | Kept as a candidate |
| B6 | Choose fairly between sets | Practice test chooses the set before each season | 0.68, 8/9, p = 0.012 | Final (b) model |
| B7 | Do more flexible models help? | Random forest and gradient boosting on the "split win%" set | 0.645 (8/9), 0.640 (6/9) | Logistic stays; more flexibility does not help with ~700 team-seasons. Quick test outside the notebooks: Person 2 adds these models to notebook 03 |
| B8 | Catch more real changes (missing one is worse) | Cut-off chosen by the practice test with recall counted double (F2) | Recall 90% (simple guess 56%), precision 26%, says "yes" for 75% | Matches the business goal; trade-off stated |
| B10 | Checkpoint feedback: more interesting baselines | One-line rules with no learning: never changes, random, weak last season, below usual level, coach playoff win %, changed coach mid-season | Missed playoffs 0.563 ≈ random 0.557; below usual level 0.687 = final model (p = 0.84) | The gain is the hockey idea; "below usual level" becomes the real baseline |
| B9 | Check memorising and what matters | Training vs test AUC; permutation importance | 0.69 vs 0.67; below usual level −0.12 AUC when scrambled, then coaches last season, coach playoff win % | No overfitting; interpretation fits hockey |
| B11 | Consistent data (P2) | Rebuilt `team_table_with_coaches.csv` on the final team table (new teams filled, so the "usual level" of a club's 2nd and 3rd season includes its filled first season) | Fair choice 0.684 → 0.683 (8/9, p = 0.012); "split win%" 0.668 → 0.667 (8/9, p = 0.008); "below usual" rule 0.687 → 0.692 (8/9 vs missed playoffs, p = 0.008; vs final model p = 0.56) | Conclusions unchanged |
| B12 | Do other ways of learning do better? (P2) | Decision tree, kNN, random forest, gradient boosting, naive Bayes, small neural network on the 7 inputs of the final model; settings by the practice test (AUC) | Logistic 0.682, naive Bayes 0.677, tree 0.674, forest 0.671, boosting 0.664, neural network 0.654, kNN 0.630; none better than logistic (p ≥ 0.10) or the rule; tree/forest/boosting memorise (training 0.73–0.75); practice test picked the simplest settings | Logistic stays; the limit is pre-season information |
| B13 | Readable rules (T08) (P2) | Association rules (Apriori, support ≥ 3%, 11 yes/no items) learned on 1979–1999, checked on 2000–2009 | Change: "below usual AND changed coach mid-season AND coach won < 45%" confidence 0.59, lift 2.0 (test lift 1.8); keep: "at or above usual AND coach won 50%+ of playoff games" 85% kept (test 95%); rules as a classifier AUC 0.678 | Kept as the white-box view of (b) |

| B14 | Is SMOTE better than class weights? (P3) | No correction vs class weights vs SMOTE (imblearn pipeline, training seasons only), logistic and depth-4 tree, 7 inputs | No correction: recall 14% at 0.5. Logistic: weights 0.682 / SMOTE 0.694 AUC, both recall 60%, precision 36% (SMOTE better in 3/9, p = 0.31). Tree: weights 0.634, SMOTE 0.612 | Class weights kept: correcting is needed, the method does not matter |
| B15 | Can fewer inputs do as well? (P3) | Same filter + wrapper on all 8 (b) inputs | AUC 0.687 vs 0.683 (4/9, p = 0.84); "below usual level" chosen 8/9; coach win % and last points removed as overlapping the regular-season win % | Same score with fewer inputs; final model unchanged |

## Task (c): penalty minutes

| # | Goal | What we did | Result | Decision |
|---|---|---|---|---|
| C1 | Baselines from no information to hockey knowledge | Median, position average, same as last season, Marcel | 27.3, 29.0, 18.4, 17.2 minutes off | Marcel is the baseline to beat |
| C2 | Know the ceiling | Last rate × this season's real games (not allowed) | 14.0 | Unknown games played is the main limit |
| C3 | Beat Marcel | Linear, tree, kNN, gradient boosting (absolute error), practice test for settings | Boosting 16.5 (9/9, p = 0.004); tree 17.3; linear 17.6; kNN 17.9 | Final (c) model: gradient boosting with absolute error |
| C4 | Check memorising and what matters | Training MAE on 2006–08; permutation importance | 15.4 vs 16.5 test: small gap; last season's PIM, then career rate | No overfitting |
| C5 | Deal with the skewed target in another way | Learn log(1 + PIM) with squared-error models | Boosting 17.8 → 17.1; linear 17.6 → 18.7 | Log helps flexible models, hurts linear; keep absolute error |
| C6 | How much data is needed? | Learning curve: last 1–20 seasons or all | 17.4 with 1 season, 16.6 with 10, flat after | Boosting needs about 10 seasons; 1979 start is enough |
| C8 | Split the total into parts (T02) | Rate × games: one model for PIM per game, one for games played | 17.57; games model 15.7 games off; rate × real games 12.0 | Not kept, but it located the error: games played |
| C9 | Treat the 12% zeros separately (T03 + T02) | Two-step: classifier "any PIM?", then regressor | 16.90, better than Marcel (p = 0.008), worse than boosting (p = 0.008) | Not kept: wrong "0" answers cost a whole season |
| C10 | Learn how much to trust each model (T05) | Stacking: non-negative weights learned on the practice seasons | 17.04, worse than boosting in 9/9; weights unstable (linear 0.03–0.57) | Not kept: weights learned on squared error favour the linear model |
| C11 | Adapt to the changing game | Boosting with recent seasons weighted, decay by practice test | 16.56 (p = 0.16 vs boosting); "all equal" chosen in 6/9 | Not kept: no gain |
| C7 | Show overfitting and the effect of a setting | Tree depth 1–16 | Best depth about 6; depth 16: 8.9 training vs 23.9 test | Depth must be limited |
| C12 | Better guess for first-season players (P3) | Random forest on age, height, weight, position (`Master.csv`), trained on earlier first-season players only, vs position median | First-season players: 13.08 vs 13.13 minutes off; Marcel 17.17 vs 17.18 | Kept (correct setup), but it gains almost nothing: body measures say little about penalties |
| C13 | Can fewer inputs do as well? (P3) | Filter + wrapper on all 20 inputs, boosting with absolute error | 16.72: better than Marcel 9/9 (p = 0.004), worse than all 20 inputs (1/9, p = 0.027); always keeps PIM last season, PIM 2 seasons ago, goalie | Not kept: boosting already ignores weak inputs, removing them loses information |

# Grading checklist

Every row of the course grid, the top level it asks for, where we are, and what is missing. The reason behind each decision, row by row: `docs/decisions.md`. P1/P2/P3 = Person 1/2/3. Update the "Now" column when something is done. Tasks and dates: `docs/task_board.md`.

Status: ✅ at top level · 🟡 partly · ❌ missing

## Business understanding (BU)

| Row | Top level | Now | To do | Who |
|---|---|---|---|---|
| Requirements with the end user | Many business objectives + extra relevant business info | ✅ Goals, stakeholders, constraints (day before the season; no games played for (c)), conference clarification, for all 3 tasks (`docs/project_notes.md`) | Slide: list of questions asked to the professor and the answers | P1 |
| Business goals | Clearly and quickly identified | ✅ (a), (b), (c) | — | — |
| Business → data mining goals | DM goals clearly aligned | ✅ Goals table in `docs/project_notes.md` | — | — |

## Data understanding (DU)

| Row | Top level | Now | To do | Who |
|---|---|---|---|---|
| Diversity of statistical methods | Rich and justified set | ✅ Descriptive stats, skewness, Spearman, Wilcoxon, Mann-Whitney, Kruskal-Wallis, chi-square, k-means with silhouette; one line on why each (notebook 01, "Players and penalty minutes") | — | — |
| Complexity of statistical methods | Integrated 3+D methods with clear results | ✅ k-means player types on 3 variables (PIM rate vs league, points per game, games), k by silhouette, repeated in R; team-style clusters (notebook 06); association rules on 11 items (b) | — | — |
| Interpretation of statistical results | Generally correct | 🟡 | One finding sentence under every result | All |
| Knowledge extraction (statistics) | Interesting, novel and non-trivial | ✅ (b) "below its usual level" doubles coach changes (37% vs 16%, chi-square p ≈ 4e-10, holds with or without playoffs); playoff wins protect the coach (rules: 95% kept). (c) PIM rate is as stable as scoring (Spearman 0.83) but games are not (0.57); the 2005 rules did not cut penalties (p = 0.93); enforcers stayed 10–13% of players while scorers fell from 33% to ~18% | — | — |
| Diversity of plots | Rich and justified set | 🟡 | List each plot with why it was chosen | All |
| Complexity of plots | Integrated 3+D plots with clear results | ✅ `player_types.png` (3D + colour), `player_types_R.png` (x, y, size, colour), `coach_change_usual_level.png` (x, y, colour, size), `team_styles.png`, goals scored vs conceded vs points | — | — |
| Presentation (DU) | Well structured | 🟡 Notebook 01: tables, team plots, coach plots, multivariate views of teams and coaches, players (c) | Same structure in the slides: teams → coaches → players | All |
| Interpretation of plots | Generally correct | 🟡 | One finding sentence under every plot | All |
| Visual knowledge extraction | Interesting, novel and non-trivial | ✅ Coach changes gather below the "usual level" diagonal; player types; penalties by era and position | — | — |

## Data preparation (DP)

| Row | Top level | Now | To do | Who |
|---|---|---|---|---|
| Data integration | Format conversion AND matching entities | ✅ tmID → franchID, players across teams and stints, coaches to teams; per game, vs season average | Write it down in one place | P3 |
| Data quality dimensions | 6 dimensions | ✅ Accuracy, completeness, consistency, uniqueness, timeliness, validity, one check each, for the team table (notebook 02) and the player table (notebook 04). 43 players with more games than any team played are traded players (2–3 teams), kept | — | — |
| Redundancy | Systematic removal of redundant attributes | ✅ Same rule for all three tasks (`src/feature_selection.py`): Spearman \|ρ\| ≥ 0.90 on training seasons only; of each pair, the input more related to the target is kept. Pairs found: last points / goal difference (0.96), coach win % / regular-season win % (0.95), career rate / last rate (0.92), games guess / last games (0.98) | — | — |
| Missing data                  | Complex method (regression/classification) with correct setup | ✅ First-season PIM rate regression on age, height, weight and position; training-only fit, training-only imputation and games conversion; compared with position-median baseline in notebook 04 | — | — |
| Outliers | Identify, discuss, address with complex or domain approach | ✅ T06 IQR rule; flagged team metrics and PIM totals reviewed with hockey context; valid extremes retained, Quebec 1979 ex-WHA roster noted as a comparability limit | — | — |
| Transformation for algorithms | Adequate complex discretization or rescaling | ✅ Values vs season average and vs league rate; StandardScaler inside pipelines; log(1 + PIM) tested with reasons (notebook 04, section 8) | — | — |
| Feature engineering | Complex methods AND business knowledge | ✅ Roster aggregation, 3-season averages, "below usual level", coach playoff win%, goal difference, Marcel, career rate, team style | — | — |
| Sampling, domain-specific | Adequate subset of the population | ✅ NHL 1979–2009, justified; learning curves confirm 1979 is enough | (c): goalies kept, with position as input (they get almost 0) | — |
| Sampling for development | Start very small, grow to significant | ✅ Learning curves 1 → 20 → all seasons for (a) and (c) (notebook 05) | — | — |
| Imbalanced data | SMOTE used correctly | ✅ SMOTE in an `imblearn` pipeline (only when fitting, training seasons only), compared with class weights and no correction, for logistic regression and a tree. No correction catches 14% of changes; SMOTE = class weights (recall 60% both, AUC 0.694 vs 0.682, p = 0.31) → class weights kept (notebook 03, end) | — | — |
| Feature selection | Filter AND wrapper, used correctly | ✅ Filter (redundancy + mutual information) then wrapper (adds one input at a time, scored on the 3 practice seasons), inside the training seasons of every test season, all three tasks; compared with the final models: (a) 3.44 vs 3.16, (b) AUC 0.687 vs 0.683, (c) 16.72 vs 16.54 (p = 0.027) → tested, not kept | — | — |

## Predictive modeling

| Row | Top level | Now | To do | Who |
|---|---|---|---|---|
| Diversity of tasks | Classification AND regression | ✅ (b) classification; (a), (c) regression | — | — |
| Diversity of algorithms | 4+ with very different biases | ✅ (a) linear, tree, kNN, boosting, forest, pairwise logistic, voting; (b) logistic, tree, kNN, random forest, gradient boosting, naive Bayes, neural network, association rules; (c) linear, tree, kNN, boosting, two-step, stacking | — | — |
| Parameter tuning | Systematic | ✅ Practice test over a grid for (a), (b) input sets and cut-off, (c) | List the grids on a slide | — |
| Understanding algorithm behaviour | Majority of algorithms, including the effect of parameters | ✅ Tree-depth curves (notebook 05); explanations of why boosting with absolute error wins (c), why trees fail with ~30 teams (a), why log helps boosting but hurts linear | One line per algorithm on a slide | P1 |
| Training vs test | Correct split, multiple splits | ✅ 9 test seasons, train only on earlier ones | — | — |
| Other factors (time) | Correctly taken into account | ✅ Only data known before the season; 2005 follows 2003 | Checked: all inputs of (b) and (c) come from earlier seasons or the starting roster | — |
| Performance measure | Aligned with DM goals AND data characteristics | ✅ Reasons in the goals table (`docs/project_notes.md`) | — | — |
| Interpretation of measures | Advanced (e.g. AUC) | ✅ AUC in (b) | — | — |
| Baseline | Suitable | ✅ Several levels per task, including hockey rules with no learning: (a) random, last season, 3 seasons, goal difference, Pythagorean, roster; (b) never changes, random, missed playoffs, below usual level, coach playoff win %, mid-season change; (c) median, position, last season, Marcel, ceiling | — | — |
| Analysis of results | Tests for statistical significance | ✅ Wilcoxon for (a), (b), (c) | — | — |
| Overfitting | Correctly estimated and analysed | ✅ (a), (b), (c), plus depth curves; (b) new models: tree 0.73 / forest 0.74 / boosting 0.75 training AUC vs 0.66–0.67 test, logistic and naive Bayes do not memorise | — | — |
| Model improvement | Guided by performance goals | ✅ `docs/experiment_log.md`: goal, attempt, result, decision | Keep adding new attempts | All |
| Feature importance | Correct, related to hockey | ✅ (a), (b), (c) (`figures/feature_importance_*.png`) | — | — |
| White-box models | Correct, related to hockey | ✅ (a) tree, (b) logistic weights, tree drawn (`decision_tree_b.png`) and association rules (AUC 0.678 as a classifier) | — | — |

## Project management and tools

| Row | Top level | Now | To do | Who |
|---|---|---|---|---|
| Methodology | Followed carefully, reflecting on the documentation | ✅ CRISP-DM phases with status and where we went back (`docs/project_notes.md`) | — | — |
| Plan | Detailed plan that guided the work | 🟡 | Dated plan in `docs/task_board.md` (done below), kept up to date | All |
| PM tools | Detailed task sharing with an appropriate tool | 🟡 Markdown board | Move the board to GitHub Projects (issues with owner and date) | P1 |
| Collaboration tools | Easy communication, data, workflows, documentation | 🟡 GitHub + WhatsApp | Keep data, notebooks and docs in GitHub; everyone pulls before working | All |
| Analytics tools | Multiple tools from the course | ✅ Python + R (`R/player_types.R`: Kruskal-Wallis, k-means, plot) + SQL (SQLite) | — | — |
| Database | Extensive use for exploration and preparation | ✅ Preparation: player-season and coach-change tables as SQL queries (`sql/`, window functions), 100% equal to pandas (notebook 02); exploration: penalties per game by season in SQL (notebook 01) | — | — |
| Other tools | Extensive and correct | ✅ pandas, numpy, scikit-learn, scipy (tests), imbalanced-learn (SMOTE), matplotlib/seaborn, SQLite, R, Git/GitHub | List them on one slide with their use | All |

## Presentation (last week)

| Row | Top level | To do |
|---|---|---|
| Layout | Simple AND clear | One message per slide, one plot or table |
| Content | To the point | Per task: goal → data → baseline → best model → is it significant → what we learned |
| Delivery | Clear AND confident | Each person presents their part; one run-through before |
| Time | To the point | Time the run-through |

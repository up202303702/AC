# Data Understanding - Custom Tables (Tasks a)

### 1. Luck in close games: points vs goals

**Why this plot:** the Pythagorean expectation (GF² / (GF² + GA²)) says how many points a team "deserved" from its goals. A team with more points than its goals deserved was **lucky** (close games, overtime). If luck does not last, lucky teams should drop the next season. That would explain why goal difference predicts better than points (task a). x = luck this season, y = change in points the next season, colour = goals scored minus conceded.

![1796056944030](image/DU_multivariate/1796056944030.png)

Spearman luck vs next-season change: -0.21 | p = 1.5e-08 | trend slope: -1.26

**Finding:** teams with more points than their goals deserved (right side) tend to **lose points the next season**, and unlucky teams gain (Spearman −0.21, p = 1.5·10⁻⁸; slope −1.26). Luck in close games does not last. So goals scored and conceded describe a team's real strength better than its points, which is why goal difference and the Pythagorean expectation predict the ranking better than last season's points (task a, notebook 03).

### 2. PCA of team statistics

**Why this method:** we have many team statistics (goals for and against, penalties, power play, penalty kill, points). Principal component analysis (PCA) finds the few directions along which teams differ the most, and shows which statistics move together. Each dot is a team-season, placed by its first two components and coloured by where it finished in its conference (0 = first, 1 = last). The arrows show how each statistic points in that space.

![1796057015058](image/DU_multivariate/1796057015058.png)

**Finding:** component 1 (45% of the differences) is **overall strength**: points, goals scored and penalty kill on one side, goals conceded on the other; the colour changes smoothly along it, from bottom teams (left, purple) to top teams (right, yellow). Component 2 (25%) is a **style** difference: teams strong on the power play vs teams strong on the penalty kill. The colour hardly changes along it, so that style says little about where a team finishes. Strength is one dimension; style is a separate one that does not decide the ranking (also seen in the team-style clusters, notebook 06).

### 3. Scatter matrix of the (a) inputs, coloured by finishing position

**Why this plot:** before choosing inputs for (a) we need to see which ones carry the same information (redundant) and which add something new. A scatter matrix shows every pair of inputs at once; colour = the team's position in its conference this season (yellow = top, purple = bottom). Two inputs that form a thin diagonal line say almost the same thing.

![1796057042627](image/DU_multivariate/1796057042627.png)

**Finding:** several inputs say almost the same thing: last season's points and the 3-season average (ρ = 0.83), last season's goals conceded and the goalies' record (0.84), last season's points and goals conceded (−0.80), goals scored and the players' points (0.74). Yellow (top) teams sit where last season's points are high and goals conceded are low. Overlapping inputs add little new information and can make a model unstable, which is why the 3-input linear models did as well as the larger ones, and the reason for the systematic redundancy removal (data preparation).

### 4. How much do the division rules change the conference order?

**Why this plot:** the professor's clarification says division winners can move ahead of teams with more points. Before modelling with these rules we check how often that happens: for each season, the share of teams whose conference position differs from a pure points order.

![1796057081460](image/DU_multivariate/1796057081460.png)

**Finding:** before 1993 the rule changes nothing (points only). From 1993 to 1997 it moves 10% of teams on average, and from 1998, with three divisions per conference, 16% (up to 27% in 2006). So for our test seasons (2000–2009) the division rule really changes the conference order, and ranking by points alone would be wrong for about 1 team in 6.

# Data Understanding - Custom Tables (Tasks b)

### 1. Last season vs the team's usual level, coloured by coach change

**Why this plot:** our strongest result for (b) is that a coach is replaced when the team does **worse than it usually does**, not simply when it is bad. This plot shows three things at once: last season's points (x), the 3-season average (y) and whether the coach changed (colour). Teams **above the diagonal** did worse than their usual level (their usual level, y, is higher than last season, x).

![1796056282527](image/DU_multivariate/1796056282527.png)

Coach-change rate, below usual level: 37 % | at or above: 16 %
Chi-square test (is the rate independent of being below usual?): p = 4.3e-10

**Finding:** the red dots (new coach) sit mostly **above** the diagonal, where last season was worse than usual. Teams below their usual level changed coach **37%** of the time, teams at or above it **16%** (chi-square test p = 4·10⁻¹⁰: not chance). Being bad is not what matters most: a strong team that dropped is at risk, a weak team that stayed weak is not. This is the idea behind our best input for (b), `pts_vs_usual`.

### 2. Coach-change rate by playoffs and by how far below usual

**Why this plot:** the old simple guess for (b) was "missed the playoffs". This heatmap crosses that with how far the team fell below its usual level (in 4 bands), and the colour is the % of teams that changed coach. It shows whether the two ideas add up, or one explains the other. The number in each cell is the rate, with the number of teams in brackets.

![1796056905582](image/DU_multivariate/1796056905582.png)

**Finding:** reading **across** (from "far below" to "above"), the rate falls from 41–47% to 13–15%. Reading **down** (made vs missed playoffs), it changes much less (e.g. 41% vs 47%, 28% vs 26%). So how far the team fell below its usual level explains most of the coach changes, and missing the playoffs adds little once that is known. That is why the "missed playoffs" guess is weak (AUC 0.56) and the "below usual" rule is strong (0.69).

# Data Understanding - Custom Tables (Tasks c)

### First-season players: estimating penalty minutes without player history

**Why this method:** 16% of player-seasons have no earlier NHL record. For a first-season player, we fit a regression on earlier first-season players only, using age, height, weight and position from `Master.csv`. It predicts PIM per game relative to the season league rate; because games played in the new season are unknown, we convert the rate to total PIM using the last known league rate and training-only median rookie games by position. Missing measurements are imputed within the training pipeline.

**Finding:** across the 2000–2009 test seasons (no 2004), the demographic regression has a weighted MAE of **13.08 minutes** on rookies, compared with **13.13** for the position-median fill. The improvement is small, so demographics add only a little beyond position and the main uncertainty remains how many games a rookie will play. No test-season values are used to fit the regression or imputation.


### 1. How penalty minutes are distributed

![1796057245165](image/DU_multivariate/1796057245165.png)

skewness 2.09 | mean 43.9 | median 28 | share with 0: 12.2% | top 1% above 237 minutes

**Finding:** PIM is strongly **right-skewed** (skewness 2.1): the median player gets 28 minutes, the mean is 44, 12% get none, and the top 1% get more than 230. So we use the **median and MAE** rather than the mean and squared error, **Spearman** rather than Pearson, and rank tests rather than t-tests. On the log scale the shape is much less skewed, which is why notebook 04 tests a log transform.

### 2. Penalties by era, and the 2005 rule change

League penalty minutes per game, per season, computed with an **SQL query** on the SQLite copy of the data (`con`, built above in "Database"). Then a **Mann-Whitney test** compares players' PIM per game just before (2000–03) and just after (2005–09) the 2005 rule changes (stricter calls on obstruction, after the lockout).

![1796057305255](image/DU_multivariate/1796057305255.png)

median PIM per game 2000-03: 0.59 | 2005-09: 0.60 | Mann-Whitney p = 0.93
2005 alone: 0.83 | 2003: 0.77 | 2007: 0.72

**Finding:** penalties per game **peaked in the late 1980s** and fell by about a third by the 2000s (median player 0.93 → 0.60 per game). The 2005 rule change did **not** cut penalties: 2005 itself had *more* (referees called the new rules strictly), and 2005–09 is the same as 2000–03 (Mann-Whitney p = 0.93). So a player's PIM must be compared with **his season's league rate**, which is what the models do (`league_rate`, Marcel vs league).

### 3. Penalties by position

![1796057402518](image/DU_multivariate/1796057402518.png)

Kruskal-Wallis, all 5 positions: p = 0.0e+00
Kruskal-Wallis, skaters only (no goalies): p = 7.6e-201
Mann-Whitney, left vs right wing: p = 0.63
Mann-Whitney, centres vs wings: p = 3.1e-65

**Finding:** position matters a lot (Kruskal-Wallis p ≈ 0, also without goalies): **defencemen** get the most (median 0.91 per game), then **wings** (0.73; left and right wings are the same, Mann-Whitney p = 0.63), then **centres** (0.57), and **goalies** almost none (0.11). So position is an input in task (c), and a first-season player's PIM can be guessed from his position.

### 4. How stable is a player from one season to the next?

Spearman correlation between last season and this season, for players with 20+ games in both: penalty rate, scoring rate, and games played.

Spearman between PIM per game and points per game (same season): 0.0

|                                               | Spearman, last season vs this season |
| --------------------------------------------- | ------------------------------------ |
| PIM per game                                  | 0.83                                 |
| points per game                               | 0.86                                 |
| games played (all players with a last season) | 0.57                                 |

**Finding:** a player's **penalty rate is very stable** (Spearman 0.83, as stable as his scoring rate, 0.86), but his **games played are not** (0.57): injuries, trades and demotions happen during the season. So the hard part of task (c) is not "how rough is this player" but "how many games will he play", which is exactly what notebooks 04 and 06 found (the ceiling with real games is 14.0 minutes off vs 16.5 without). Penalties and points are unrelated (Spearman 0.00): being a scorer says nothing about being rough, so they are two separate dimensions of a player, which the clustering below uses.

### 5. Player types (k-means clustering, 3+D plot)

Skaters with 20+ games, described by **three variables at once**: PIM per game compared with the league rate of that season (1 = league average), points per game, and games played. The variables are scaled (`StandardScaler`) so none dominates the distances. The number of groups *k* is chosen with the **silhouette score** (how much closer each player is to his own group than to the next one; higher = clearer groups).

silhouette by k: {2: 0.325, 3: 0.349, 4: 0.349, 5: 0.323, 6: 0.291}

| player_type | player_seasons | PIM_vs_league | points_per_game | games | PIM   | defencemen |
| ----------- | -------------- | ------------- | --------------- | ----- | ----- | ---------- |
|             |                |               |                 |       |       |            |
| enforcer    | 1946           | 2.68          | 0.17            | 59.0  | 141.0 | 141.0      |
| part-timer  | 4105           | 0.67          | 0.27            | 39.0  | 22.0  | 22.0       |
| regular     | 6846           | 0.79          | 0.36            | 73.0  | 50.0  | 50.0       |
| scorer      | 3883           | 0.71          | 0.84            | 77.0  | 49.0  | 49.0       |

![1796057865566](image/DU_multivariate/1796057865566.png)


Share who are the same type the next season (if they play 20+ games): {'enforcer': 0.69, 'part-timer': 0.38, 'regular': 0.64, 'scorer': 0.7}

| player_type | enforcer | part-timer | regular | scorer |
| ----------- | -------- | ---------- | ------- | ------ |
| year        |          |            |         |        |
| 1979-85     | 0.11     | 0.23       | 0.33    | 0.33   |
| 1986-92     | 0.12     | 0.24       | 0.35    | 0.29   |
| 1993-99     | 0.13     | 0.29       | 0.40    | 0.18   |
| 2000-03     | 0.12     | 0.23       | 0.49    | 0.16   |
| 2005-09     | 0.10     | 0.22       | 0.49    | 0.20   |

**Finding:** four clear player types (silhouette 0.35 for k = 3 and 4; k = 4 keeps part-time players apart):

- **Enforcers** (about 12%): 2.7× the league's penalty rate, but only 0.17 points per game; a median of 141 penalty minutes. Mostly wings and defencemen.
- **Scorers** (about 23%): 0.84 points per game and an average penalty rate; mostly centres and wings.
- **Regulars** (about 41%): full seasons (73 games), average penalties, few points; many defencemen.
- **Part-timers** (about 25%): about 39 games, so low totals whatever their rate.

The three variables are needed together: an enforcer and a part-timer can have the same total PIM, but not the same rate or games. The **share of enforcers stayed about the same** in every era (10–13%, see the table): teams kept one or two "tough guys" while penalties per game fell. What changed is scoring: **scorers** went from 33% of players in 1979–85 to 16–20% after 1993, as goals per game dropped. Types are fairly stable: 69% of enforcers are enforcers again the next season, which is why last season's rate is the strongest input of task (c); part-timers change most (38% stay), because games played is the unstable part. The same clustering is repeated in R (next section).


### 6. The same analysis in R

`R/player_types.R` repeats the player-type analysis in **R** (base R only, no packages to install): it reads `data/player_table.csv`, runs the Kruskal-Wallis test by position, k-means with k = 4 on the same three scaled variables, and draws a **4-variable plot** (points per game × PIM per game vs league, point size = games played, colour = group) in `figures/player_types_R.png`. Run it from the project folder with `Rscript R/player_types.R`; the cell below runs it if R is installed.

![1796058103901](image/DU_multivariate/1796058103901.png)

**Finding (R):** R finds the **same four groups** with almost the same sizes (e.g. 1,945 enforcers in R vs 1,946 in Python: k-means starts from random centres, so one or two borderline players can switch group) and the same medians, and the same Kruskal-Wallis result by position. Two tools, same conclusion.

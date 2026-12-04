# Business Understanding

### Analysis of Requirements with the End User

* Every prediction is made **the day before the season**, with only data known up to that point, later prediction result on **leaking**.
* **The final regular season ranking of teams (a)**, ranked **per conference**, with the NHL rules (division winners first), also how the NHL really seeds teams.
* **The set of teams that will change coaches (b)**, missing a real coach change is worse than a false alarm.
* **How many penalty minutes (PIM) each player will accumulate during the regular season (c),** the player's team is known, his games played this season are not.
* The roster is published before the season.
* Injuries and demotions happen during the season.
* Points and minutes are numbers with an order.
* Coach change is yes/no.
* Clubs are followed by **franchise ID**, because teams move cities and change code.

### Definition of Business Goals

* **Betting, Fantasy & Prediction Markets:**
  * Model game outcomes;
  * Live odds to price markets;
  * Power fantasy games.
* **Tactics & Scouting:**
  * Evaluate opponents by table trajectory;
  * Factor discipline/penalty-kill scenarios into matchups.
* **Commercial & Contract Strategy:**
  * Sponsorship pricing;
  * Manager and player contract decisions.
* **Media & Fan Engagement:**
  * Broadcasters and apps prioritize coverage and storylines;
  * Match-interest forecasts around title/relegation races and high-profile managerial changes.

### Translation of Business Goals into Data Mining Goals

* Predict where each team finishes in its conference.
* Predict whether each team starts the season with a new coach.
* Predict how many penalty minutes (PIM) each player gets per regular season.

Every prediction is made **the day before the season.**

# Football Match Outcome Prediction

This project implements a **machine learning pipeline** to predict football match outcomes ('1': home win, 'X': draw, '2': away win) using historical La Liga data.

Internally, the target variable is encoded as:

- **1** → home win  
- **0** → draw  
- **-1** → away win  

The work focuses on **feature engineering and temporal consistency**, ensuring that all predictions are made using only information available prior to each match.

---

## Project Overview

The goal is to simulate a realistic prediction scenario based on *La Quiniela*, in which match outcomes must be predicted before they are played.

The project covers the full end-to-end workflow:

- Exploratory data analysis
- Feature engineering
- Model training and evaluation through systematic experimentation across feature engineering strategies, training data ranges, model selection, and hyperparameters

---

## Feature Engineering

A central component of the project is the design of features that capture **team performance over time in a realistic prediction setting**.

The main challenge is ensuring that all features are **temporally consistent**, meaning they only use information available before each match.

### Design Principles

- **No data leakage**  
  All features are computed using only past matches. No future information is used.

- **Temporal consistency**  
  Features are designed to remain meaningful from the first matchday to the last.

- **Comparability between teams**  
  Features are constructed so that home and away teams can be directly compared.

---

### Feature Categories

#### 1. Team strength indicators

- League position (ranking)
- Points accumulated
- Goals scored and conceded
- Goal difference

---

#### 2. Recent form and momentum

- Rolling features based on points obtained in the last 5 matches

These features capture short-term dynamics that are not reflected in cumulative statistics.

---

#### 3. Historical and contextual features

- Previous season ranking
- Division changes (promotion/relegation)

---

#### 4. Role-specific performance

- Home performance when playing at home
- Away performance when playing away

---

#### 5. Relative features

- Differences between home and away teams (e.g. rank difference, goal difference)

---

### Key Observations

- A strong home advantage is present in the data, with home teams winning significantly more often than away teams.
- Features related to **team strength and goal difference** were among the most informative.
- **Recent form features** provided additional predictive signal beyond cumulative season statistics.
- Goals scored and match outcomes are strongly correlated, suggesting limited additional information from goal-based features.
- Not all domain-inspired features improved performance, highlighting the importance of **feature selection and validation**.
- Designing features under temporal constraints is essential to simulate a **real prediction scenario**.
- Role-specific cumulative features provided a small additional signal, supporting the distinction between home and away contexts.

---

## Models

Two machine learning models are implemented and compared:

- **Random Forest**
- **XGBoost**

---

## Key Takeaways

- A strong home advantage creates a powerful baseline: a naïve strategy that always predicts a home win already achieves ~46% accuracy, making further improvements challenging.
- Feature engineering has a greater impact on performance than model choice or hyperparameter tuning.
- Including structurally different data (e.g. COVID-affected seasons) negatively impacts model performance.
- Older seasons show structural differences (e.g. league format changes), limiting their usefulness and supporting careful dataset selection.
- Normalizing cumulative features by matchday did not significantly improve results.
- Predicting draws is significantly more difficult than predicting wins, and in some Random Forest configurations the model effectively collapses toward a simpler win/loss decision.

---

## Repository Structure

```
├── notebooks/
│   ├── 1-Analysis.ipynb
│   ├── 2-Training-rf.ipynb
│   └── 3-Training-xgbc.ipynb
│
├── src/
│   └── utils.py
│
├── models/
│   ├── rf_model.pkl
│   └── xgbc_model.pkl
```

---

## Technologies

- Python
- Pandas
- Scikit-learn
- XGBoost

---


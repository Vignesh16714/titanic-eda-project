# 🚢 Titanic EDA Project

## 📌 Overview
This project performs **Exploratory Data Analysis (EDA)** on the Titanic dataset using Python libraries:
- NumPy
- Pandas
- Matplotlib
- Seaborn

The goal is to uncover survival patterns based on passenger demographics and ticket class.

---

## 📊 Dataset
Source: [Kaggle Titanic Dataset](https://www.kaggle.com/datasets/yasserh/titanic-dataset)

- Rows: 891
- Columns: 12
- Key features: `Survived`, `Pclass`, `Sex`, `Age`, `Fare`, `Embarked`

---

## 🔍 Steps
1. Load dataset (`data/titanic.csv`)
2. Handle missing values (`Age`, `Embarked`, `Cabin`)
3. Group and analyze survival rates
4. Visualize insights with plots

---

## 📈 Visualizations

### Survival Count
![Survival Count](plots/survival_count.png)

### Survival by Sex
![Survival by Sex](plots/survival_by_sex.png)

### Survival by Class
![Survival by Class](plots/survival_by_class.png)

### Age Distribution
![Age Distribution](plots/age_distribution.png)

### Correlation Heatmap
![Correlation Heatmap](plots/correlation_heatmap.png)

---

## 📝 Key Insights
- Women had a **74% survival rate**, compared to **19% for men**.
- First‑class passengers had the highest survival rate (**63%**).
- Third‑class passengers had the lowest survival rate (**24%**).
- Younger passengers had slightly better chances of survival.
- Fare and class strongly correlated with survival.

---

## ⚙️ How to Run
```bash
pip install -r requirements.txt
python titanic_eda.py

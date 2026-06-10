# Titanic EDA Project
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("titanic.csv")

# Explore data
print(df.shape)
print(df.info())
print(df.describe())
print(df.head())

# Cleaning
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Grouping
print(df.groupby('Sex')['Survived'].mean())
print(df.groupby('Pclass')['Survived'].mean())

# Visualizations
sns.countplot(x='Survived', data=df)
plt.title("Survival Count")
plt.savefig("plots/survival_count.png")
plt.show()

sns.countplot(x='Sex', hue='Survived', data=df)
plt.title("Survival by Sex")
plt.savefig("plots/survival_by_sex.png")
plt.show()

plt.hist(df['Age'], bins=20, color='skyblue', edgecolor='black')
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig("plots/age_distribution.png")
plt.show()

sns.barplot(x='Pclass', y='Survived', data=df)
plt.title("Survival Rate by Class")
plt.savefig("plots/survival_by_class.png")
plt.show()

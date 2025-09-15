# 📊 Data Analysis with Pandas & Visualization with Matplotlib
# --- Task 1: Load and Explore the Dataset ---

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Step 1: Load dataset
try:
    iris_data = load_iris()
    df = pd.DataFrame(data=iris_data.data, columns=iris_data.feature_names)
    df['species'] = pd.Categorical.from_codes(iris_data.target, iris_data.target_names)
    print("✅ Dataset loaded successfully!")
except FileNotFoundError:
    print("❌ Error: Dataset file not found.")
except Exception as e:
    print(f"❌ Unexpected error: {e}")

# Step 2: Display first few rows
print("\n🔎 First 5 rows of dataset:")
print(df.head())

# Step 3: Explore structure of dataset
print("\n📋 Dataset Info:")
print(df.info())

print("\n Checking for missing values:")
print(df.isnull().sum())



# --- Task 2: Basic Data Analysis ---

# Step 1: Basic statistics
print("\n📈 Descriptive Statistics:")
print(df.describe())

# Step 2: Grouping by species and computing mean
grouped = df.groupby('species').mean()
print("\n📊 Mean measurements per species:")
print(grouped)

# Observations
print("\n🔎 Observations:")
print("- Iris-virginica generally has the largest petal and sepal measurements.")
print("- Iris-setosa has the smallest petal lengths, which is a key distinguishing feature.")
print("- Sepal length and petal length show a positive relationship overall.")

# --- Task 3: Data Visualization ---

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (8, 5)

# 1️ Line Chart: Sepal length trend (sorted by sepal length)
df_sorted = df.sort_values(by='sepal length (cm)')
plt.figure()
plt.plot(df_sorted['sepal length (cm)'].values, label='Sepal Length')
plt.title("Line Chart: Sepal Length Trend (Sorted)")
plt.xlabel("Sample Index (sorted)")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2️ Bar Chart: Average petal length per species
plt.figure()
grouped['petal length (cm)'].plot(kind='bar', color='skyblue')
plt.title("Bar Chart: Average Petal Length by Species")
plt.ylabel("Average Petal Length (cm)")
plt.xticks(rotation=0)
plt.show()

# 3️ Histogram: Distribution of sepal length
plt.figure()
plt.hist(df['sepal length (cm)'], bins=15, edgecolor='black')
plt.title("Histogram: Sepal Length Distribution")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Frequency")
plt.show()

# 4️ Scatter Plot: Sepal length vs Petal length
plt.figure()
sns.scatterplot(x='sepal length (cm)', y='petal length (cm)', hue='species', data=df, palette='deep')
plt.title("Scatter Plot: Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.legend(title='Species')
plt.show()

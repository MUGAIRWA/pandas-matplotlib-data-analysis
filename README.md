
# 📊 Pandas & Matplotlib Data Analysis

This project demonstrates **data loading, cleaning, analysis, and visualization** using the **Iris dataset**.  
It fulfills the assignment objective of working with `pandas` for data analysis and `matplotlib`/`seaborn` for visualization.

---

## 📌 Project Overview

**Objectives:**
- Load and explore a dataset using **pandas**.
- Perform **basic data analysis** (mean, median, grouping, statistics).
- Create **visualizations** to interpret trends and relationships.
- Present **observations and findings**.

---

## 📂 Repository Structure

```plaintext
pandas-matplotlib-data-analysis/
│
├── iris_data_analysis.py   # Main Python script
├── README.md               # Project documentation
````

---

## 🛠️ Installation & Setup

1. **Clone the repository:**

```bash
git clone https://github.com/<your-username>/pandas-matplotlib-data-analysis.git
cd pandas-matplotlib-data-analysis
```

2. **Create a virtual environment (optional but recommended):**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**

```bash
pip install pandas matplotlib seaborn scikit-learn
```

---

## 🚀 Usage

Run the analysis script:

```bash
python iris_data_analysis.py
```

The script will:

* Load the **Iris dataset**.
* Show the first few rows, data info, and summary statistics.
* Perform group-by analysis.
* Display **four types of plots**:

  1. Line chart (sepal length trend)
  2. Bar chart (average petal length by species)
  3. Histogram (sepal length distribution)
  4. Scatter plot (sepal length vs. petal length)

---

## 📸 Example Outputs

| Plot Type        | Preview                                            |
| ---------------- | -------------------------------------------------- |
| **Bar Chart**    | 📊 Average petal length by species                 |
| **Scatter Plot** | 🌸 Sepal vs. petal length (color-coded by species) |

---

## 📌 Observations

* **Iris-virginica** generally has the largest petal and sepal measurements.
* **Iris-setosa** has the smallest petal lengths, which is a key distinguishing feature.
* **Sepal length and petal length** show a positive correlation across all species.

---

## 🧰 Tools & Libraries

* **Python 3.x**
* [pandas](https://pandas.pydata.org/)
* [matplotlib](https://matplotlib.org/)
* [seaborn](https://seaborn.pydata.org/)
* [scikit-learn](https://scikit-learn.org/)

---

## 📄 License

This project is for **educational purposes** as part of a data analysis assignment.


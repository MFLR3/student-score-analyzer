# NumPy Student Score Analyzer

## Overview

This project is a small Python program designed to explore the fundamentals of **NumPy** and **Matplotlib**.

The program simulates student exam scores, performs statistical analysis, and visualizes score distributions. It serves as a beginner-friendly introduction to common workflows used in data analysis.

The project demonstrates:

- Working with **NumPy arrays**
- Performing **statistical calculations**
- Using **boolean filtering**
- Applying **vectorized operations**
- Performing **matrix calculations**
- Visualizing data using **Matplotlib**

Although the dataset is randomly generated, the techniques used are similar to those applied in real-world data analysis.

---

# Features

## Random Score Generation

The program generates a dataset of student exam scores using NumPy’s random number functions.

Example:

- 100 student scores between 50 and 100
- Randomly simulated exam results

This allows the program to work with larger datasets without manually entering values.

---

## Statistical Analysis

The script calculates basic statistics from the dataset, including:

- Average score
- Highest score
- Lowest score

Example output:

```
Average: 74.5
Highest: 98
Lowest: 51
```

These functions are provided by NumPy:

```
np.mean()
np.max()
np.min()
```

---

## Filtering Data

NumPy allows filtering arrays using **boolean conditions**.

Examples used in this project include:

- Finding scores above the average
- Identifying top-performing students
- Identifying students who passed

Example logic:

```
scores[scores > average]
```

This creates a filtered array containing only the values that match the condition.

---

## Score Curving

The project demonstrates **vectorized operations**, which allow mathematical operations to be applied to an entire dataset at once.

Example:

```
curved_scores = scores + 5
```

This adds five points to every student's score without using loops.

Vectorized operations are one of the main reasons NumPy is widely used in data science and scientific computing.

---

# Matrix-Based Grade Calculation

The project also demonstrates a simple **matrix multiplication example**.

Each student has three exam components:

- Homework
- Midterm
- Final exam

Each component has a weight:

```
Homework = 30%
Midterm = 30%
Final = 40%
```

The final grades are calculated using matrix multiplication:

```
final_grades = scores_matrix @ weights_vector
```

This technique is widely used in:

- machine learning
- neural networks
- linear algebra applications
- scientific computing

---

# Data Visualization

The project uses **Matplotlib** to visualize exam score distributions.

A histogram is generated showing how student scores are distributed across score ranges.

Example:

```
plt.hist(matplotlib_scores, bins=20)
```

The histogram helps illustrate patterns such as:

- average performance
- score distribution
- clusters of results
- outliers

---

# Project Structure

```
numpy-score-analyzer
│
├── score_analyzer.py
└── README.md
```

---

# Installation

## 1. Install Python

Ensure Python is installed:

```
python --version
```

## 2. Install Required Libraries

Install NumPy and Matplotlib:

```
pip install numpy matplotlib
```

---

# Running the Program

Run the script with:

```
python score_analyzer.py
```

The program will:

1. Generate simulated student scores
2. Perform statistical analysis
3. Calculate weighted final grades
4. Display a histogram of score distribution

---

# Concepts Demonstrated

This project demonstrates several important concepts used in the Python data ecosystem.

## NumPy Concepts

- arrays
- statistical functions
- vectorized operations
- boolean indexing
- matrix multiplication

## Data Simulation

- random datasets
- normal distributions

## Data Visualization

- histograms
- labeled axes
- basic plotting

---

# Possible Improvements

Potential future improvements include:

- loading real datasets from CSV files
- performing deeper statistical analysis
- adding additional visualizations
- creating multiple plots
- extending the project using **Pandas**

---

# Technologies Used

- Python
- NumPy
- Matplotlib

---

# Summary

This project is a simple introduction to Python’s **data analysis stack**. It demonstrates how numerical data can be generated, analyzed, and visualized using widely used scientific computing libraries.

The techniques used here form the foundation for many areas of modern computing, including:

- data science
- machine learning
- financial analysis
- scientific research
# Student Time-Use & Productivity Analysis

## Overview
This project analyzes how students allocate their time across activities such as studying, sleeping, exercising, and using social media, and examines how these behaviors correlate with academic performance and stress levels.

Time-use analysis is widely used in **labour economics and productivity research** to understand how individuals allocate time and how it impacts outcomes such as productivity, health, and performance.

The goal of this project is to explore the relationship between **time allocation and student outcomes using statistical analysis and regression modeling.**

---

## Research Questions

This analysis explores the following questions:

- How do **study hours affect academic performance (GPA)?**
- Does **sleep influence stress levels?**
- Does **social media usage negatively impact academic performance?**
- Is there a relationship between **exercise and academic outcomes?**

---

## Dataset

The dataset contains student-level observations of daily time allocation.

Variables included:

| Variable | Description |
|--------|-------------|
| study_hours | Number of hours spent studying per day |
| sleep_hours | Number of hours spent sleeping |
| social_media_hours | Time spent on social media |
| exercise_hours | Time spent exercising |
| gpa | Student academic performance |
| stress_level | Self-reported stress level |

---

## Project Structure

```
student-time-use-analysis
│
├── data
│   └── student_time_use.csv
│
├── notebooks
│   └── analysis.ipynb
│
├── src
│   └── analysis.py
│
├── requirements.txt
└── README.md
```

---

## Methods Used

The project includes several steps commonly used in **data science and empirical economic research**.

### Data Analysis
- Data loading and preprocessing using **pandas**
- Summary statistics and descriptive analysis

### Data Visualization
- Scatter plots to explore relationships between variables
- Correlation heatmap to identify statistical relationships

### Statistical Modeling

A **multiple linear regression model** was used to estimate how different time-use activities affect GPA.

Regression Model:

GPA = β₀ + β₁ StudyHours + β₂ SleepHours + β₃ SocialMedia + β₄ Exercise + ε

This allows us to estimate the effect of different time-use activities on academic performance.

---

## Key Insights

The analysis reveals several interesting patterns:

- Increased **study hours** are positively correlated with GPA.
- Higher **social media usage** tends to correlate with lower GPA.
- **Sleep hours** show a relationship with stress levels.
- **Exercise** shows a modest positive relationship with academic performance.

These findings align with broader research in **productivity and human capital development**.

---

## Technologies Used

- Python
- pandas
- NumPy
- matplotlib
- seaborn
- scikit-learn

---

## How to Run the Project

Clone the repository:

```
git clone https://github.com/YOUR_USERNAME/student-time-use-analysis.git
```

Install dependencies:

```
pip install -r requirements.txt
```

Run the analysis:

```
python src/analysis.py
```

---

## Future Improvements

Possible extensions of this project include:

- Using **larger real-world time-use survey datasets**
- Applying **advanced econometric models**
- Performing **causal analysis**
- Building **predictive models for student outcomes**

---

## Author

Ali Usman  
Plaksha University  

Interested in **AI, Data Science, and Computational Economics**

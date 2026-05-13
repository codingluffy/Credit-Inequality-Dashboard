# Credit Inequality & Lending Risk Analysis Dashboard

## Overview

This project is a financial analytics dashboard built using **Python**, **Streamlit**, and the **LendingClub Loan Dataset** to study:

- Lending inequality
- Borrower financial behavior
- Interest rate distribution
- Default risk patterns
- Risk-based loan grading

The project focuses on understanding how borrower income influences:
- interest rates
- default probabilities
- lending risk classification

It explores whether economically weaker borrowers face disproportionately higher borrowing costs and financial risk.

---

# Dashboard Features

## 1. Income Distribution Analysis
- Borrower income distribution
- Income group segmentation
- Statistical summaries

## 2. Interest Rate Analysis
- Income vs interest rate relationship
- Interest rate distribution across income groups
- Lending inequality visualization

## 3. Default Rate Analysis
- Default rates by income group
- Financial stress comparison
- Interest rate vs default relationship

## 4. Risk Grade Analysis
- LendingClub risk grade distribution
- Heatmap visualization
- Risk segmentation analysis

## 5. Financial Insights
- Key economic observations
- Lending inequality findings
- Risk-based lending interpretation

---

# Tech Stack

## Programming Language
- Python

## Libraries Used
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

---

# Project Structure

```bash
credit-inequality-dashboard/
│
├── app.py
├── loans_full_schema.csv
├── requirements.txt
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/credit-inequality-dashboard.git
```

## Move Into Project Folder

```bash
cd credit-inequality-dashboard
```

## Install Required Libraries

```bash
pip install -r requirements.txt
```

---

# Run Dashboard

```bash
streamlit run app.py
```

---

# Dataset

Dataset Source:
LendingClub Loan Dataset

The dataset includes:
- borrower income
- loan amount
- interest rates
- loan status
- credit information
- borrower risk grades

---

# Key Insights

## Lending Inequality Exists
Lower-income borrowers generally face higher interest rates compared to higher-income borrowers.

## Higher Default Risk
Economically weaker borrowers exhibit higher default probabilities.

## Risk-Based Segmentation
Lower-income borrowers are more concentrated in higher-risk lending grades.

## Financial Stress Cycle
Higher interest rates may contribute to greater repayment burden and increased defaults.

---

# Future Improvements

Possible future enhancements:
- Real-time financial datasets
- Advanced statistical analysis
- Explainable AI integration
- Interactive filtering system
- Power BI integration

---

# Learning Outcomes

This project helped in understanding:
- financial analytics
- borrower risk analysis
- lending inequality
- data visualization
- fintech analytics
- dashboard development

---

# Author

Shreshth Rai

---

# License

This project is open-source and available under the MIT License.

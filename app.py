import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Credit Inequality Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown(
    """
    <style>
    .main {
        background-color: #0f172a;
        color: white;
    }

    h1, h2, h3, h4 {
        color: #38bdf8;
    }

    .stMetric {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 12px;
    }

    .css-1d391kg {
        background-color: #111827;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
df = pd.read_csv("loans_full_schema.csv")

# --------------------------------------------------
# DATA PREPROCESSING
# --------------------------------------------------
def income_group(income):
    if income < 40000:
        return "Low Income"
    elif income < 100000:
        return "Middle Income"
    else:
        return "High Income"


df['income_group'] = df['annual_income'].apply(income_group)

# Default flag

default_status = ['Charged Off', 'Default', 'Late (31-120 days)']


df['default_flag'] = df['loan_status'].apply(
    lambda x: 1 if x in default_status else 0
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("📌 Dashboard Navigation")

section = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Income Distribution",
        "Interest Rate Analysis",
        "Default Analysis",
        "Risk Grade Analysis",
        "Insights"
    ]
)

# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------
if section == "Overview":

    st.title("📊 Credit Inequality & Lending Risk Dashboard")

    st.markdown("""
    This dashboard analyzes borrower financial behavior using LendingClub loan data.

    ### Objectives

    - Analyze borrower income distribution
    - Study lending inequality
    - Examine interest rate differences
    - Understand default behavior
    - Explore risk-based loan grading
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Borrowers", f"{len(df):,}")

    col2.metric(
        "Average Interest Rate",
        f"{df['interest_rate'].mean():.2f}%"
    )

    col3.metric(
        "Average Income",
        f"${df['annual_income'].mean():,.0f}"
    )

    st.markdown("---")

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

# --------------------------------------------------
# INCOME DISTRIBUTION
# --------------------------------------------------
elif section == "Income Distribution":

    st.title("💰 Income Distribution Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Income Statistics")
        st.dataframe(df['annual_income'].describe())

    with col2:
        income_counts = df['income_group'].value_counts().reset_index()
        income_counts.columns = ['Income Group', 'Count']

        fig = px.pie(
            income_counts,
            names='Income Group',
            values='Count',
            title='Borrowers by Income Group'
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Annual Income Distribution")

    fig = px.histogram(
        df,
        x='annual_income',
        nbins=50,
        title='Income Distribution'
    )

    fig.update_xaxes(type='log')

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# INTEREST RATE ANALYSIS
# --------------------------------------------------
elif section == "Interest Rate Analysis":

    st.title("📈 Income vs Interest Rate")

    fig = px.scatter(
        df,
        x='annual_income',
        y='interest_rate',
        color='income_group',
        opacity=0.5,
        title='Income vs Interest Rate'
    )

    fig.update_xaxes(type='log')

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Interest Rate by Income Group")

    fig2 = px.box(
        df,
        x='income_group',
        y='interest_rate',
        color='income_group'
    )

    st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# DEFAULT ANALYSIS
# --------------------------------------------------
elif section == "Default Analysis":

    st.title("⚠️ Default Rate Analysis")

    default_rates = df.groupby(
        'income_group'
    )['default_flag'].mean().reset_index()

    default_rates['default_flag'] *= 100

    fig = px.bar(
        default_rates,
        x='income_group',
        y='default_flag',
        color='income_group',
        title='Default Rate by Income Group'
    )

    fig.update_layout(yaxis_title='Default Rate (%)')

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Average Interest Rate & Default Rate")

    combined = df.groupby('income_group').agg({
        'interest_rate':'mean',
        'default_flag':'mean'
    }).reset_index()

    combined['default_flag'] *= 100

    st.dataframe(combined)

# --------------------------------------------------
# RISK GRADE ANALYSIS
# --------------------------------------------------
elif section == "Risk Grade Analysis":

    st.title("🏦 Risk Grade Distribution")

    st.markdown(
        """
        LendingClub assigns grades based on borrower risk.

        - Grade A → Lowest Risk
        - Grade G → Highest Risk
        """
    )

    grade_percent = pd.crosstab(
        df['income_group'],
        df['grade'],
        normalize='index'
    ) * 100

    fig, ax = plt.subplots(figsize=(10,6))

    sns.heatmap(
        grade_percent,
        annot=True,
        cmap='Blues',
        fmt='.1f',
        ax=ax
    )

    st.pyplot(fig)

    st.subheader("Average Interest Rate by Grade")

    grade_interest = df.groupby('grade')['interest_rate'].mean().reset_index()

    fig2 = px.bar(
        grade_interest,
        x='grade',
        y='interest_rate',
        color='grade'
    )

    st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# INSIGHTS
# --------------------------------------------------
elif section == "Insights":

    st.title("🧠 Key Financial Insights")

    st.markdown(
        """
        ## Major Findings

        ### 1. Lending Inequality Exists
        Lower-income borrowers generally face higher interest rates.

        ### 2. Higher Default Risk
        Lower-income borrowers show higher default probabilities.

        ### 3. Risk-Based Segmentation
        Economically weaker borrowers are concentrated in riskier grades.

        ### 4. Financial Stress Cycle
        Higher interest rates increase repayment burden and financial stress.

        ### 5. Credit Accessibility vs Fairness
        Digital lending improves access but pricing inequality may still persist.
        """
    )

    st.success("Dashboard Analysis Completed Successfully")



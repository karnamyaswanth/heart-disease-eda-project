import streamlit as st
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="Heart Disease EDA Dashboard",
    page_icon="📊",
    layout="wide"
)

# Header
st.title("📊 Heart Disease Exploratory Data Analysis Dashboard")
st.markdown("### Analysis of Patient Health Attributes and Heart Disease Patterns")
st.markdown("---")

# Overview
st.subheader("📌 Project Overview")

st.write("""
This Exploratory Data Analysis (EDA) project examines the Heart Disease dataset
to identify patterns, trends, distributions, and relationships among health factors.

**Objectives**
- Understand dataset characteristics
- Analyze variable distributions
- Identify correlations among features
- Explore factors associated with heart disease
- Present insights using visual analytics
""")

st.markdown("---")

# Load Images
age_dist = Image.open("charts/chart1_age_distribution.png")
target_dist = Image.open("charts/chart2_target_distribution.png")
chol_box = Image.open("charts/chart3_cholesterol_boxplot.png")
heatmap = Image.open("charts/chart4_heatmap.png")
scatter = Image.open("charts/chart5_scatter.png")

# KPI Section
st.subheader("📈 Key Analysis Areas")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Dataset", "Heart Disease")

with col2:
    st.metric("Charts", "5")

with col3:
    st.metric("Analysis Type", "EDA")

st.markdown("---")

# Distribution Analysis
st.subheader("📊 Distribution Analysis")

col1, col2 = st.columns(2)

with col1:
    st.image(age_dist, use_container_width=True)
    st.caption("Age Distribution")

with col2:
    st.image(target_dist, use_container_width=True)
    st.caption("Heart Disease Distribution")

st.markdown("---")

# Cholesterol Analysis
st.subheader("🩺 Cholesterol Analysis")

st.image(chol_box, use_container_width=True)

st.info("""
The boxplot helps identify the spread of cholesterol levels,
including possible outliers and variability among patients.
""")

st.markdown("---")

# Correlation Analysis
st.subheader("🔥 Correlation Heatmap")

st.image(heatmap, use_container_width=True)

st.success("""
The correlation heatmap highlights relationships between medical attributes.
Strong correlations can help identify factors associated with heart disease.
""")

st.markdown("---")

# Scatter Plot Analysis
st.subheader("🔍 Age vs Cholesterol Relationship")

st.image(scatter, use_container_width=True)

st.info("""
This scatter plot visualizes how age and cholesterol levels vary
across patients and their heart disease status.
""")

st.markdown("---")

# Findings
st.subheader("📋 Key Findings")

st.write("""
1. Most patients fall within middle-aged and older age groups.
2. Heart disease cases are distributed across different age ranges.
3. Cholesterol levels vary considerably among patients.
4. Several medical attributes show meaningful correlations.
5. Age and cholesterol demonstrate observable patterns related to heart disease.
""")

st.markdown("---")

# Conclusion
st.subheader("✅ Conclusion")

st.success("""
Exploratory Data Analysis revealed important trends, distributions,
and relationships within the Heart Disease dataset. These insights
can support predictive modeling and healthcare decision-making.
""")

st.markdown("---")

# Footer
st.caption(
    "Heart Disease Exploratory Data Analysis Project | Data Science & Analytics"
)
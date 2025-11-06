import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
st.set_page_config(page_title="Wine Quality Dashboard", layout="wide")

# Load dataset from local CSV or URL (replace with your own path as needed)
@st.cache_data
def load_data():
    return pd.read_csv("winequality.csv")  # If you have the file locally, else use your path

df = load_data()

st.title("Wine Quality Data Dashboard")
st.markdown("""
Explore wine quality data interactively with filters and Seaborn visualizations from a detailed analysis.
""")

# Sidebar filters
st.sidebar.header("Filter the Data")

# Filter by wine color
colors = st.sidebar.multiselect("Wine Color", options=df['color'].unique(), default=df['color'].unique())

# Filter by quality selection range slider
min_quality, max_quality = int(df['quality'].min()), int(df['quality'].max())
quality_range = st.sidebar.slider("Select Quality Range", min_quality, max_quality, (min_quality, max_quality))

# Filter dataframe based on selections
filtered_data = df[(df['color'].isin(colors)) & (df['quality'] >= quality_range[0]) & (df['quality'] <= quality_range[1])]

# Display filtered data summary
st.sidebar.markdown(f"Number of samples: {filtered_data.shape[0]}")

# Main layout columns
col1, col2 = st.columns(2)

# 1. Violin Plot - Quality distribution by color
def plot_violin(data):
    fig, ax = plt.subplots(figsize=(10,6))
    sns.violinplot(data=data, x='quality', hue='color', palette='mako', split=True, ax=ax)
    ax.set_title('Wine Quality Distribution by Color')
    st.pyplot(fig)

# 2. Scatter Plot - Alcohol vs Quality colored by wine color
def plot_scatter(data):
    fig, ax = plt.subplots(figsize=(10,6))
    sns.scatterplot(data=data, x='alcohol', y='quality', hue='color', alpha=0.7, ax=ax)
    ax.set_title('Alcohol Content vs. Quality by Color')
    st.pyplot(fig)

# 3. Heatmap - Correlation heatmap of features
def plot_corr_heatmap(data):
    fig, ax = plt.subplots(figsize=(12,8))
    corr = data[['fixed acidity', 'volatile acidity', 'citric acid', 'residual sugar', 'chlorides', 
                 'free sulfur dioxide', 'total sulfur dioxide', 'density', 'pH', 'sulphates', 'alcohol', 'quality']].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, ax=ax)
    ax.set_title('Correlation Heatmap of Wine Attributes')
    st.pyplot(fig)

# 4. Box Plot - Alcohol content by color
def plot_box(data):
    fig, ax = plt.subplots(figsize=(8,5))
    sns.boxplot(data=data, x='color', y='alcohol', palette='Set2', ax=ax)
    ax.set_title('Alcohol Content by Wine Color')
    st.pyplot(fig)

with col1:
    st.subheader("Violin Plot")
    plot_violin(filtered_data)

    st.subheader("Box Plot")
    plot_box(filtered_data)

with col2:
    st.subheader("Scatter Plot")
    plot_scatter(filtered_data)

    st.subheader("Correlation Heatmap")
    plot_corr_heatmap(filtered_data)

# Show the filtered dataframe
st.markdown("### Filtered Data Table")
st.dataframe(filtered_data)

# Expandable info section
with st.expander("About this dashboard"):
    st.write("""
    This dashboard is based on the detailed data analysis and insights from the provided notebook.
    Use the sidebar filters to explore the wine dataset dynamically. Visualizations update automatically.
    """)


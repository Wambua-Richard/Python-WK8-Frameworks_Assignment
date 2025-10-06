# app.py
"""
Streamlit App for CORD-19 Metadata Exploration
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_cleaned.csv", low_memory=False)
    return df

# Main App
def main():
    st.title("📊 CORD-19 Metadata Explorer")
    st.markdown(
        """
        This app allows you to explore the **CORD-19 dataset metadata**.  
        You can browse papers, visualize publication trends, and interactively explore journals and titles.
        """
    )

    # Load dataset
    df = load_data()

    # Show sample of the data
    st.subheader("🔍 Data Preview")
    st.write(df.sample(5))

    # Sidebar Filters
    st.sidebar.header("Filters")
    year_min, year_max = int(df["publish_year"].min()), int(df["publish_year"].max())
    year_range = st.sidebar.slider("Select Publication Year Range", year_min, year_max, (year_min, year_max))

    journal_choice = st.sidebar.selectbox(
        "Filter by Journal", options=["All"] + list(df["journal"].value_counts().head(20).index)
    )

    filtered_df = df[
        (df["publish_year"].between(year_range[0], year_range[1]))
        & ((df["journal"] == journal_choice) if journal_choice != "All" else True)
    ]

    st.subheader("📈 Publications Over Time")
    year_counts = filtered_df["publish_year"].value_counts().sort_index()

    fig1, ax1 = plt.subplots(figsize=(10, 6))
    sns.lineplot(x=year_counts.index, y=year_counts.values, marker="o", ax=ax1)
    ax1.set_title("Publications Over Time")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Number of Papers")
    st.pyplot(fig1)

    st.subheader("🏆 Top Journals")
    top_journals = filtered_df["journal"].value_counts().head(10)
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis", ax=ax2)
    ax2.set_title("Top 10 Journals")
    ax2.set_xlabel("Number of Papers")
    st.pyplot(fig2)

    st.subheader("☁️ Word Cloud of Titles")
    titles = " ".join(filtered_df["title"].dropna().astype(str).tolist())
    wordcloud = WordCloud(width=1000, height=600, background_color="white").generate(titles)
    fig3, ax3 = plt.subplots(figsize=(12, 8))
    ax3.imshow(wordcloud, interpolation="bilinear")
    ax3.axis("off")
    st.pyplot(fig3)

    st.subheader("📊 Top Sources")
    if "source_x" in df.columns:
        fig4, ax4 = plt.subplots(figsize=(10, 6))
        filtered_df["source_x"].value_counts().head(10).plot(kind="bar", color="skyblue", ax=ax4)
        ax4.set_title("Top Sources of Papers")
        ax4.set_xlabel("Source")
        ax4.set_ylabel("Count")
        st.pyplot(fig4)

    st.markdown("---")
    st.write(f"Dataset Size after filtering: **{len(filtered_df)} papers**")

if __name__ == "__main__":
    main()

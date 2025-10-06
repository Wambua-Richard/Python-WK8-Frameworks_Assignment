# explore_metadata.py
"""
CORD-19 Metadata Workflow Pipeline
Steps:
1. Data Loading & Exploration
2. Data Cleaning & Preparation
3. Analysis & Visualization
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from wordcloud import WordCloud

sns.set(style="whitegrid")

def main():
    # -------------------------------
    # Part 1: Data Loading & Exploration
    # -------------------------------
    print("=== Part 1: Data Loading & Exploration ===")
    print("Loading metadata.csv ...")
    df = pd.read_csv("metadata.csv", low_memory=False)
    print(f"Data loaded! Shape: {df.shape}\n")

    # Preview
    print("Preview of dataset:")
    print(df.head(), "\n")

    # Data types and structure
    print("DataFrame Info:")
    print(df.info(), "\n")

    # Missing values in important columns
    important_cols = ["title", "doi", "abstract", "publish_time", "authors", "journal"]
    print("Missing values in important columns:")
    print(df[important_cols].isnull().sum(), "\n")

    # Summary statistics
    print("Summary statistics for numerical columns:")
    print(df.describe(), "\n")

    # -------------------------------
    # Part 2: Data Cleaning & Preparation
    # -------------------------------
    print("=== Part 2: Data Cleaning & Preparation ===")

    # Drop columns with >80% missing
    threshold = 0.8 * len(df)
    cols_to_drop = [col for col in df.columns if df[col].isnull().sum() > threshold]
    df_clean = df.drop(columns=cols_to_drop)
    print(f"Dropped {len(cols_to_drop)} columns with >80% missing values.\n")

    # Drop rows missing essential fields
    df_clean = df_clean.dropna(subset=["title", "abstract"])
    print(f"Rows remaining after dropping missing title/abstract: {df_clean.shape[0]}\n")

    # Fill missing journals
    df_clean["journal"] = df_clean["journal"].fillna("Unknown")

    # Convert publish_time to datetime
    df_clean["publish_time"] = pd.to_datetime(df_clean["publish_time"], errors="coerce")
    df_clean["publish_year"] = df_clean["publish_time"].dt.year

    # Add abstract word count
    df_clean["abstract_word_count"] = df_clean["abstract"].astype(str).apply(lambda x: len(x.split()))

    print("Cleaned dataset shape:", df_clean.shape, "\n")

    # Save cleaned dataset
    df_clean.to_csv("metadata_cleaned.csv", index=False)
    print("Saved cleaned dataset as metadata_cleaned.csv\n")

    # -------------------------------
    # Part 3: Analysis & Visualization
    # -------------------------------
    print("=== Part 3: Analysis & Visualization ===")

    # 3.1 Papers by Year
    year_counts = df_clean["publish_year"].value_counts().sort_index()
    print("Number of papers by year:")
    print(year_counts, "\n")

    plt.figure(figsize=(10,6))
    sns.lineplot(x=year_counts.index, y=year_counts.values, marker="o")
    plt.title("Publications Over Time")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.tight_layout()
    plt.savefig("publications_over_time.png")
    plt.show()

    # 3.2 Top Journals
    top_journals = df_clean["journal"].value_counts().head(10)
    print("Top 10 Journals:")
    print(top_journals, "\n")

    plt.figure(figsize=(10,6))
    sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
    plt.title("Top 10 Journals by Publication Count")
    plt.xlabel("Number of Papers")
    plt.ylabel("Journal")
    plt.tight_layout()
    plt.savefig("top_journals.png")
    plt.show()

    # 3.3 Frequent Words in Titles
    titles = df_clean["title"].dropna().astype(str).str.lower()
    words = " ".join(titles).split()
    word_freq = Counter(words)
    common_words = word_freq.most_common(20)
    print("Most Frequent Words in Titles:")
    print(common_words, "\n")

    wordcloud = WordCloud(width=1000, height=600, background_color="white").generate(" ".join(titles))
    plt.figure(figsize=(12,8))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud of Paper Titles")
    plt.tight_layout()
    plt.savefig("title_wordcloud.png")
    plt.show()

    # 3.4 Source Distribution (if exists)
    if "source_x" in df_clean.columns:
        plt.figure(figsize=(10,6))
        df_clean["source_x"].value_counts().head(10).plot(kind="bar", color="skyblue")
        plt.title("Top Sources of Papers")
        plt.xlabel("Source")
        plt.ylabel("Count")
        plt.tight_layout()
        plt.savefig("source_distribution.png")
        plt.show()

    print("Pipeline complete! Outputs saved as CSV and PNG images.")

if __name__ == "__main__":
    main()


# CORD-19 Metadata Analysis & Streamlit Application



# Part 1: Data Loading & Exploration

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load dataset (replace with 'metadata.csv' for full dataset)
df = pd.read_csv("metadata_sample.csv")

# Basic exploration
print("Shape of dataset (rows, columns):", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nData structure:\n")
print(df.info())
print("\nMissing values in each column:\n", df.isnull().sum())
print("\nSummary statistics:\n", df.describe())

# Part 2: Data Cleaning & Preparation


# Handle missing journals
df['journal'] = df['journal'].fillna("Unknown")

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Create abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Check after cleaning
print("\nAfter cleaning:\n")
print(df.info())
print(df.head())

# Part 3: Data Analysis & Visualization


# 1. Publications by year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values, color="skyblue")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Publications")
plt.show()

# 2. Top Journals
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(8,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
plt.title("Top Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.show()

# 3. Word Cloud from titles
all_titles = " ".join(df['title'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)

plt.figure(figsize=(12,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.show()

# 4. Papers by source
source_counts = df['source_x'].value_counts().head(10)
plt.figure(figsize=(8,5))
sns.barplot(x=source_counts.values, y=source_counts.index, palette="coolwarm")
plt.title("Distribution of Papers by Source")
plt.xlabel("Number of Papers")
plt.show()

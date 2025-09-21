
# Streamlit Application

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
df = pd.read_csv("metadata_sample.csv")
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Interactive year range
years = st.slider("Select Year Range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
filtered_df = df[(df['year'] >= years[0]) & (df['year'] <= years[1])]

# Show sample data
st.subheader("Sample Data")
st.dataframe(filtered_df.head())

# Publications by year
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Top Journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="viridis")
ax.set_title("Top Journals Publishing COVID-19 Research")
st.pyplot(fig)

# Word Cloud of Titles
st.subheader("Word Cloud of Titles")
all_titles = " ".join(filtered_df['title'].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
fig, ax = plt.subplots(figsize=(12,6))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

with open("app.py", "w") as f:
    f.write(streamlit_code)

print("✅ Streamlit app code has been saved to app.py. Run it with: streamlit run app.py")

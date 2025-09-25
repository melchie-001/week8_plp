import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

# Load and cache data
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv", sep="\t")
    if 'publish_time' in df.columns:
        df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
        df['year'] = df['publish_time'].dt.year
    else:
        df['year'] = None
    return df

df = load_data()

# App layout
st.title("CORD-19 Data Explorer")
st.write("📊 Simple exploration of COVID-19 research papers using the CORD-19 metadata")

# Row limit control
row_limit = st.slider("Select number of rows to display", min_value=10, max_value=100, value=20)
st.subheader("📄 Sample of Metadata")
st.dataframe(df.head(row_limit))

# Interactive filters
st.markdown("---")
st.subheader("🔍 Filter Papers")
year_range = st.slider("Select publication year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
selected_journal = st.selectbox("Filter by journal", options=["All"] + sorted(df['journal'].dropna().unique().tolist()))

# # Apply filters
# filtered_df = df[df['year'].between(year_range[0], year_range[1])]
# if selected_journal != "All":
#     filtered_df = filtered_df[filtered_df['journal'] == selected_journal]

# # Show filtered sample
# st.subheader("📄 Sample of Filtered Data")
# st.dataframe(filtered_df[['title', 'authors', 'journal', 'year']].head(10))

# # Visualization 1: Publications over time
# st.markdown("---")
# st.subheader("📈 Publications Over Time")
# year_counts = filtered_df['year'].value_counts().sort_index()
# fig1, ax1 = plt.subplots()
# sns.lineplot(x=year_counts.index, y=year_counts.values, ax=ax1)
# ax1.set_xlabel("Year")
# ax1.set_ylabel("Number of Papers")
# ax1.set_title("Publications Over Time")
# st.pyplot(fig1)

# # Visualization 2: Top Journals
# st.subheader("🏆 Top Journals")
# top_journals = filtered_df['journal'].value_counts().head(10)
# fig2, ax2 = plt.subplots()
# sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2)
# ax2.set_xlabel("Number of Papers")
# ax2.set_title("Top Publishing Journals")
# st.pyplot(fig2)

# # Visualization 3: Word Cloud of Titles
# st.subheader("☁️ Word Cloud of Paper Titles")
# titles = filtered_df['title'].dropna().str.lower().str.replace(r'[^a-z\s]', '', regex=True)
# word_freq = Counter(" ".join(titles).split())
# wordcloud = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_freq)
# fig3, ax3 = plt.subplots()
# ax3.imshow(wordcloud, interpolation='bilinear')
# ax3.axis('off')
# st.pyplot(fig3)

# # Visualization 4: Source Distribution
# st.subheader("🧭 Distribution by Source")
# source_counts = filtered_df['source_x'].value_counts()
# fig4, ax4 = plt.subplots()
# sns.barplot(x=source_counts.index, y=source_counts.values, ax=ax4)
# ax4.set_xlabel("Source")
# ax4.set_ylabel("Number of Papers")
# ax4.set_title("Distribution of Papers by Source")
# st.pyplot(fig4)

# Optional: Download filtered data
st.download_button("📥 Download filtered data as CSV", filtered_df.to_csv(index=False), "filtered_data.csv", "text/csv")

# Reflection section
st.markdown("---")
st.subheader("📝 Reflection")
st.write("""
This dashboard helped explore trends in COVID-19 research across journals, years, and sources.
Key insights include:
- Publication spikes in 2020–2021
- Dominance of certain journals
- Frequent keywords like 'virus', 'infection', 'respiratory'

Challenges included handling missing data and optimizing performance. Streamlit made interactive exploration intuitive and fast.
""")

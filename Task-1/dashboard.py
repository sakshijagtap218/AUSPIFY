
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# NETFLIX ANALYTICS DASHBOARD
# ==========================================

st.set_page_config(
    page_title="Netflix Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# Load cleaned dataset
DATA_PATH = Path(__file__).resolve().parent / "cleaned_netflix_data.csv"

if not DATA_PATH.is_file():
    st.error("Cleaned dataset not found. Run netflix_cleaning.py first.")
    st.stop()

df = pd.read_csv(DATA_PATH)

required_columns = [
    "show_id", "type", "title", "country",
    "release_year", "rating", "listed_in"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

# Prepare data
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

# ==========================================
# HEADER
# ==========================================

st.title("🎬 Netflix Analytics Dashboard")

st.caption(
    "Interactive Data Analysis | Netflix Movies & TV Shows"
)

st.divider()

# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

types = sorted(df["type"].dropna().unique().tolist())

selected_types = st.sidebar.multiselect(
    "Select Content Type",
    types,
    default=types
)

valid_years = df["release_year"].dropna()

if valid_years.empty:
    st.error("No valid release year data available.")
    st.stop()

min_year = int(valid_years.min())
max_year = int(valid_years.max())

selected_years = st.sidebar.slider(
    "Select Release Year",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

country_options = (
    df["country"]
    .dropna()
    .astype(str)
    .str.split(",")
    .explode()
    .str.strip()
)

country_options = sorted(
    country_options[
        ~country_options.isin(["", "Unknown"])
    ].unique().tolist()
)

selected_countries = st.sidebar.multiselect(
    "Select Country",
    country_options
)

# ==========================================
# APPLY FILTERS
# ==========================================

filtered = df[
    (df["type"].isin(selected_types)) &
    (df["release_year"].between(
        selected_years[0], selected_years[1]
    ))
].copy()

if selected_countries:
    filtered = filtered[
        filtered["country"].apply(
            lambda value: any(
                country.strip() in selected_countries
                for country in str(value).split(",")
            )
        )
    ]

if filtered.empty:
    st.warning("No records found for selected filters.")
    st.stop()

# ==========================================
# KPI CARDS
# ==========================================

total_titles = len(filtered)

total_movies = (
    filtered["type"].eq("Movie").sum()
)

total_tv = (
    filtered["type"].eq("TV Show").sum()
)

unique_countries = (
    filtered["country"]
    .fillna("Unknown")
    .str.split(",")
    .explode()
    .str.strip()
    .replace("Unknown", pd.NA)
    .dropna()
    .nunique()
)

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Titles", f"{total_titles:,}")
col2.metric("Movies", f"{total_movies:,}")
col3.metric("TV Shows", f"{total_tv:,}")
col4.metric("Countries", f"{unique_countries:,}")

st.divider()

# ==========================================
# CONTENT TYPE DISTRIBUTION
# ==========================================

st.subheader("Content Type Distribution")

type_data = (
    filtered.groupby("type")
    .size()
    .reset_index(name="titles")
)

fig_type = px.pie(
    type_data,
    names="type",
    values="titles",
    hole=0.45,
    title="Movies vs TV Shows"
)

st.plotly_chart(
    fig_type,
    use_container_width=True
)

# ==========================================
# RELEASE YEAR ANALYSIS
# ==========================================

st.subheader("Content Release Year Analysis")

year_data = (
    filtered.dropna(subset=["release_year"])
    .groupby("release_year")
    .size()
    .reset_index(name="titles")
)

fig_year = px.bar(
    year_data,
    x="release_year",
    y="titles",
    title="Titles Released by Year",
    labels={
        "release_year": "Release Year",
        "titles": "Number of Titles"
    }
)

st.plotly_chart(
    fig_year,
    use_container_width=True
)

# ==========================================
# COUNTRY ANALYSIS
# ==========================================

st.subheader("Top 10 Countries")

country_data = (
    filtered["country"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

country_data = country_data[
    ~country_data.isin(["", "Unknown"])
]

top_countries = (
    country_data.value_counts()
    .head(10)
    .rename_axis("country")
    .reset_index(name="titles")
)

fig_country = px.bar(
    top_countries.sort_values("titles"),
    x="titles",
    y="country",
    orientation="h",
    title="Top 10 Countries by Title Count"
)

st.plotly_chart(
    fig_country,
    use_container_width=True
)

# ==========================================
# RATING ANALYSIS
# ==========================================

st.subheader("Rating Analysis")

rating_data = (
    filtered["rating"]
    .fillna("Unknown")
    .value_counts()
    .head(10)
    .rename_axis("rating")
    .reset_index(name="titles")
)

fig_rating = px.bar(
    rating_data,
    x="rating",
    y="titles",
    title="Netflix Content Ratings"
)

st.plotly_chart(
    fig_rating,
    use_container_width=True
)

# ==========================================
# GENRE ANALYSIS
# ==========================================

st.subheader("Top 10 Genres")

genre_data = (
    filtered["listed_in"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

genre_data = genre_data[
    ~genre_data.isin(["", "Unknown"])
]

top_genres = (
    genre_data.value_counts()
    .head(10)
    .rename_axis("genre")
    .reset_index(name="titles")
)

fig_genre = px.bar(
    top_genres.sort_values("titles"),
    x="titles",
    y="genre",
    orientation="h",
    title="Top 10 Netflix Genres"
)

st.plotly_chart(
    fig_genre,
    use_container_width=True
)

# ==========================================
# DATA TABLE
# ==========================================

st.divider()

st.subheader("Netflix Dataset Preview")

st.dataframe(
    filtered[
        [
            "show_id",
            "type",
            "title",
            "director",
            "country",
            "release_year",
            "rating",
            "duration"
        ]
    ].head(100),
    use_container_width=True
)

# ==========================================
# DOWNLOAD FILTERED DATA
# ==========================================

csv_data = filtered.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Filtered Netflix Dataset",
    data=csv_data,
    file_name="netflix_filtered_data.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "Netflix Analytics Dashboard | Built with Python, Pandas, "
    "Plotly and Streamlit"
)

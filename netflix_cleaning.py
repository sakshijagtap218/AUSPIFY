
import pandas as pd
from pathlib import Path

# ======================================================
# AUSPIFY INTERNSHIP
# TASK 1: NETFLIX DATA CLEANING & PREPARATION
# ======================================================

BASE_DIR = Path(__file__).resolve().parent

# STEP 1: IMPORT DATASET
# ======================================================

print("\n" + "=" * 60)
print("      NETFLIX DATA CLEANING AND PREPARATION")
print("=" * 60)

possible_paths = [
    BASE_DIR / "netflix_titles.csv" / "Dataset.csv",
    BASE_DIR / "Dataset.csv",
    BASE_DIR / "netflix_titles.csv"
]

dataset_path = next(
    (path for path in possible_paths if path.is_file()),
    None
)

if dataset_path is None:
    raise FileNotFoundError(
        "Dataset.csv not found. Check your project folder."
    )

df = pd.read_csv(dataset_path)

if df.empty:
    raise ValueError("The Netflix dataset is empty.")

print("\nSTEP 1: DATASET IMPORTED SUCCESSFULLY")
print("Dataset Location:", dataset_path)
print("Original Rows:", len(df))
print("Original Columns:", len(df.columns))


# Standardize column names
df.columns = (
    df.columns.astype(str)
    .str.strip()
    .str.lower()
    .str.replace(r"\s+", "_", regex=True)
)

required_columns = [
    "show_id", "type", "title",
    "director", "country", "date_added",
    "release_year", "rating", "duration", "listed_in"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Required columns are missing: {missing_columns}"
    )


# STEP 2: IDENTIFY AND HANDLE MISSING VALUES
# ======================================================

print("\n" + "=" * 60)
print("STEP 2: MISSING VALUE HANDLING")
print("=" * 60)

# Clean extra and blank spaces before checking missing values
def clean_text(value):
    if isinstance(value, str):
        value = " ".join(value.split())
        return value if value else pd.NA
    return value

for column in df.columns:
    df[column] = df[column].map(clean_text)

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nTotal Missing Values Before Cleaning:",
      df.isnull().sum().sum())

# Missing show IDs cannot be reliably invented
missing_ids = df["show_id"].isna().sum()

if missing_ids > 0:
    df = df.dropna(subset=["show_id"]).copy()

    print("\nRows removed due to missing Show IDs:",
          missing_ids)

# Fill missing text values
for column in df.columns:

    if column == "show_id":
        continue

    is_text_column = (
        pd.api.types.is_string_dtype(df[column].dtype)
        or df[column].dtype == object
    )

    if is_text_column:
        df[column] = df[column].fillna("Unknown")

    # Fill missing numeric values using median
    elif pd.api.types.is_numeric_dtype(df[column]):
        if df[column].isna().any():

            median_value = df[column].median()

            if pd.notna(median_value):

                if column == "release_year":
                    median_value = int(round(median_value))

                df[column] = df[column].fillna(median_value)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nTotal Missing Values After Cleaning:",
      df.isnull().sum().sum())


# STEP 3: REMOVE DUPLICATES AND FORMATTING ISSUES
# ======================================================

print("\n" + "=" * 60)
print("STEP 3: DUPLICATE REMOVAL AND FORMATTING")
print("=" * 60)

# Remove completely duplicate records
duplicate_rows = df.duplicated().sum()

df = df.drop_duplicates()

print("\nComplete Duplicate Records Found:", duplicate_rows)

# Remove duplicate Netflix Show IDs
duplicate_ids = df["show_id"].duplicated().sum()

df = df.drop_duplicates(
    subset=["show_id"],
    keep="first"
)

print("Duplicate Show IDs Found:", duplicate_ids)

print("Duplicate Removal Completed!")

# Remove unnecessary spaces from text values
for column in df.columns:
    df[column] = df[column].map(clean_text)

print("\nFormatting inconsistencies handled!")


# STEP 4: STANDARDIZE COUNTRY, RATING AND TYPE
# ======================================================

print("\n" + "=" * 60)
print("STEP 4: DATA STANDARDIZATION")
print("=" * 60)


# Standardize Type column
def standardize_type(value):

    if not isinstance(value, str):
        return value

    value = value.strip()

    type_mapping = {
        "movie": "Movie",
        "tv show": "TV Show"
    }

    return type_mapping.get(value.casefold(), value)


df["type"] = df["type"].map(standardize_type)


# Standardize Country column
def standardize_country(value):

    if not isinstance(value, str):
        return value

    if value.casefold() == "unknown":
        return "Unknown"

    countries = []

    for country in value.split(","):

        country = " ".join(country.split())

        if country:

            # Preserve short uppercase abbreviations
            if not (country.isupper() and len(country) <= 3):
                country = country.title()

            countries.append(country)

    return ", ".join(countries) if countries else "Unknown"


df["country"] = df["country"].map(standardize_country)


# Standardize Rating column
def standardize_rating(value):

    if not isinstance(value, str):
        return value

    if value.casefold() == "unknown":
        return "Unknown"

    return value.upper()


df["rating"] = df["rating"].map(standardize_rating)


print("\nStandardized Type Values:")
print(df["type"].value_counts())

print("\nStandardized Country Samples:")
print(df["country"].head(10))

print("\nStandardized Rating Values:")
print(df["rating"].value_counts())

print("\nData Standardization Completed!")


# Display standardized columns

print("\n========== STANDARDIZED COLUMNS ==========")

print("\n1. TYPE COLUMN:")
print(df["type"].value_counts())

print("\n2. COUNTRY COLUMN:")
print(df["country"].head(10).to_string(index=False))

print("\n3. RATING COLUMN:")
print(df["rating"].value_counts())

print("\nAll Standardized Columns Displayed Successfully!")



# STEP 5: EXPORT CLEANED DATASET
# ======================================================

print("\n" + "=" * 60)
print("STEP 5: EXPORT CLEANED DATASET")
print("=" * 60)

output_path = BASE_DIR / "cleaned_netflix_data.csv"

df.to_csv(
    output_path,
    index=False,
    encoding="utf-8-sig"
)

print("\nCleaned Dataset Exported Successfully!")
print("Output File:", output_path)


# FINAL DATASET QUALITY REPORT
# ======================================================

print("\n" + "=" * 60)
print("           FINAL DATASET QUALITY REPORT")
print("=" * 60)

print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

print("\nFinal Missing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:",
      df.isnull().sum().sum())

print("\nTotal Duplicate Records:",
      df.duplicated().sum())

print("\nDuplicate Show IDs:",
      df["show_id"].duplicated().sum())

print("\nFinal Dataset Shape:", df.shape)

print("\nExport File Exists:", output_path.is_file())

print("\n" + "=" * 60)
print("       TASK 1 COMPLETED SUCCESSFULLY!")
print("=" * 60)

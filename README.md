# Netflix Data Cleaning & Preparation

## AUSPI​FY Internship – Task 1 (Easy)

### Project Overview
This project focuses on cleaning and preparing the Netflix Movies and TV Shows dataset using Python and Pandas.

The main objective is to identify missing values, remove duplicate records, fix formatting inconsistencies, standardize data, and export the cleaned dataset.

### Technologies Used
- Python
- Pandas
- Streamlit
- Plotly
- Visual Studio Code
- Git and GitHub

### Dataset Information
- Dataset: Netflix Movies and TV Shows
- Total Records: 8,790
- Total Columns: 10
- File Format: CSV

### Tasks Performed
1. Imported the Netflix dataset.
2. Identified and handled missing values.
3. Removed duplicate records.
4. Fixed formatting inconsistencies.
5. Standardized Country, Rating, and Type columns.
6. Exported the cleaned dataset into a CSV file.

### Final Results

| Description | Result |
|---|---:|
| Total Records | 8,790 |
| Total Columns | 10 |
| Missing Values After Cleaning | 0 |
| Duplicate Records | 0 |
| Duplicate Show IDs | 0 |

### Project Files
- `netflix_cleaning.py` – Python data cleaning script.
- `cleaned_netflix_data.csv` – Final cleaned dataset.
- `dashboard.py` – Interactive Netflix analytics dashboard.
- `netflix_titles.csv/Dataset.csv` – Original dataset.

### How to Run the Project

**1. Install required libraries**

```bash
python -m pip install pandas streamlit plotly
```

**2. Run the data cleaning script**

```bash
python netflix_cleaning.py
```

**3. Run the dashboard**

```bash
python -m streamlit run dashboard.py
```

### Output
The project generates a cleaned Netflix dataset and an interactive dashboard featuring content distribution, release-year analysis, country analysis, rating analysis, and genre analysis.

### Internship Details
**Organization:** AUSPIFY  
**Program:** Data Analysis Using Python Internship  
**Task:** Task 1 – Netflix Data Cleaning & Preparation

### Author
GitHub: [sakshijagtap218](https://github.com/sakshijagtap218)

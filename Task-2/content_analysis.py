
# ============================================
# TASK 2: NETFLIX CONTENT TYPE ANALYSIS
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load Cleaned Dataset
df = pd.read_csv("cleaned_netflix_data.csv")

print("\n========== NETFLIX CONTENT ANALYSIS ==========")

# Step 2: Calculate Movies and TV Shows
content_counts = df["type"].value_counts()

total_movies = content_counts.get("Movie", 0)
total_tv_shows = content_counts.get("TV Show", 0)
total_content = total_movies + total_tv_shows

# Calculate percentages
movie_percentage = (total_movies / total_content) * 100
tv_percentage = (total_tv_shows / total_content) * 100

print("\nTotal Movies:", total_movies)
print("Total TV Shows:", total_tv_shows)
print("Total Content:", total_content)

print("\nMovie Percentage: {:.2f}%".format(movie_percentage))
print("TV Show Percentage: {:.2f}%".format(tv_percentage))

# Step 3: Set Visualization Style
sns.set_style("whitegrid")

# Create Dashboard with Two Charts
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Visualization 1: Bar Chart
sns.barplot(
    x=["Movie", "TV Show"],
    y=[total_movies, total_tv_shows],
    ax=axes[0]
)

axes[0].set_title("Netflix Movies vs TV Shows Distribution")
axes[0].set_xlabel("Content Type")
axes[0].set_ylabel("Number of Titles")

for i, value in enumerate([total_movies, total_tv_shows]):
    axes[0].text(i, value + 50, str(value), ha="center")

# Visualization 2: Pie Chart
axes[1].pie(
    [total_movies, total_tv_shows],
    labels=["Movies", "TV Shows"],
    autopct="%1.2f%%",
    startangle=90,
    explode=(0.05, 0)
)

axes[1].set_title("Netflix Content Type Percentage")

# Adjust Layout
plt.suptitle("NETFLIX CONTENT ANALYSIS DASHBOARD", fontsize=16)
plt.tight_layout()

# Save Dashboard
plt.savefig("content_analysis_dashboard.png", dpi=300)

# Display Both Charts
plt.show()

# Step 4: Compare Content Proportions
print("\n========== CONTENT COMPARISON ==========")

if total_movies > total_tv_shows:
    print("Movies are more available than TV Shows.")
elif total_tv_shows > total_movies:
    print("TV Shows are more available than Movies.")
else:
    print("Movies and TV Shows are equally distributed.")

# Step 5: Generate Summary Report
print("\n========== SUMMARY REPORT ==========")

print(f"Total Netflix Titles: {total_content}")
print(f"Movies: {total_movies} ({movie_percentage:.2f}%)")
print(f"TV Shows: {total_tv_shows} ({tv_percentage:.2f}%)")

if total_movies > total_tv_shows:
    conclusion = "Movies dominate Netflix content."
else:
    conclusion = "TV Shows dominate Netflix content."

print("\nConclusion:", conclusion)

# Save Report
with open("content_analysis_report.txt", "w") as file:
    file.write("NETFLIX CONTENT TYPE ANALYSIS REPORT\n")
    file.write("====================================\n")
    file.write(f"Total Content: {total_content}\n")
    file.write(f"Movies: {total_movies} ({movie_percentage:.2f}%)\n")
    file.write(f"TV Shows: {total_tv_shows} ({tv_percentage:.2f}%)\n")
    file.write(f"\nConclusion: {conclusion}\n")

print("\nDashboard and Summary Report saved successfully!")
print("TASK 2 COMPLETED SUCCESSFULLY!")

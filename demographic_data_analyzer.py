import pandas as pd

# Read data
df = pd.read_csv('adult.data.csv')

# 1. How many people of each race are represented?
race_count = df['race'].value_counts()

# 2. Average age of men
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

# 3. Percentage of people with a Bachelor's degree
percentage_bachelors = round(
    (df['education'] == 'Bachelors').mean() * 100,
    1
)

# 4. Percentage with advanced education earning >50K
advanced = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]

higher_education_rich = round(
    (advanced['salary'] == '>50K').mean() * 100,
    1
)

# 5. Percentage without advanced education earning >50K
non_advanced = df[
    ~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
]

lower_education_rich = round(
    (non_advanced['salary'] == '>50K').mean() * 100,
    1
)

# 6. Minimum work hours per week
min_work_hours = df['hours-per-week'].min()

# 7. Percentage of rich among those who work minimum hours
num_min_workers = df[df['hours-per-week'] == min_work_hours]

rich_percentage = round(
    (num_min_workers['salary'] == '>50K').mean() * 100,
    1
)

# 8. Country with highest percentage of >50K earners
country_percentage = (
    df[df['salary'] == '>50K']['native-country']
    .value_counts()
    /
    df['native-country'].value_counts()
) * 100

highest_earning_country = country_percentage.idxmax()
highest_earning_country_percentage = round(
    country_percentage.max(),
    1
)

# 9. Most popular occupation for those earning >50K in India
top_IN_occupation = (
    df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]['occupation']
    .value_counts()
    .idxmax()
)

# Print results
print("Race count:")
print(race_count)

print("\nAverage age of men:", average_age_men)

print("\nPercentage with Bachelor's degree:",
      percentage_bachelors)

print("\nHigher education rich:",
      higher_education_rich)

print("\nLower education rich:",
      lower_education_rich)

print("\nMinimum work hours:",
      min_work_hours)

print("\nRich percentage among minimum-hour workers:",
      rich_percentage)

print("\nHighest earning country:",
      highest_earning_country)

print("\nHighest earning country percentage:",
      highest_earning_country_percentage)

print("\nTop occupation in India:",
      top_IN_occupation)
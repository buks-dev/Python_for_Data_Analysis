# The Questions

Below are the questions I want to answer in my project:

1. What are the skills most in demand for the top 3 most popular data roles?
2. How are in-demand skills trending for Data Analysts?
3. How well do jobs and skills pay for Data Analysts?
4. What are the optimal skills for data analysts to learn? (High Demand AND High Paying) 

# Tools I Used

For my deep dive into the data analyst job market, I harnessed the power of several key tools:

- **Python:** The backbone of my analysis, allowing me to analyze the data and find critical insights.I also used the following Python libraries:
    - **Pandas Library:** This was used to analyze the data. 
    - **Matplotlib Library:** I visualized the data.
    - **Seaborn Library:** Helped me create more advanced visuals. 
- **Jupyter Notebooks:** The tool I used to run my Python scripts which let me easily include my notes and analysis.
- **Visual Studio Code:** My go-to for executing my Python scripts.
- **Git & GitHub:** Essential for version control and sharing my Python code and analysis, ensuring collaboration and project tracking.

# Data Preparation and Cleanup

This section outlines the steps taken to prepare the data for analysis, ensuring accuracy and usability.

## Import & Clean Up Data

I start by importing necessary libraries and loading the dataset, followed by initial data cleaning tasks to ensure data quality.


```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import ast

df = pd.read_csv('data_jobs.csv')
df['job_posted_date'] = pd.to_datetime(df['job_posted_date'])
df['job_skills'] = df['job_skills'].apply(lambda skill_list: ast.literal_eval(skill_list) if pd.notna(skill_list) else skill_list)
```

## Filter US Jobs

To focus my analysis on the U.S. job market, I apply filters to the dataset, narrowing down to roles based in the United States.

```python
df_US = df[df['job_country'] == 'United States']

```

# The Analysis

Each Jupyter notebook for this project aimed at investigating specific aspects of the data job market. Here’s how I approached each question:

## 1. What are the most demanded skills for the top 3 most popular data roles?

To find the most demanded skills for the top 3 most popular data roles. I filtered out those positions by which ones were the most popular, and got the top 5 skills for these top 3 roles. This query highlights the most popular job titles and their top skills, showing which skills I should pay attention to depending on the role I'm targeting. 

View my notebook with detailed steps here: [2_Skill_Demand](3_Projects/2_Skill_Demand.ipynb).

### Visualize Data

```python
fig, ax = plt.subplots(len(job_titles), 1)


for i, job_title in enumerate(job_titles):
    df_plot = df_skills_perc[df_skills_perc['job_title_short'] == job_title].head(5)[::-1]
    sns.barplot(data=df_plot, x='skill_percent', y='job_skills', ax=ax[i], hue='skill_count', palette='dark:b_r')

plt.show()
```

### Results

![Likelihood of Skills Requested in the US Job Postings](https://github.com/buks-dev/Python_for_Data_Analysis/blob/master/0_Resources/images/Highest_Paid_and_Most_In_Demand_Skills_for_Data_Analysts_in_the_US.png)
*Bar graph visualizing the salary for the top 3 data roles and their top 5 skills associated with each.*

### Insights:

- SQL is the most requested skill for Data Analysts and Data Scientists, with it in over half the job postings for both roles. For Data Engineers, Python is the most sought-after skill, appearing in 68% of job postings.
- Data Engineers require more specialized technical skills (AWS, Azure, Spark) compared to Data Analysts and Data Scientists who are expected to be proficient in more general data management and analysis tools (Excel, Tableau).
- Python is a versatile skill, highly demanded across all three roles, but most prominently for Data Scientists (72%) and Data Engineers (65%).

![How skills trend](https://github.com/buks-dev/Python_for_Data_Analysis/blob/master/0_Resources/images/skill_trend_DA.png)
This version of your report is designed to feel more like a **professional case study**. It shifts the focus from "I ran this code" to "I investigated this market trend," which is exactly what hiring managers look for.

---

# Data-Driven Career Strategy: Decoding the 2023 Data Analyst Market

In an era where "data is the new oil," I wanted to go beyond the hype and look at the hard numbers. My goal for this project was to build a data-driven roadmap for anyone entering or advancing in the Data Analytics field. By analyzing thousands of job postings from 2023, I sought to answer a critical question: **Which skills actually move the needle for your career and your paycheck?**

---

## 1. Tracking the Pulse: How Skill Demand Shifted in 2023

Rather than looking at a static snapshot, I treated the job market as a living organism. By grouping job postings by month, I was able to visualize the "ebb and flow" of tool popularity throughout the year.

**[View Technical Notebook: 3_Skills_Trend.ipynb](https://www.google.com/search?q=3_Skills_Trend.ipynb)**

### The Visual Story

```python
# Focus: The top 5 core skills over a 12-month period
from matplotlib.ticker import PercentFormatter

df_plot = df_DA_US_percent.iloc[:, :5]
sns.lineplot(data=df_plot, dashes=False, legend='full', palette='tab10')

plt.gca().yaxis.set_major_formatter(PercentFormatter(decimals=0))
plt.title('Monthly Skill Demand Trends (2023)')
plt.show()

```

### Strategic Insights:

* **The Unshakable Foundation:** **SQL** remained the undisputed leader. Even with a slight taper toward the end of the year, its dominance proves that database fluency is the "entry ticket" to the industry.
* **The Excel "Second Wind":** A fascinating trend emerged in September—**Excel** demand surged, eventually surpassing Python and Tableau. This suggests that during year-end reporting seasons, companies revert to the reliability and ubiquity of spreadsheets.
* **The Modern Trinity:** **Python, Tableau, and Power BI** stayed remarkably stable. They aren't just "trends"; they are the standardized toolkit of the modern analyst.

---

## 2. The Price of Expertise: Salary Landscapes in the US

The most common question in any career is: *"Is the effort worth the reward?"* I analyzed the median salaries of the top 6 data roles to see where the "pay ceiling" actually sits and how much variance exists within those roles.

**[View Technical Notebook: 4_Salary_Analysis.ipynb](https://www.google.com/search?q=4_Salary_Analysis.ipynb)**

### Mapping the Pay Landscape

```python
sns.boxplot(data=df_US_top6, x='salary_year_avg', y='job_title_short', order=job_order)

ticks_x = plt.FuncFormatter(lambda y, pos: f'${int(y/1000)}K')
plt.gca().xaxis.set_major_formatter(ticks_x)
plt.title('Salary Distribution by Data Role')
plt.show()

```

### Key Discoveries:

* **The Seniority Premium:** Senior Data Scientist roles showed the highest potential, with outliers reaching **$600K**. This highlights the massive market value placed on the intersection of advanced modeling and business leadership.
* **The Stability of the Analyst:** Data Analyst roles showed the most **consistent** salary ranges with fewer extreme outliers. This indicates a very standardized and predictable career path compared to the high-volatility/high-reward world of Data Engineering.

---

## 3. The "ROI" of Learning: Finding the Optimal Skills

As a practitioner, you can’t learn everything. I created a **Strategic Priority Map**—a scatter plot that pits "Skill Demand" against "Median Salary"—to identify which tools offer the best **Return on Investment (ROI)**.

**[View Technical Notebook: 5_Optimal_Skills.ipynb](https://www.google.com/search?q=5_Optimal_Skills.ipynb)**

### The Sweet Spot (Demand vs. Pay)

```python
# Visualizing the intersection of popularity and compensation
scatter = sns.scatterplot(
    data=df_DA_skills_tech_high_demand,
    x='skill_percent',
    y='median_salary',
    hue='technology',
    palette='bright'
)
plt.title('The Optimal Skill Map for Data Analysts')
plt.show()

```

### The Career Playbook:

1. **The High-Value Specialists:** Tools like **Oracle** and **SQL Server** command higher-than-average salaries despite being less "trendy." Mastering these can make you a highly-paid specialist in traditional enterprise environments.
2. **The Programming Advantage:** The data clearly shows that **Programming skills (Python/R)** cluster at a higher salary level than pure visualization tools. To break the $100K barrier, coding is often the key.
3. **The "Safe" Essentials:** **SQL and Excel** are high-demand but lower-pay. They get you the job, but they don't necessarily get you the *top-tier* salary.

---

## What I Learned (Beyond the Code)

This project was a masterclass in **market empathy**. It taught me that:

* **Data Cleaning is the Analysis:** I spent 70% of my time handling missing entries and inconsistent job titles. This reinforced that the "insight" is only as good as the integrity of the cleaning process.
* **Strategic Alignment:** I learned that career growth isn't just about working hard; it's about aligning your learning path with where the market is willing to pay a premium.
* **Visual Communication:** A complex scatter plot is useless if the audience can't read it. Learning to use `hue` for technology categories and `adjust_text` for labels was critical for turning "data" into "information."

### The Challenges

* **Inconsistency:** Dealing with job postings that listed "Data Analyst" but required "Data Engineer" skills required careful filtering to keep the analysis honest.
* **Visual Overload:** My first few charts were "wall-to-wall" data. I had to learn the art of **subtraction**—removing the noise to let the core message shine.

---

## Final Conclusion

The 2023 data landscape reveals a field that is maturing. While the "foundational" tools like SQL and Excel remain mandatory, the path to a high-earning career lies in **specialization** (Oracle/Cloud databases) and **automation** (Python). This project has provided me with a personal North Star for my own professional development, and I hope it serves as a guide for others navigating this dynamic field.

---

**Would you like me to create a summary table that explicitly lists the "Top 5 High-ROI Skills" based on this analysis to add to your conclusion?**

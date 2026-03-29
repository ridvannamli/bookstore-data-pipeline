# 📚 Global Book Store - Data Analysis Pipeline

This repository contains an end-to-end data analysis workflow starting from a **PostgreSQL** database and ending with **Python-based visualizations**. It is designed to demonstrate how to handle relational data and extract meaningful insights.

## 🎯 Project Overview
The goal of this project is to manage a bookstore's inventory data and analyze the pricing trends across different genres using a modern data stack.

## 🛠️ Tech Stack
- **Database:** PostgreSQL (Relational Database Management)
- **Programming:** Python 3.14
- **Libraries:** - `Pandas`: For data manipulation and analysis.
  - `Psycopg2`: For database connectivity.
  - `Seaborn` & `Matplotlib`: For data visualization.

## 📂 Project Structure
- `analysis.py`: Main Python script for ETL and analysis.
- `init_db.sql`: SQL script to initialize the database schema and sample data.
- `price_analysis.png`: Generated chart showing price distribution.

## 🚀 Key Features
- **SQL Joins:** Combined `Books` and `Authors` tables to create a unified dataset.
- **EDA (Exploratory Data Analysis):** Calculated summary statistics like mean price and genre counts.
- **Visualization:** Created a bar chart to compare pricing strategies between genres.

## 📈 Visual Insight
The analysis reveals how different book categories are priced within the inventory, helping to identify high-value segments.



## 🛠️ How to Use
1. **Setup Database:** Run the SQL commands in your PostgreSQL environment to create the tables.
2. **Environment:** Ensure your virtual environment is active (`my_data_env`).
3. **Configure:** Update the database credentials in `analysis.py`.
4. **Run:** Execute `python analysis.py` to see the results.

---
*Created as part of my Data Science & AI learning journey.*

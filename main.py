import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# -----------------------------
# STEP 1: LOAD DATA
# -----------------------------
df = pd.read_csv("data/sales.csv")

# -----------------------------
# STEP 2: CONNECT TO DATABASE
# -----------------------------
conn = sqlite3.connect("sales.db")

# -----------------------------
# STEP 3: CREATE TABLE
# -----------------------------
df.to_sql("sales", conn, if_exists="replace", index=False)

print("✅ Data loaded into SQLite database\n")

# -----------------------------
# STEP 4: RUN SQL QUERIES
# -----------------------------

# 1. Total Sales
query1 = "SELECT SUM(total_bill) AS total_sales FROM sales"
print("📊 Total Sales:")
print(pd.read_sql(query1, conn), "\n")

# 2. Revenue by Day
query2 = """
SELECT day, SUM(total_bill) AS revenue
FROM sales
GROUP BY day
ORDER BY revenue DESC
"""
print("📈 Revenue by Day:")
print(pd.read_sql(query2, conn), "\n")

# 3. Profit by Day
query3 = """
SELECT day, SUM(tip) AS profit
FROM sales
GROUP BY day
"""
print("💰 Profit by Day:")
print(pd.read_sql(query3, conn), "\n")

# 4. Average Spend by Gender
query4 = """
SELECT sex, AVG(total_bill) AS avg_spend
FROM sales
GROUP BY sex
"""
print("👥 Avg Spend by Gender:")
print(pd.read_sql(query4, conn), "\n")

# 5. Running Total (Window Function)
query5 = """
SELECT day,
       SUM(total_bill) AS daily_sales,
       SUM(SUM(total_bill)) OVER (ORDER BY day) AS running_total
FROM sales
GROUP BY day
"""
print("📊 Running Total:")
print(pd.read_sql(query5, conn), "\n")

# 6. Profit Margin
query6 = """
SELECT day,
       SUM(tip) / SUM(total_bill) AS profit_margin
FROM sales
GROUP BY day
"""
print("📉 Profit Margin:")
print(pd.read_sql(query6, conn), "\n")

# 7. Customer Segmentation
query7 = """
SELECT 
    CASE 
        WHEN total_bill > 30 THEN 'High Value'
        ELSE 'Low Value'
    END AS customer_type,
    COUNT(*) AS total_customers
FROM sales
GROUP BY customer_type
"""
print("🎯 Customer Segmentation:")
print(pd.read_sql(query7, conn), "\n")

# -----------------------------
# STEP 5: VISUALIZATION
# -----------------------------

# Revenue by Day
df.groupby('day')['total_bill'].sum().plot(kind='bar')
plt.title("Revenue by Day")
plt.xlabel("Day")
plt.ylabel("Revenue")
plt.show()

# Profit Trend
df.groupby('day')['tip'].sum().plot(kind='line')
plt.title("Profit Trend")
plt.xlabel("Day")
plt.ylabel("Profit")
plt.show()

# -----------------------------
# STEP 6: KPI METRICS
# -----------------------------
print("📌 KPI METRICS:")
print("Total Sales:", df['total_bill'].sum())
print("Total Profit:", df['tip'].sum())
print("Average Order Value:", df['total_bill'].mean())

# -----------------------------
# CLOSE CONNECTION
# -----------------------------
conn.close()
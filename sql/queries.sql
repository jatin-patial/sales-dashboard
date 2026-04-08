-- 1. Total Sales
SELECT SUM(total_bill) AS total_sales FROM sales;

-- 2. Revenue by Day
SELECT day, SUM(total_bill) AS revenue
FROM sales
GROUP BY day
ORDER BY revenue DESC;

-- 3. Profit by Day
SELECT day, SUM(tip) AS profit
FROM sales
GROUP BY day;

-- 4. Average Spend by Gender
SELECT sex, AVG(total_bill) AS avg_spend
FROM sales
GROUP BY sex;

-- 5. Running Total (Window Function)
SELECT day,
       SUM(total_bill) AS daily_sales,
       SUM(SUM(total_bill)) OVER (ORDER BY day) AS running_total
FROM sales
GROUP BY day;

-- 6. Profit Margin
SELECT day,
       SUM(tip) / SUM(total_bill) AS profit_margin
FROM sales
GROUP BY day;

-- 7. Customer Segmentation
SELECT 
    CASE 
        WHEN total_bill > 30 THEN 'High Value'
        ELSE 'Low Value'
    END AS customer_type,
    COUNT(*) AS total_customers
FROM sales
GROUP BY customer_type;
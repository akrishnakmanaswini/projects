-- Key Business Queries

-- 1. Top 10 Customers by Revenue
SELECT 
    c.name, 
    SUM(s.total_amount) as total_revenue
FROM sales_orders s
JOIN customers c ON s.customer_id = c.customer_id
GROUP BY c.name
ORDER BY total_revenue DESC
LIMIT 10;

-- 2. Monthly Revenue Trend
SELECT 
    DATE_TRUNC('month', date) as month,
    SUM(total_amount) as revenue
FROM sales_orders
GROUP BY 1
ORDER BY 1;

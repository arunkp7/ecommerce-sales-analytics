import pandas as pd
from sqlalchemy import create_engine
import warnings
warnings.filterwarnings('ignore')

# ── PUT YOUR POSTGRESQL PASSWORD HERE ──
PASSWORD = "your_password_here"  # Replace with your PostgreSQL password
# ───────────────────────────────────────

engine = create_engine(
    f'postgresql://postgres:{PASSWORD}@localhost:5432/ecommerce_db'
)

print("Connecting to database and running analysis...\n")

# ─────────────────────────────────────────
# 1. MONTHLY SALES TREND
# ─────────────────────────────────────────
monthly_sales = pd.read_sql("""
    SELECT
        TO_CHAR(o.order_date, 'YYYY-MM')         AS month,
        COUNT(DISTINCT o.order_id)                AS total_orders,
        ROUND(SUM(oi.line_total)::NUMERIC, 2)     AS total_revenue,
        ROUND(AVG(oi.line_total)::NUMERIC, 2)     AS avg_order_value
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'Delivered'
    GROUP BY TO_CHAR(o.order_date, 'YYYY-MM')
    ORDER BY month
""", engine)

print(f"✓ Monthly sales trend: {len(monthly_sales)} months")

# ─────────────────────────────────────────
# 2. CATEGORY PERFORMANCE
# ─────────────────────────────────────────
category_performance = pd.read_sql("""
    SELECT
        p.category,
        COUNT(DISTINCT o.order_id)                        AS total_orders,
        SUM(oi.quantity)                                  AS units_sold,
        ROUND(SUM(oi.line_total)::NUMERIC, 2)             AS total_revenue,
        ROUND(SUM(oi.line_total - (p.cost * oi.quantity))::NUMERIC, 2) AS total_profit,
        ROUND(AVG(p.profit_margin_pct)::NUMERIC, 1)       AS avg_margin_pct
    FROM order_items oi
    JOIN products p   ON oi.product_id = p.product_id
    JOIN orders o     ON oi.order_id   = o.order_id
    WHERE o.status = 'Delivered'
    GROUP BY p.category
    ORDER BY total_revenue DESC
""", engine)

print(f"✓ Category performance: {len(category_performance)} categories")

# ─────────────────────────────────────────
# 3. TOP 10 PRODUCTS
# ─────────────────────────────────────────
top_products = pd.read_sql("""
    SELECT
        p.product_name,
        p.category,
        SUM(oi.quantity)                                   AS units_sold,
        ROUND(SUM(oi.line_total)::NUMERIC, 2)              AS total_revenue,
        ROUND(SUM(oi.line_total - (p.cost * oi.quantity))::NUMERIC, 2) AS total_profit,
        ROUND(AVG(oi.discount_pct)::NUMERIC, 1)            AS avg_discount_pct
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    JOIN orders o   ON oi.order_id   = o.order_id
    WHERE o.status = 'Delivered'
    GROUP BY p.product_name, p.category
    ORDER BY total_revenue DESC
    LIMIT 10
""", engine)

print(f"✓ Top 10 products")

# ─────────────────────────────────────────
# 4. CUSTOMER SEGMENT ANALYSIS
# ─────────────────────────────────────────
customer_segments = pd.read_sql("""
    SELECT
        c.segment,
        COUNT(DISTINCT c.customer_id)                  AS total_customers,
        COUNT(DISTINCT o.order_id)                     AS total_orders,
        ROUND(SUM(oi.line_total)::NUMERIC, 2)          AS total_revenue,
        ROUND(AVG(oi.line_total)::NUMERIC, 2)          AS avg_order_value,
        ROUND(SUM(oi.line_total)::NUMERIC / 
              NULLIF(COUNT(DISTINCT c.customer_id), 0), 2) AS revenue_per_customer
    FROM customers c
    JOIN orders o     ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id  = oi.order_id
    WHERE o.status = 'Delivered'
    GROUP BY c.segment
    ORDER BY total_revenue DESC
""", engine)

print(f"✓ Customer segment analysis: {len(customer_segments)} segments")

# ─────────────────────────────────────────
# 5. TOP 10 CUSTOMERS
# ─────────────────────────────────────────
top_customers = pd.read_sql("""
    SELECT
        c.customer_id,
        c.name,
        c.city,
        c.segment,
        COUNT(DISTINCT o.order_id)             AS total_orders,
        ROUND(SUM(oi.line_total)::NUMERIC, 2)  AS total_spent
    FROM customers c
    JOIN orders o      ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id   = oi.order_id
    WHERE o.status = 'Delivered'
    GROUP BY c.customer_id, c.name, c.city, c.segment
    ORDER BY total_spent DESC
    LIMIT 10
""", engine)

print(f"✓ Top 10 customers")

# ─────────────────────────────────────────
# 6. PAYMENT METHOD ANALYSIS
# ─────────────────────────────────────────
payment_analysis = pd.read_sql("""
    SELECT
        payment_method,
        COUNT(*)                                   AS total_orders,
        ROUND(COUNT(*) * 100.0 / SUM(COUNT(*))
              OVER(), 1)                           AS order_share_pct
    FROM orders
    GROUP BY payment_method
    ORDER BY total_orders DESC
""", engine)

print(f"✓ Payment method analysis: {len(payment_analysis)} methods")

# ─────────────────────────────────────────
# 7. ORDER STATUS BREAKDOWN
# ─────────────────────────────────────────
order_status = pd.read_sql("""
    SELECT
        status,
        COUNT(*)                                   AS total_orders,
        ROUND(COUNT(*) * 100.0 / SUM(COUNT(*))
              OVER(), 1)                           AS percentage
    FROM orders
    GROUP BY status
    ORDER BY total_orders DESC
""", engine)

print(f"✓ Order status breakdown")

# ─────────────────────────────────────────
# 8. CITY-WISE REVENUE
# ─────────────────────────────────────────
city_revenue = pd.read_sql("""
    SELECT
        o.shipping_city                            AS city,
        COUNT(DISTINCT o.order_id)                 AS total_orders,
        ROUND(SUM(oi.line_total)::NUMERIC, 2)      AS total_revenue,
        ROUND(AVG(oi.line_total)::NUMERIC, 2)      AS avg_order_value
    FROM orders o
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.status = 'Delivered'
    GROUP BY o.shipping_city
    ORDER BY total_revenue DESC
""", engine)

print(f"✓ City-wise revenue: {len(city_revenue)} cities")

# ─────────────────────────────────────────
# 9. DELIVERY PERFORMANCE
# ─────────────────────────────────────────
delivery_performance = pd.read_sql("""
    SELECT
        CASE
            WHEN delivery_days <= 3  THEN '1-3 days (Fast)'
            WHEN delivery_days <= 6  THEN '4-6 days (Normal)'
            WHEN delivery_days <= 10 THEN '7-10 days (Slow)'
        END                                        AS delivery_speed,
        COUNT(*)                                   AS total_orders,
        ROUND(COUNT(*) * 100.0 / SUM(COUNT(*))
              OVER(), 1)                           AS percentage
    FROM orders
    WHERE status = 'Delivered'
    GROUP BY delivery_speed
    ORDER BY total_orders DESC
""", engine)

print(f"✓ Delivery performance")

# ─────────────────────────────────────────
# EXPORT ALL TO EXCEL
# ─────────────────────────────────────────
output_path = 'data/ecommerce_analysis.xlsx'

with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
    monthly_sales.to_excel(writer,        sheet_name='Monthly Sales',      index=False)
    category_performance.to_excel(writer, sheet_name='Category Performance',index=False)
    top_products.to_excel(writer,         sheet_name='Top Products',        index=False)
    customer_segments.to_excel(writer,    sheet_name='Customer Segments',   index=False)
    top_customers.to_excel(writer,        sheet_name='Top Customers',       index=False)
    payment_analysis.to_excel(writer,     sheet_name='Payment Methods',     index=False)
    order_status.to_excel(writer,         sheet_name='Order Status',        index=False)
    city_revenue.to_excel(writer,         sheet_name='City Revenue',        index=False)
    delivery_performance.to_excel(writer, sheet_name='Delivery Performance',index=False)

print(f"\n✓ Excel report saved → {output_path}")
print("  9 sheets exported, ready for Power BI!")
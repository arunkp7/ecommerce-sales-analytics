# E-Commerce Sales Analytics Dashboard

An end-to-end data analytics project analyzing sales, customers, products,
and profitability for a simulated e-commerce business.

## Dashboard Preview
![Dashboard Preview](dashboard_preview.png)

## Tech Stack
- **Python** — Data generation & analysis (Pandas, Faker, SQLAlchemy)
- **PostgreSQL** — Relational database design and SQL querying
- **Power BI** — Interactive 5-page dashboard
- **Excel** — Exported analytical reports

## Project Structure
ecommerce-analytics/
├── data/                        # Generated CSV and Excel files
├── sql/
│   ├── 01_create_tables.sql     # Database schema
│   ├── 02_load_data.sql         # Data loading script
│   ├── 03_verify.sql            # Verification queries
│   └── 04_indexes.sql           # Performance indexes
├── python/
│   ├── load_to_postgres.py      # Load CSVs to PostgreSQL
│   └── analysis.py              # Business metrics analysis
├── generate_data.py             # Synthetic data generation
└── Ecommerce_Analytics_Dashboard.pbix  # Power BI dashboard

## Dataset Overview
| Table | Rows | Description |
|---|---|---|
| Customers | 1,000 | Demographics, city, segment |
| Products | 200 | 6 categories, price, cost, margin |
| Orders | 5,000 | 2 years of transactions |
| Order Items | 6,500+ | Line-level purchase details |

## Key Business Insights
- Total Revenue: ₹9.45 Crore from delivered orders
- UPI is the dominant payment method (35% share)
- Premium segment customers generate 2x revenue per customer vs Regular
- Electronics and Clothing are the top revenue-generating categories

## Dashboard Pages
1. **Executive Summary** — KPI cards, revenue by category, order status
2. **Sales Trends** — Monthly revenue, orders, avg order value
3. **Product Performance** — Category profit, top 10 products, margins
4. **Customer Analysis** — Segments, top customers, city revenue
5. **Operations** — Payment methods, delivery speed breakdown

## How to Run
1. Install dependencies:
```bash
   pip install pandas faker sqlalchemy psycopg2-binary openpyxl
```
2. Generate data:
```bash
   python generate_data.py
```
3. Create PostgreSQL database `ecommerce_db` and run `sql/01_create_tables.sql`
4. Load data:
```bash
   python python/load_to_postgres.py
```
5. Run analysis:
```bash
   python python/analysis.py
```
6. Open `Ecommerce_Analytics_Dashboard.pbix` in Power BI Desktop
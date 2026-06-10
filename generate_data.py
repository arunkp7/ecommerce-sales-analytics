import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

fake = Faker('en_IN')  # Indian locale since you're in Gurugram
random.seed(42)
np.random.seed(42)

os.makedirs('data', exist_ok=True)

# ─────────────────────────────────────────
# 1. CUSTOMERS TABLE
# ─────────────────────────────────────────
CITIES = ['Mumbai', 'Delhi', 'Bengaluru', 'Hyderabad', 'Chennai',
          'Kolkata', 'Pune', 'Ahmedabad', 'Jaipur', 'Surat']
SEGMENTS = ['New', 'Regular', 'Premium', 'Churned']
SEG_WEIGHTS = [0.30, 0.40, 0.20, 0.10]

customers = []
for i in range(1, 1001):
    customers.append({
        'customer_id': f'CUST{i:04d}',
        'name': fake.name(),
        'email': fake.email(),
        'city': random.choice(CITIES),
        'age': random.randint(18, 65),
        'gender': random.choice(['Male', 'Female']),
        'segment': random.choices(SEGMENTS, SEG_WEIGHTS)[0],
        'registration_date': fake.date_between(
            start_date=datetime(2022, 1, 1),
            end_date=datetime(2023, 6, 30)
        )
    })

df_customers = pd.DataFrame(customers)
df_customers.to_csv('data/customers.csv', index=False)
print(f"✓ Customers: {len(df_customers)} rows")

# ─────────────────────────────────────────
# 2. PRODUCTS TABLE
# ─────────────────────────────────────────
CATEGORIES = {
    'Electronics':   {'count': 40, 'price_range': (500, 80000),  'cost_margin': 0.60},
    'Clothing':      {'count': 50, 'price_range': (299, 5000),   'cost_margin': 0.45},
    'Home & Kitchen':{'count': 35, 'price_range': (199, 15000),  'cost_margin': 0.50},
    'Books':         {'count': 30, 'price_range': (99, 1500),    'cost_margin': 0.35},
    'Sports':        {'count': 25, 'price_range': (299, 20000),  'cost_margin': 0.55},
    'Beauty':        {'count': 20, 'price_range': (149, 3000),   'cost_margin': 0.65},
}

PRODUCT_NAMES = {
    'Electronics':    ['Laptop', 'Smartphone', 'Headphones', 'Smartwatch', 'Tablet',
                       'Charger', 'Speaker', 'Camera', 'LED TV', 'Gaming Console'],
    'Clothing':       ['T-Shirt', 'Jeans', 'Saree', 'Kurta', 'Jacket',
                       'Sneakers', 'Formal Shirt', 'Leggings', 'Hoodie', 'Ethnic Wear'],
    'Home & Kitchen': ['Pressure Cooker', 'Mixer Grinder', 'Air Purifier', 'Bedsheet Set',
                       'Sofa Cover', 'Dinner Set', 'Water Bottle', 'Storage Box'],
    'Books':          ['Self-Help Book', 'Fiction Novel', 'Textbook', 'Comic Book',
                       'Cookbook', 'Biography', 'Children Book', 'Management Book'],
    'Sports':         ['Yoga Mat', 'Cricket Bat', 'Badminton Racket', 'Dumbbell Set',
                       'Running Shoes', 'Cycle Helmet', 'Football', 'Skipping Rope'],
    'Beauty':         ['Moisturizer', 'Sunscreen', 'Lipstick', 'Foundation',
                       'Hair Oil', 'Face Wash', 'Perfume', 'Eye Shadow'],
}

products = []
pid = 1
for cat, cfg in CATEGORIES.items():
    names = PRODUCT_NAMES[cat]
    for i in range(cfg['count']):
        base_price = random.uniform(*cfg['price_range'])
        cost = base_price * cfg['cost_margin']
        products.append({
            'product_id': f'PROD{pid:04d}',
            'product_name': f"{random.choice(names)} {random.choice(['Pro','Plus','Lite','Max','Mini','']).strip()} {random.choice(['v1','v2','','',''])}".strip(),
            'category': cat,
            'price': round(base_price, 2),
            'cost': round(cost, 2),
            'profit_margin_pct': round((base_price - cost) / base_price * 100, 1),
            'stock_quantity': random.randint(0, 500),
            'rating': round(random.uniform(2.5, 5.0), 1),
        })
        pid += 1

df_products = pd.DataFrame(products)
df_products.to_csv('data/products.csv', index=False)
print(f"✓ Products: {len(df_products)} rows")

# ─────────────────────────────────────────
# 3. ORDERS TABLE
# ─────────────────────────────────────────
PAYMENT_METHODS = ['UPI', 'Credit Card', 'Debit Card', 'Net Banking', 'COD', 'EMI']
PAY_WEIGHTS =     [0.35,  0.20,         0.15,         0.10,          0.15,  0.05]
STATUSES = ['Delivered', 'Delivered', 'Delivered', 'Returned', 'Cancelled', 'Processing']
# Delivered is weighted higher to simulate realistic data

orders = []
for i in range(1, 5001):
    order_date = fake.date_between(
        start_date=datetime(2023, 1, 1),
        end_date=datetime(2024, 12, 31)
    )
    cust = random.choice(df_customers['customer_id'].tolist())
    status = random.choice(STATUSES)

    delivery_days = None
    if status == 'Delivered':
        delivery_days = random.randint(1, 10)

    orders.append({
        'order_id': f'ORD{i:05d}',
        'customer_id': cust,
        'order_date': order_date,
        'delivery_days': delivery_days,
        'payment_method': random.choices(PAYMENT_METHODS, PAY_WEIGHTS)[0],
        'status': status,
        'shipping_city': random.choice(CITIES),
    })

df_orders = pd.DataFrame(orders)
df_orders.to_csv('data/orders.csv', index=False)
print(f"✓ Orders: {len(df_orders)} rows")

# ─────────────────────────────────────────
# 4. ORDER ITEMS TABLE
# ─────────────────────────────────────────
order_items = []
item_id = 1
for _, order in df_orders.iterrows():
    num_items = random.choices([1, 2, 3, 4], weights=[0.55, 0.25, 0.15, 0.05])[0]
    chosen_products = df_products.sample(num_items)

    for _, prod in chosen_products.iterrows():
        qty = random.randint(1, 3)
        discount_pct = random.choices([0, 5, 10, 15, 20, 25],
                                       weights=[0.40, 0.15, 0.20, 0.10, 0.10, 0.05])[0]
        unit_price = prod['price']
        discounted_price = round(unit_price * (1 - discount_pct / 100), 2)
        total = round(discounted_price * qty, 2)

        order_items.append({
            'item_id': f'ITEM{item_id:06d}',
            'order_id': order['order_id'],
            'product_id': prod['product_id'],
            'quantity': qty,
            'unit_price': unit_price,
            'discount_pct': discount_pct,
            'final_price': discounted_price,
            'line_total': total,
        })
        item_id += 1

df_items = pd.DataFrame(order_items)
df_items.to_csv('data/order_items.csv', index=False)
print(f"✓ Order items: {len(df_items)} rows")

# ─────────────────────────────────────────
# 5. ALSO SAVE AS EXCEL (for Power BI option)
# ─────────────────────────────────────────
with pd.ExcelWriter('data/ecommerce_data.xlsx', engine='openpyxl') as writer:
    df_customers.to_excel(writer, sheet_name='Customers', index=False)
    df_products.to_excel(writer, sheet_name='Products', index=False)
    df_orders.to_excel(writer, sheet_name='Orders', index=False)
    df_items.to_excel(writer, sheet_name='OrderItems', index=False)

print("\n✓ All done! Files saved in /data folder:")
print("  - customers.csv")
print("  - products.csv")
print("  - orders.csv")
print("  - order_items.csv")
print("  - ecommerce_data.xlsx  (all sheets combined)")
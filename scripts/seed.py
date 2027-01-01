from sqlalchemy import create_engine, text
from app.config import DATABASE_URL

SCHEMA_SQL = """
DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS customers CASCADE;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name        TEXT NOT NULL,
    city        TEXT NOT NULL,
    segment     TEXT NOT NULL,
    join_date   DATE NOT NULL
);

CREATE TABLE products (
    product_id INT PRIMARY KEY,
    name       TEXT NOT NULL,
    category   TEXT NOT NULL,
    price      NUMERIC(10, 2) NOT NULL
);

CREATE TABLE orders (
    order_id    INT PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers(customer_id),
    order_date  DATE NOT NULL,
    ship_city   TEXT NOT NULL,
    status      TEXT NOT NULL
);

CREATE TABLE order_items (
    item_id    INT PRIMARY KEY,
    order_id   INT NOT NULL REFERENCES orders(order_id),
    product_id INT NOT NULL REFERENCES products(product_id),
    quantity   INT NOT NULL,
    unit_price NUMERIC(10, 2) NOT NULL
);
"""

SEED_SQL = """
INSERT INTO customers (customer_id, name, city, segment, join_date) VALUES
(1,  'Aarav Sharma',     'Bengaluru', 'Enterprise', '2024-01-12'),
(2,  'Diya Banerjee',    'Kolkata',   'SMB',        '2024-03-04'),
(3,  'Rohan Verma',      'Delhi',     'Retail',     '2024-04-19'),
(4,  'Meera Nair',       'Mumbai',    'Enterprise', '2024-05-22'),
(5,  'Kabir Patel',      'Ahmedabad', 'SMB',        '2024-07-08'),
(6,  'Ananya Gupta',     'Pune',      'Retail',     '2024-08-15'),
(7,  'Vikram Rao',       'Hyderabad', 'Enterprise', '2024-09-29'),
(8,  'Sneha Joshi',      'Jaipur',    'Retail',     '2024-11-11'),
(9,  'Arjun Mehta',      'Mumbai',    'SMB',        '2025-01-05'),
(10, 'Pooja Iyer',       'Bengaluru', 'Retail',     '2025-02-18'),
(11, 'Siddharth Roy',    'Kolkata',   'SMB',        '2025-04-02'),
(12, 'Neha Kapoor',      'Delhi',     'Retail',     '2025-06-14');

INSERT INTO products (product_id, name, category, price) VALUES
(101, 'AeroBook 14 Laptop',      'Laptops',     62000.00),
(102, 'ProDev 16 Workstation',   'Laptops',     95000.00),
(103, 'SoundPulse ANC Headset',  'Audio',        8500.00),
(104, 'BassDrop Earbuds',        'Audio',        3200.00),
(105, 'ClearView 27 4K Monitor', 'Monitors',    28000.00),
(106, 'WideDeck 34 Ultrawide',   'Monitors',    46000.00),
(107, 'MechKey TKL Keyboard',    'Accessories',  4500.00),
(108, 'ErgoGlide Wireless Mouse','Accessories',  1800.00),
(109, 'USB-C 10-in-1 Dock',      'Accessories',  3900.00),
(110, 'StudioMic USB Condenser', 'Audio',        6400.00);

INSERT INTO orders (order_id, customer_id, order_date, ship_city, status) VALUES
(1001, 1,  '2025-01-10', 'Bengaluru', 'Delivered'),
(1002, 2,  '2025-01-18', 'Kolkata',   'Delivered'),
(1003, 3,  '2025-02-02', 'Delhi',     'Cancelled'),
(1004, 4,  '2025-02-14', 'Mumbai',    'Delivered'),
(1005, 1,  '2025-03-01', 'Bengaluru', 'Delivered'),
(1006, 5,  '2025-03-19', 'Ahmedabad', 'Delivered'),
(1007, 3,  '2025-04-05', 'Delhi',     'Cancelled'),
(1008, 6,  '2025-04-22', 'Pune',      'Delivered'),
(1009, 7,  '2025-05-08', 'Hyderabad', 'Delivered'),
(1010, 2,  '2025-05-25', 'Kolkata',   'Shipped'),
(1011, 8,  '2025-06-11', 'Jaipur',    'Cancelled'),
(1012, 4,  '2025-07-03', 'Mumbai',    'Delivered'),
(1013, 9,  '2025-07-20', 'Mumbai',    'Processing'),
(1014, 1,  '2025-08-09', 'Bengaluru', 'Delivered'),
(1015, 3,  '2025-08-28', 'Delhi',     'Delivered'),
(1016, 10, '2025-09-14', 'Bengaluru', 'Delivered'),
(1017, 5,  '2025-10-02', 'Ahmedabad', 'Cancelled'),
(1018, 7,  '2025-10-21', 'Hyderabad', 'Delivered'),
(1019, 4,  '2025-11-08', 'Mumbai',    'Shipped'),
(1020, 6,  '2025-11-26', 'Pune',      'Delivered');

INSERT INTO order_items (item_id, order_id, product_id, quantity, unit_price) VALUES
(1,  1001, 101, 1, 62000.00),
(2,  1001, 107, 1,  4500.00),
(3,  1002, 103, 2,  8500.00),
(4,  1002, 108, 2,  1800.00),
(5,  1003, 104, 1,  3200.00),
(6,  1004, 102, 1, 95000.00),
(7,  1004, 105, 1, 28000.00),
(8,  1005, 106, 1, 46000.00),
(9,  1005, 109, 2,  3900.00),
(10, 1006, 105, 1, 28000.00),
(11, 1007, 101, 1, 62000.00),
(12, 1008, 103, 1,  8500.00),
(13, 1008, 110, 1,  6400.00),
(14, 1009, 102, 1, 95000.00),
(15, 1009, 107, 2,  4500.00),
(16, 1010, 109, 1,  3900.00),
(17, 1011, 104, 2,  3200.00),
(18, 1012, 106, 1, 46000.00),
(19, 1013, 108, 3,  1800.00),
(20, 1014, 103, 1,  8500.00),
(21, 1014, 110, 1,  6400.00),
(22, 1015, 107, 1,  4500.00),
(23, 1016, 105, 1, 28000.00),
(24, 1017, 109, 1,  3900.00),
(25, 1018, 101, 1, 62000.00),
(26, 1019, 104, 2,  3200.00),
(27, 1020, 108, 1,  1800.00);
"""


def seed() -> None:
    engine = create_engine(DATABASE_URL)
    with engine.begin() as conn:
        conn.execute(text(SCHEMA_SQL))
        conn.execute(text(SEED_SQL))
        for table in ("customers", "products", "orders", "order_items"):
            count = conn.execute(
                text(f"SELECT COUNT(*) FROM {table}")).scalar()
            print(f"{table}: {count} rows")


if __name__ == "__main__":
    seed()

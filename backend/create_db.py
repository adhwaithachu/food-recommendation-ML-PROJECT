import sqlite3

conn = sqlite3.connect("food.db")
cursor = conn.cursor()

# Create table with all nutrition columns
cursor.execute("""
CREATE TABLE IF NOT EXISTS foods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    category TEXT,
    calories INTEGER,
    fat REAL,
    protein REAL,
    carbs REAL
)
""")

# Full food list
foods = [
    # Fruits
    ("Apple", "fruits", 52, 0.2, 0.3, 14),
    ("Banana", "fruits", 96, 0.3, 1.3, 27),
    ("Orange", "fruits", 47, 0.1, 0.9, 12),
    ("Mango", "fruits", 60, 0.4, 0.8, 15),

    # Vegetables
    ("Carrot", "vegetables", 41, 0.2, 0.9, 10),
    ("Spinach", "vegetables", 23, 0.4, 2.9, 3.6),
    ("Broccoli", "vegetables", 34, 0.3, 2.8, 7),

    # Low Calorie Foods
    ("Salad", "low_calorie", 20, 0.1, 1, 3),
    ("Oats", "low_calorie", 68, 1.4, 2.4, 12),

    # High Calorie / High Fat
    ("Burger", "high_fat", 295, 12.0, 17, 30),
    ("Pizza", "high_fat", 266, 10.0, 12, 33),

    # Protein-rich foods
    ("Chicken Breast", "protein", 165, 3.6, 31, 0),
    ("Egg", "protein", 155, 11, 13, 1.1),
    ("Paneer", "protein", 265, 20, 18, 6),

    # Carbs
    ("Rice", "carbs", 130, 0.3, 2.7, 28),
    ("Bread", "carbs", 265, 3.2, 9, 49),
    ("Pasta", "carbs", 131, 1.1, 5, 25),

    # Junk / Processed
    ("Chips", "junk", 536, 34, 7, 53),
    ("Cake", "junk", 450, 15, 5, 70),

    # Beverages
    ("Tea", "beverages", 30, 0, 0, 6),
    ("Coffee", "beverages", 40, 1, 0, 7),
    ("Milk", "beverages", 60, 3, 3, 5),
    ("Orange Juice", "beverages", 45, 0.2, 0.7, 11),
    ("Smoothie", "beverages", 120, 1.5, 2, 25),

    # Breakfast
    ("Pancake", "breakfast", 227, 6, 6, 33),
    ("Omelette", "breakfast", 154, 11, 10, 1),
    ("Poha", "breakfast", 200, 5, 5, 35),

    # Meals
    ("Dal", "meals", 120, 1.5, 9, 20),
    ("Curry", "meals", 180, 8, 6, 15),
    ("Roti", "meals", 75, 0.3, 3, 15)
]

# Insert without duplicates
for food in foods:
    try:
        cursor.execute(
            "INSERT INTO foods (name, category, calories, fat, protein, carbs) VALUES (?, ?, ?, ?, ?, ?)",
            food
        )
    except sqlite3.IntegrityError:
        continue

conn.commit()
conn.close()
print("✅ Database created successfully")

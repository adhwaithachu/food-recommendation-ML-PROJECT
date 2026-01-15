from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

@app.route("/search", methods=["GET"])
def search():
    query = request.args.get("query", "").strip().lower()
    goal = request.args.get("goal", "").strip().lower()

    conn = sqlite3.connect("food.db")
    cursor = conn.cursor()

    # Special goal-based search
    if goal:
        if goal == "weight_loss":
            cursor.execute("SELECT name, category, calories, fat, protein, carbs FROM foods WHERE calories < 150")
        elif goal == "muscle_gain":
            cursor.execute("SELECT name, category, calories, fat, protein, carbs FROM foods WHERE protein >= 15")
        elif goal == "energy":
            cursor.execute("SELECT name, category, calories, carbs, fat, protein FROM foods ORDER BY calories DESC LIMIT 20")
        rows = cursor.fetchall()
        conn.close()
        return jsonify([{
            "name": r[0], "category": r[1], "calories": r[2],
            "fat": r[3], "protein": r[4], "carbs": r[5]
        } for r in rows])

    # Special keyword for inventor handled in frontend
    if not query:
        conn.close()
        return jsonify([])

    # 1️⃣ Exact name match first
    cursor.execute(
        "SELECT name, category, calories, fat, protein, carbs FROM foods WHERE LOWER(name)=?",
        (query,)
    )
    rows = cursor.fetchall()

    # 2️⃣ If no exact match, check category keywords
    if not rows:
        category_map = {
            "fruit": "fruits",
            "vegetable": "vegetables",
            "protein": "protein",
            "carb": "carbs",
            "beverage": "beverages",
            "breakfast": "breakfast",
            "meal": "meals",
            "junk": "junk",
            "low calorie": "low_calorie",
            "high fat": "high_fat"
        }
        cat = None
        for k in category_map:
            if k in query:
                cat = category_map[k]
                break
        if cat:
            cursor.execute(
                "SELECT name, category, calories, fat, protein, carbs FROM foods WHERE category=?",
                (cat,)
            )
            rows = cursor.fetchall()
        else:
            # Fallback: partial match in name
            cursor.execute(
                "SELECT name, category, calories, fat, protein, carbs FROM foods WHERE LOWER(name) LIKE ?",
                (f"%{query}%",)
            )
            rows = cursor.fetchall()

    conn.close()
    return jsonify([{
        "name": r[0], "category": r[1], "calories": r[2],
        "fat": r[3], "protein": r[4], "carbs": r[5]
    } for r in rows])


if __name__ == "__main__":
    app.run(debug=True)

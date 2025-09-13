from flask import Flask, jsonify, request
import sqlite3
from utils import search_item_by_name, get_fuzzwork_data

app = Flask(__name__)
DB_PATH = "database.db"

@app.route("/")
def home():
    return jsonify({"message": "Server is running!"})

@app.route("/search")
def search():
    name = request.args.get("name")
    if not name:
        return jsonify({"error": "Missing 'name' parameter"}), 400

    results = search_item_by_name(DB_PATH, name)

    for item in results:
        item.update(get_fuzzwork_data(item["id"]))

    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

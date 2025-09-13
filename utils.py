import sqlite3
import requests

FUZZWORK_LP_URL = "https://www.fuzzwork.co.uk/api/market/"

def search_item_by_name(db_path, name):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM items WHERE name LIKE ?", ('%' + name + '%',))
    results = [{"id": row[0], "name": row[1]} for row in cursor.fetchall()]
    conn.close()
    return results

def get_fuzzwork_data(item_id):
    try:
        response = requests.get(f"{FUZZWORK_LP_URL}{item_id}.json")
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return {"fuzzwork": "no data"}

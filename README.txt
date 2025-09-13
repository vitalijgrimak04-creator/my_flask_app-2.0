Інструкції:
1. Створіть базу SQLite database.db з таблицею items:
CREATE TABLE items (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
INSERT INTO items (name) VALUES ('Item Alpha'),('Item Beta'),('Item Gamma');

2. Встановіть залежності:
pip install -r requirements.txt

3. Запустіть сервер:
python main.py

4. Сервер буде доступний на http://0.0.0.0:5000
Для пошуку використовуйте http://0.0.0.0:5000/search?name=Alpha

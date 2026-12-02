from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

# Создаем базу данных
conn = sqlite3.connect('items.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS items
             (id INTEGER PRIMARY KEY, name TEXT, price REAL)''')
conn.commit()

# Добавляем тестовые данные
c.execute("INSERT INTO items (name, price) VALUES ('Apple', 1.2)")
c.execute("INSERT INTO items (name, price) VALUES ('Banana', 0.8)")
c.execute("INSERT INTO items (name, price) VALUES ('Cherry', 1.5)")
conn.commit()

@app.route('/api/items', methods=['GET'])
def get_items():
    conn = sqlite3.connect('items.db')
    c = conn.cursor()
    c.execute('SELECT * FROM items')
    items = c.fetchall()
    conn.close()
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)

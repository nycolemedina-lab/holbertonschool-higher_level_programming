import csv
import json
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

DB_PATH = 'products.db'


def load_json_products():
    with open('products.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def load_csv_products():
    products = []
    with open('products.csv', 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append({
                'id': int(row['id']),
                'name': row['name'],
                'category': row['category'],
                'price': float(row['price']),
            })
    return products


def load_sql_products(product_id=None):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        cursor = conn.cursor()
        if product_id is not None:
            cursor.execute(
                'SELECT id, name, category, price FROM Products WHERE id = ?',
                (product_id,),
            )
        else:
            cursor.execute('SELECT id, name, category, price FROM Products')
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.route('/products')
def display_products():
    source = request.args.get('source', '').lower()
    product_id_raw = request.args.get('id')

    target_id = None
    if product_id_raw is not None and product_id_raw != '':
        try:
            target_id = int(product_id_raw)
        except ValueError:
            return render_template('product_display.html', products=[], error='Product not found')

    if source == 'json':
        products = load_json_products()
    elif source == 'csv':
        products = load_csv_products()
    elif source == 'sql':
        try:
            products = load_sql_products(target_id)
        except sqlite3.Error as exc:
            return render_template(
                'product_display.html',
                products=[],
                error=f'Database error: {exc}',
            )
    else:
        return render_template('product_display.html', products=[], error='Wrong source')

    if target_id is not None:
        if source != 'sql':
            products = [p for p in products if int(p['id']) == target_id]
        if not products:
            return render_template('product_display.html', products=[], error='Product not found')

    return render_template('product_display.html', products=products, error=None)


if __name__ == '__main__':
    app.run(debug=True, port=5000)

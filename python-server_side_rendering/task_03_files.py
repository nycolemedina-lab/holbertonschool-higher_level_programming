import csv
import json
from flask import Flask, render_template, request

app = Flask(__name__)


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


@app.route('/products')
def display_products():
    source = request.args.get('source', '').lower()
    product_id = request.args.get('id')

    if source == 'json':
        products = load_json_products()
    elif source == 'csv':
        products = load_csv_products()
    else:
        return render_template('product_display.html', products=[], error='Wrong source')

    if product_id is not None and product_id != '':
        try:
            target_id = int(product_id)
        except ValueError:
            return render_template('product_display.html', products=[], error='Product not found')

        filtered = [p for p in products if int(p['id']) == target_id]
        if not filtered:
            return render_template('product_display.html', products=[], error='Product not found')
        products = filtered

    return render_template('product_display.html', products=products, error=None)


if __name__ == '__main__':
    app.run(debug=True, port=5000)

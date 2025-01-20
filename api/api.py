from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/order_status/<order_id>')
def order_status(order_id):
    # Mock order data
    mock_data = {
        "12345": {"status": "Out for delivery", "delivery_date": "2025-01-25"},
        "54321": {"status": "Dispatched", "delivery_date": "2025-01-26"}
    }
    return jsonify(mock_data.get(order_id, {"status": "Unknown", "delivery_date": "N/A"}))

if __name__ == '__main__':
    app.run(port=5000)

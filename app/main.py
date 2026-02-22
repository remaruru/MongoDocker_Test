from flask import Flask, request, jsonify
from crud import get_items, create_item, delete_item
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/items', methods=['GET'])
def read_items():
    return jsonify(get_items())

@app.route('/items', methods=['POST'])
def add_item():
    data = request.json
    inserted_id = create_item(data)
    # The lab expects {"inserted_id": "some_mongo_id"}
    return jsonify({"inserted_id": inserted_id}), 201

@app.route('/items/<item_id>', methods=['DELETE'])
def remove_item(item_id):
    result = delete_item(item_id)
    if result:
        return jsonify({"status": "deleted"}), 200
    return jsonify({"status": "not found"}), 404

if __name__ == '__main__':
    # Run the Flask app on all interfaces inside the Docker container
    app.run(host='0.0.0.0', port=5000)

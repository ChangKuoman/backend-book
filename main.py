from flask import Flask, jsonify, request
from flask_cors import CORS
from bucket_s3 import generate_presigned_url_s3
from dynamodb_table import get_all_items_from_dynamo, create_new_item
import uuid

origin = "https://{{}}.vercel.app"
origin2 = "https://{{}}.vercel.app"
test = "http://localhost:5173"

app = Flask(__name__)
CORS(app, resources={
    r"/api/*": {
        "origins": [
            origin, origin2, test
        ]
    }
})


@app.route('/')
def hello_world():
    return "Hello from Flask!"

@app.route('/api/generar-url-subida', methods=['GET'])
def generate_presigned_url():

    presigned_url, key = generate_presigned_url_s3()

    return jsonify({
        'presignedUrl': presigned_url,
        'key': key
    })

@app.route('/api/items', methods=['GET'])
def get_items():

    items = get_all_items_from_dynamo()

    return jsonify(items)

@app.route('/api/items', methods=['POST'])
def create_item():
    data = request.get_json()

    date = data.get('date')
    title = data.get('title')
    text = data.get('description')
    image_url = data.get('filename')

    if not all([date, title, text]):
        return jsonify({"error": "Faltan datos requeridos (date, title, description, imageUrl)"}), 400

    item_data = {
        'uuid': str(uuid.uuid4()),
        'Date': date,
        'Title': title,
        'Description': text,
        'ImageUrl': [image_url]
    }

    result = create_new_item(item_data)

    if result.get("status") == "success":
        return jsonify(item_data), 201
    else:
        return jsonify({"message": "Error al crear el item en DynamoDB", "details": result.get("message")}), 500

if __name__ == '__main__':
    app.run(debug=True)

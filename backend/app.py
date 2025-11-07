import os
from flask import Flask, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# Get the absolute path of the script's directory
script_dir = os.path.dirname(os.path.abspath(__file__))
# Join the script's directory with the filename
json_path = os.path.join(script_dir, 'trends.json')

@app.route('/api/trends')
def get_trends():
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return jsonify(data)

if __name__ == '__main__':
    app.run(port=5000)

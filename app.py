from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__, static_folder='.')

# Provided code snippet integrated below
# Write your Python code here
print("Hello, World!")

def add(x, y):
    return x + y

print(add(2, 6))

@app.route('/')
def index():
    return send_from_directory(os.path.abspath('.'), 'index.html')

@app.route('/add', methods=['POST'])
def add_route():
    data = request.get_json()
    try:
        x = float(data.get('x', 0))
        y = float(data.get('y', 0))
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid numbers'}), 400
    result = add(x, y)
    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=True)
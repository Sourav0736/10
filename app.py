from flask import Flask

app = Flask(__name__)

# Functions for testing
def add(a, b):
    return a + b

def greet(name):
    return f"Hello, {name}"

# Flask route
@app.route('/')
def home():
    return "Hello from Flask App!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
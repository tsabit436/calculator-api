from flask import Flask, request, jsonify

a=5
b=10

app = Flask(__name__)

@app.route('/')
def home():
    return "Calculator API Running"

@app.route('/add')
def add():
    a = float(request.args.get('a'))
    b = float(request.args.get('b'))

    return jsonify({
        "operasi": "tambah",
        "hasil": a + b
    })

@app.route('/subtract')
def subtract():
    a = float(request.args.get('a'))
    b = float(request.args.get('b'))

    return jsonify({
        "operasi": "kurang",
        "hasil": a - b
    })

@app.route('/multiply')
def multiply():
    a = float(request.args.get('a'))
    b = float(request.args.get('b'))

    return jsonify({
        "operasi": "kali",
        "hasil": a * b
    })

@app.route('/divide')
def divide():
    a = float(request.args.get('a'))
    b = float(request.args.get('b'))

    if b == 0:
        return jsonify({
            "error": "Tidak bisa membagi dengan nol"
        })

    return jsonify({
        "operasi": "bagi",
        "hasil": a / b
    })

if __name__ == '__main__':
    app.run()
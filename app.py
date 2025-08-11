
from flask import Flask,request 

app=Flask(__name__)

@app.route('/')
def index():
    name="Gajendra"
    return f'<h1>Hello, World!</h1> <h2>{name}</h2>'


@app.route('/index/<name>')
def index_name(name):
    return f'<h1>Hello, {name}!</h1>'

@app.route('/add/<int:a>/<int:b>')
def add(a, b):
    return f'<h1>A+B={a + b}</h1>'

@app.route('/handle_url_params')#/handle_url_params?name=dave&greeting=hello
def handle_url_param():
    if 'greeting' in request.args.keys() and 'name' in request.args.keys():
        greeting=request.args['greeting']
        name=request.args['name']
    else:
        return '<h1>Some parameters are missing</h1> '
    
    return f'<h1>{greeting} {name}</h1>'


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
# This is a simple Flask application that returns "Hello, World!" when accessed at the root URL.
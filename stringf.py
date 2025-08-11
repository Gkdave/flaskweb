from flask import Flask,render_template,request,redirect,url_for
from datetime import datetime 


app=Flask(__name__,template_folder='templates',static_folder="static")

@app.route('/')
def index():
    name="Gajendra"
    myresult=10+22
    current_time = datetime.now()

    # You can format the datetime object into a string for display
    formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")

    return render_template('index.html',name=name,result=myresult,current_time=formatted_time)

@app.route('/other')
def other():
    text="Hello World"
    return render_template('other.html',some_text=text)

@app.template_filter('reverse')
def reverse_string(s):
    """Reverses a string."""
    return s[::-1]  

@app.template_filter('repeat')
def repeat(s,times=2):
    return s*times
@app.template_filter('alternate_case')
def alternate_case(s):
    """Alternates the case of each character in a string."""
    return ''.join(c.lower() if i % 2 else c.upper() for i, c in enumerate(s))

@app.route('/redirect_endpoint')
def redirect_to_other():
    return redirect(url_for('other'))



if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
# This is a simple Flask application that renders an HTML template with a name variable.
from flask import Flask ,render_template,request,session,flash
app=Flask(__name__,template_folder='templates',static_folder='static')
app.secret_key='some_key'

@app.route('/')
def index():
    return render_template('session.html',message='index')

@app.route('/set_data')
def set_data():
    session['name']='Gajendra'
    session['age']=66
    flash('Data has been set in session')
    return render_template('session.html',message='DATA set in session')

@app.route('/get_data')
def get_data():
    name = session.get('name', 'Not set')
    age = session.get('age', 'Not set')
    return render_template('session.html', message=f'Name: {name}, Age: {age}')

@app.route('/clear_data')
def clear_data():
    session.clear()
    flash('Session data has been cleared')
    return render_template('session.html', message='Session data cleared')

@app.route('/set_cookie')
def set_cookie():
    resp = app.make_response(render_template('session.html', message='Cookie has been set'))
    resp.set_cookie('name', 'Gajendra')
    resp.set_cookie('age', '66')
    return resp

@app.route('/get_cookie')
def get_cookie():
    name = request.cookies.get('name', 'Not set')
    age = request.cookies.get('age', 'Not set')
    return render_template('session.html', message=f'Cookie Name: {name}, Cookie Age: {age}')

@app.route('/clear_cookie')
def clear_cookie():
    resp = app.make_response(render_template('session.html', message='Cookie has been cleared'))
    resp.set_cookie('name', '', expires=0)
    resp.set_cookie('age', '', expires=0)
    return resp
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == 'password':
            session['logged_in'] = True
            flash('Login successful!')
            return render_template('session.html', message='Logged in successfully')
        else:
            flash('Invalid credentials')
            return render_template('session.html', message='Logged in failed')
    return render_template('login.html')    




if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
    
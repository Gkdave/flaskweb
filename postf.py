import pandas as pd 
from flask import Flask, request, render_template,url_for

app = Flask(__name__,template_folder='templates',static_folder='static',static_url_path='/')
@app.route('/',methods=['GET', 'POST'])
def postf():
    if request.method == 'GET':
        return render_template('postf.html')
    elif request.method == 'POST':
       username=request.form.get('username')
       password=request.form.get('password')
       if username == 'admin' and password == 'admin':
           return 'success'
       else:
              return 'failure' 
    # return render_template('postf.html') 

@app.route('/file_upload',methods=['POST'])
def file_upload():
    file=request.files['file']
    if file.content_type=='text/plain':
        return file.read().decode()
    elif file.content_type == 'application/vnd.openxmlformats.officedocument.spreedsheetml.sheet' or file.content_type  == 'application/vnd.ms-excel,text=plain':
        df=pd.read_excel(file)
        return df.to_html()
    
if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
# To run the application, save this code in a file named postf.py and run it
from flask import Flask, render_template, request, redirect
from werkzeug.utils import secure_filename
import os
from automation import run_automation

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.route('/')
def upload_file():
    return render_template('upload.html')

@app.route('/', methods=['POST'])
def upload_file_post():
    file = request.files['file']
    if file.filename == '':
        return 'No selected file'
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file.filename))
    file.save(filepath)
    run_automation(filepath)
    return 'Đã xử lý xong file Excel!'

if __name__ == '__main__':
    app.run(debug=True)

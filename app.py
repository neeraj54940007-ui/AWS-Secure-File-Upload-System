from flask import Flask, render_template, request
import boto3, os

app = Flask(__name__)
s3 = boto3.client('s3')
BUCKET_NAME = os.getenv('S3_BUCKET', 'your-s3-bucket-name')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')
    if not file:
        return "No file selected", 400
    s3.upload_fileobj(file, BUCKET_NAME, file.filename)
    return f"{file.filename} uploaded successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

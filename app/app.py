from flask import Flask, request, jsonify
import boto3
import os
from botocore.exceptions import NoCredentialsError

app = Flask(__name__)

# Replace with your actual S3 bucket name in Mumbai region
BUCKET_NAME = 'dwij-file-analyzer-ap'

# Initialize S3 client (uses credentials from `aws configure`)
s3 = boto3.client('s3', region_name='ap-south-1')

@app.route('/')
def home():
    return "Welcome to AWS File Upload Analyzer API"

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400

    file = request.files['file']
    filename = file.filename

    if filename == '':
        return jsonify({"error": "No file selected"}), 400

    try:
        # Optional: prefix "uploads/" to keep files in a virtual folder
        s3.upload_fileobj(file, BUCKET_NAME, f"uploads/{filename}")
        return jsonify({
            "message": "File uploaded to S3 successfully",
            "bucket": BUCKET_NAME,
            "filename": filename
        }), 200

    except NoCredentialsError:
        return jsonify({"error": "AWS credentials not found"}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)

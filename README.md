# AWS Secure File Upload System

## Services Used
- Amazon EC2
- Amazon S3
- IAM Role
- VPC
- Security Groups
- Flask
- Docker

## Architecture
User -> EC2 (Flask App) -> IAM Role -> S3 Bucket

## Run Locally
pip install -r requirements.txt
python app.py

## Docker
docker build -t aws-upload .
docker run -p 5000:5000 aws-upload

## Resume Description
Built and deployed a secure file upload application using AWS EC2, S3, IAM and VPC. Developed a Flask web application for uploading files to Amazon S3 using IAM role-based authentication.

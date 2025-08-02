import boto3
import pymysql
import os
import re

# RDS DB connection config
rds_host = "fileanalysis-db.c72g0m4kmonc.ap-south-1.rds.amazonaws.com"
db_username = "admin"
db_password = "yoursecurepassword123"  # <-- Replace with your actual RDS password
db_name = "file_analysis"

def lambda_handler(event, context):
    s3 = boto3.client('s3')

    # Get file from S3 event
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    tmp_file = f"/tmp/{os.path.basename(key)}"

    try:
        # Download file from S3
        s3.download_file(bucket, key, tmp_file)

        with open(tmp_file, 'r') as f:
            content = f.read()

        words = re.findall(r'\w+', content.lower())
        word_count = len(words)
        top_word = max(set(words), key=words.count) if words else 'N/A'

        # Connect to RDS MySQL
        conn = pymysql.connect(
            host=rds_host,
            user=db_username,
            password=db_password,
            database=db_name,
            connect_timeout=10
        )

        with conn.cursor() as cursor:
            sql = "INSERT INTO results (filename, word_count, top_word) VALUES (%s, %s, %s)"
            cursor.execute(sql, (key, word_count, top_word))
            conn.commit()

        print(f"Inserted record for {key}: {word_count} words, top word = {top_word}")
        return {
            'statusCode': 200,
            'body': f"Success: {key}, words={word_count}, top='{top_word}'"
        }

    except Exception as e:
        print(str(e))
        return {
            'statusCode': 500,
            'body': f"Error: {str(e)}"
        }

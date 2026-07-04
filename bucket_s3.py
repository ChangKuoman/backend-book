from dotenv import load_dotenv
import os
from botocore.client import Config
import boto3
import uuid

load_dotenv(os.path.expanduser('/home/schang/mysite/.env'))
s3_client = boto3.client(
    's3',
    region_name=os.getenv('REGION_NAME'),
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    config=Config(signature_version='s3v4')
)

BUCKET_NAME = os.getenv('BUCKET_NAME')

def generate_presigned_url_s3():
    key = f'{uuid.uuid4()}.png'

    presigned_url = s3_client.generate_presigned_url(
        ClientMethod='put_object',
        Params={
            'Bucket': BUCKET_NAME,
            'Key': key,
            'ContentType': 'application/png',
        },
        ExpiresIn=3600,
        HttpMethod='PUT'
    )
    return presigned_url, key


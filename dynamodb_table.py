from dotenv import load_dotenv
import os
import boto3

load_dotenv()
dynamodb_resource = boto3.resource(
    'dynamodb',
    region_name=os.getenv('REGION_NAME'),
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID_DYNAMO'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY_DYNAMO')
)

table = dynamodb_resource.Table(os.getenv('TABLE_NAME'))

def get_all_items_from_dynamo():
    items = []

    response = table.scan()
    items.extend(response.get('Items', []))

    while 'LastEvaluatedKey' in response:
        response = table.scan(ExclusiveStartKey=response['LastEvaluatedKey'])
        items.extend(response.get('Items', []))
    for item in items:
        if 'ImageUrl' in item:
            item['ImageUrl'] = [f"https://{os.getenv('BUCKET_NAME')}.s3.{os.getenv('REGION_NAME')}.amazonaws.com/{image}" for image in item['ImageUrl']]
    return items

def create_new_item(item_data):
    response = table.put_item(
        Item=item_data,
    )
    return {"status": "success", "message": "Item creado", "response_metadata": response['ResponseMetadata']}

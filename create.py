import boto3
from botocore.exceptions import ClientError

# AWS Region and new table name
REGION = "us-east-1"
TABLE_NAME = "UserActivity"

dynamodb = boto3.resource("dynamodb", region_name=REGION)

def create_table():
    """Creates a new DynamoDB table with a string UserID and numeric Timestamp keys."""
    try:
        table = dynamodb.Table(TABLE_NAME)
        table.load()
        print(f"Table '{TABLE_NAME}' already exists.")
    except ClientError as e:
        if e.response["Error"]["Code"] == "ResourceNotFoundException":
            print(f"Creating table '{TABLE_NAME}'...")
            table = dynamodb.create_table(
                TableName=TABLE_NAME,
                KeySchema=[
                    {"AttributeName": "UserID", "KeyType": "HASH"},
                    {"AttributeName": "Timestamp", "KeyType": "RANGE"}
                ],
                AttributeDefinitions=[
                    {"AttributeName": "UserID", "AttributeType": "S"},
                    {"AttributeName": "Timestamp", "AttributeType": "N"}
                ],
                BillingMode="PAY_PER_REQUEST"
            )
            print("Waiting for table to become ACTIVE...")
            table.wait_until_exists()
            print(f" Table '{TABLE_NAME}' created successfully.")
        else:
            raise

if __name__ == "__main__":
    create_table()

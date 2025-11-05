import boto3
import time

REGION = "us-east-1"
TABLE_NAME = "UserActivity"

dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)

def insert_sample_data():
    """Inserts sample records into UserActivity table."""
    now = int(time.time())
    day = 24 * 60 * 60

    items = [
        {"UserID": "A001", "Timestamp": now,          "Name": "Joey",   "Email": "joey@example.com",   "LastLogin": "2025-10-31T10:00:00Z"},
        {"UserID": "A002", "Timestamp": now - 3*day,  "Name": "Rachel",     "Email": "rachel@example.com",     "LastLogin": "2025-10-28T09:00:00Z"},
        {"UserID": "A003", "Timestamp": now - 9*day,  "Name": "Chandler", "Email": "chandler@example.com", "LastLogin": "2025-10-22T15:30:00Z"}
    ]

    for item in items:
        table.put_item(Item=item)
        print(f"Inserted record for {item['UserID']}")
    print("All sample data inserted successfully.")

if __name__ == "__main__":
    insert_sample_data()

import boto3
from datetime import datetime, timezone, timedelta

REGION = "us-east-1"
TABLE_NAME = "UserActivity"

dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)

def query_last_7_days():
    """Scans for users with Timestamp >= current time - 7 days."""
    cutoff = int((datetime.now(timezone.utc) - timedelta(days=7)).timestamp())
    print(f"Cutoff timestamp for last 7 days: {cutoff}")

    response = table.scan(
        FilterExpression="#ts >= :cutoff",
        ExpressionAttributeNames={"#ts": "Timestamp"},
        ExpressionAttributeValues={":cutoff": cutoff}
    )

    items = response.get("Items", [])
    print("\n=== Users logged in within last 7 days ===")
    if not items:
        print("No users found.")
    else:
        for it in items:
            print(f"{it['UserID']} | {it['Name']} | {it['Email']} | LastLogin: {it['LastLogin']}")

if __name__ == "__main__":
    query_last_7_days()


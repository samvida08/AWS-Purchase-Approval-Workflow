import json
import boto3
import os

dynamodb = boto3.resource("dynamodb")
sns = boto3.client("sns")

TABLE_NAME = os.environ.get("TABLE_NAME")
TOPIC_ARN = os.environ.get("TOPIC_ARN")

def lambda_handler(event, context):
    table = dynamodb.Table(TABLE_NAME)

    for record in event.get("Records", []):
        request_data = json.loads(record["body"])

        employee = request_data["employee"]
        item = request_data["item"]
        amount = request_data["amount"]

        status = request_data.get("approval_status", "Pending")

        table.put_item(
            Item={
                "request_id": record["messageId"],
                "employee": employee,
                "item": item,
                "amount": amount,
                "status": status
            }
        )

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject="Purchase Request Status",
            Message=f"Employee: {employee}\nItem: {item}\nAmount: {amount}\nStatus: {status}"
        )

    return {
        "statusCode": 200,
        "body": json.dumps("Purchase approval processed")
    }

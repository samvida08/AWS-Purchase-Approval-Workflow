import json
import boto3
import os

sqs = boto3.client("sqs")

QUEUE_URL = os.environ.get("QUEUE_URL")

def lambda_handler(event, context):
    body = event.get("body", "{}")

    if isinstance(body, str):
        body = json.loads(body)

    required = ["employee", "item", "amount"]

    if not all(field in body for field in required):
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "Missing request details"})
        }

    response = sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(body)
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Purchase request submitted",
            "messageId": response["MessageId"]
        })
    }

# Deployment Guide

## Prerequisites
- AWS account
- Python 3
- Boto3
- Flask
- MySQL

## Deployment Steps

1. Launch an EC2 instance.
2. Install Python and required dependencies.
3. Deploy the Flask purchase portal.
4. Configure Amazon RDS MySQL.
5. Create an SQS approval queue.
6. Deploy SubmitPurchaseRequest Lambda.
7. Deploy ManagerApproval Lambda.
8. Configure DynamoDB for approval records.
9. Create an SNS topic for notifications.
10. Configure IAM roles and permissions.
11. Enable CloudWatch monitoring.

## Environment Variables

- QUEUE_URL
- TABLE_NAME
- TOPIC_ARN

## Security

Use IAM roles and environment variables.
Never commit AWS credentials or passwords.

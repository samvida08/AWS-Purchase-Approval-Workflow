# AWS Purchase Approval Workflow

## Project Architecture

The project automates employee purchase requests using AWS services.

## Workflow

1. Employee submits a purchase request through the web application.
2. EC2 hosts the purchase portal.
3. RDS MySQL stores purchase request details.
4. SQS queues requests for approval.
5. AWS Lambda processes approval requests.
6. DynamoDB stores approval status.
7. SNS sends approval notifications.
8. CloudWatch monitors application and service activity.

## AWS Services Used

- Amazon EC2
- Amazon RDS (MySQL)
- Amazon SQS
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- Amazon CloudWatch
- AWS IAM

## Approval Process

Employee → Purchase Portal → RDS → SQS → Lambda → Manager Approval → DynamoDB → SNS Notification

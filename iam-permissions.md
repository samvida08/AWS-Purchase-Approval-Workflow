# AWS IAM Permissions

## Overview

IAM manages secure access between AWS services in the Purchase Approval Workflow.

## Required Permissions

### EC2
- Access application resources.
- Communicate with required AWS services.

### Lambda – SubmitPurchaseRequest
- sqs:SendMessage

### Lambda – ManagerApproval
- dynamodb:PutItem
- sns:Publish

### CloudWatch
- logs:CreateLogGroup
- logs:CreateLogStream
- logs:PutLogEvents

## Security Best Practices

- Follow the principle of least privilege.
- Use IAM roles instead of hardcoded credentials.
- Avoid storing AWS access keys in application code.
- Grant only the permissions required by each service.

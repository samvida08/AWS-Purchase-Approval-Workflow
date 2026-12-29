# AWS Enterprise Purchase Approval Workflow

## Project Overview

This project demonstrates an enterprise-style purchase approval workflow using AWS services. Employees submit purchase requests through a web portal, and managers can approve or reject requests.

The project was built as a hands-on AWS learning and demonstration project.

## Architecture

```mermaid
flowchart TD
    A[Employee] --> B[EC2 Purchase Portal]
    B --> C[SQS PurchaseApprovalQueue]
    C --> D[Lambda SubmitPurchaseRequest]
    D --> E[RDS MySQL]
    D --> F[DynamoDB]
    G[Manager Approval] --> H[Lambda ManagerApproval]
    H --> E
    H --> I[SNS Notification]
    I --> J[Employee Email]
```

## AWS Services Used

- **Amazon EC2** – Hosts the purchase request web portal.
- **Amazon SQS** – Queues submitted purchase requests.
- **AWS Lambda** – Processes requests and handles manager decisions.
- **Amazon RDS (MySQL)** – Stores purchase request records.
- **Amazon DynamoDB** – Stores request information in NoSQL format.
- **Amazon SNS** – Sends approval or rejection notifications by email.
- **AWS IAM** – Controls service permissions.
- **Amazon CloudWatch** – Supports logging and monitoring.
- **Amazon VPC** – Provides network isolation and connectivity.

## Workflow

1. An employee submits a purchase request through the EC2-hosted web portal.
2. The request is sent to the SQS queue.
3. SQS triggers the

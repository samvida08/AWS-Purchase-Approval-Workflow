# AWS Enterprise Purchase Approval Workflow

## Project Overview

This project demonstrates an enterprise-style purchase approval workflow built using Amazon Web Services (AWS).

Employees can submit purchase requests through a web application, while managers can review requests and approve or reject them. The workflow uses AWS services for request processing, database storage, messaging, notifications, and monitoring.

This is a hands-on AWS cloud learning and demonstration project.

## Architecture

```mermaid
flowchart TD
    A[Employee] --> B[EC2 Web Application]
    B --> C[RDS MySQL Database]
    B --> D[Amazon SQS]
    D --> E[SubmitPurchaseRequest Lambda]
    E --> F[DynamoDB]
    F --> G[Manager Approval]
    G --> H[ManagerApproval Lambda]
    H --> I[Amazon SNS]
    I --> J[Email Notification]
    B --> K[CloudWatch]
```

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the purchase request web application |
| Amazon RDS (MySQL) | Stores purchase request records |
| Amazon SQS | Queues purchase requests |
| AWS Lambda | Processes purchase submissions and manager decisions |
| Amazon DynamoDB | Stores request information in NoSQL format |
| Amazon SNS | Sends approval and rejection notifications |
| AWS IAM | Manages permissions and access control |
| Amazon CloudWatch | Provides logging and monitoring |
| Amazon VPC | Provides network isolation and connectivity |

## Workflow

1. An employee submits a purchase request through the web portal.
2. The application processes the request.
3. Request details are stored in Amazon RDS.
4. The request is sent to an Amazon SQS queue.
5. AWS Lambda processes the queued request.
6. Request information is stored in DynamoDB.
7. A manager reviews the purchase request.
8. The ManagerApproval Lambda processes the approval or rejection.
9. Amazon SNS sends an email notification with the decision.
10. Amazon CloudWatch supports monitoring and troubleshooting.

## Project Files

| File | Description |
|---|---|
| `app.py` | Purchase request web application |
| `SubmitPurchaseRequest.py` | Lambda function for purchase submission |
| `ManagerApproval.py` | Lambda function for manager approval |
| `architecture.md` | Project architecture documentation |
| `deployment-guide.md` | AWS deployment instructions |
| `iam-permissions.md` | IAM permissions documentation |
| `requirements.txt` | Python dependencies |
| `schema.sql` | MySQL database schema |

## Technologies Used

- Python
- Flask
- AWS Management Console
- Amazon EC2
- Amazon RDS
- Amazon SQS
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- AWS IAM
- Amazon CloudWatch
- Amazon VPC
- MySQL

## Key Learning Outcomes

- Understanding AWS cloud architecture.
- Deploying a Python web application on EC2.
- Working with relational and NoSQL databases.
- Implementing event-driven processing using SQS and Lambda.
- Understanding manager approval workflows.
- Configuring SNS notifications.
- Understanding IAM permissions and AWS security.
- Learning basic AWS monitoring using CloudWatch.

## Deployment

Refer to [deployment-guide.md](deployment-guide.md) for the deployment steps.

Refer to [iam-permissions.md](iam-permissions.md) for the IAM permissions required by the project.

## Project Status

**Project Type:** Hands-on AWS Learning Project

**Level:** Intermediate

**Focus Areas:** AWS Cloud Infrastructure, Serverless Computing, Database Integration, Event-Driven Architecture, and Automation.

*Note: AWS resources used for the demonstration may not currently be running. Refer to the deployment guide to recreate the environment.*

## Author

**Samvida S**

GitHub: [@samvida08](https://github.com/samvida08)


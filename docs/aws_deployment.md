# AWS Deployment Notes

## 1. Overview

The E-Commerce Purchase Intent Prediction project currently runs locally using Docker Compose. It has two main services:

- FastAPI handles the model predictions.
- Streamlit provides the interactive dashboard.

The project can also be deployed on AWS using its container-based services.

This document explains how the project could be deployed on AWS in the future. The application has not been deployed to a live AWS environment yet.

## 2. Suggested AWS Services

The following AWS services can be used to host and manage the application:

| AWS Service               | Purpose                                 |
| ------------------------- | --------------------------------------- |
| Amazon ECR                | Stores the Docker images                |
| Amazon ECS                | Runs the application containers         |
| AWS Fargate               | Runs containers without managing servers |
| Application Load Balancer | Handles incoming web traffic            |
| Amazon CloudWatch         | Collects logs and monitors application health |
| AWS IAM                   | Manages permissions and access          |

## 3. Deployment Architecture

The planned AWS deployment would follow an architecture like this:

```text
User
  |
  v
Application Load Balancer
  |
  v
Amazon ECS on AWS Fargate
  |
  |----------------------|
  |                      |
  v                      v
FastAPI Container    Streamlit Container
  |                      |
  v                      |
Saved ML Model            |
  |                      |
  |----------------------|
```

In this setup, FastAPI will take care of prediction requests, while Streamlit will be used to display the dashboard to users.

The Streamlit application will communicate with the FastAPI service through its internal service address.

## 4. Deployment Steps

### Step 1: Prepare Docker Images

First, build the API and dashboard Docker images using the Dockerfiles already available in the project.

Run the following command:

```bash
docker compose build
```

This will build the images required for both services.

### Step 2: Create Amazon ECR Repositories

Create two separate repositories in Amazon ECR to store the Docker images:

- `purchase-intent-api`
- `purchase-intent-dashboard`

Keeping the images in separate repositories makes them easier to manage and update.

### Step 3: Push Images to ECR

Before pushing the images, authenticate Docker with Amazon ECR.

After that, tag the locally built images with their respective ECR repository addresses and push them to AWS.

Once uploaded, these images can be used by Amazon ECS to start the application containers.

### Step 4: Configure Amazon ECS

Create an ECS cluster and configure two separate task definitions:

- API task definition
- Dashboard task definition

The API container will use port 8000, while the Streamlit dashboard will use port 8501.

Both services will run as containers using AWS Fargate.

### Step 5: Configure Networking

The containers should run inside an appropriately configured VPC.

The Application Load Balancer can be used to make the dashboard accessible to users.

The API can remain available only through the internal application network, so external users do not need direct access to the prediction service.

### Step 6: Configure Monitoring

Amazon CloudWatch can be used to collect logs from both containers and check their health.

This will help identify application errors and understand whether the services are running properly.

## 5. Environment Configuration

The dashboard currently uses an environment variable called `API_URL` to connect with the FastAPI service.

When moving the application to AWS, this variable needs to point to the internal API service address instead of localhost.

For example:

```bash
API_URL=http://purchase-intent-api:8000
```

The actual address will depend on how ECS networking and service discovery are configured.

## 6. Security Considerations

A few security points should be considered before deploying the application:

- Use IAM roles to manage AWS access instead of storing AWS credentials directly in the code.
- Keep the prediction API private whenever possible.
- Use HTTPS to secure public access to the dashboard.
- Store sensitive configuration and other important values securely.
- Allow only the network ports required by the application.
- Do not expose internal model files or AWS credentials publicly.

## 7. Current Deployment Status

The project has already been containerised using Docker and Docker Compose.

The following parts have been tested on a local machine:

- FastAPI Docker image
- Streamlit Docker image
- Starting both services using Docker Compose
- API health check
- Making live predictions through the dashboard
- GitHub Actions checks and Docker image builds

A live AWS deployment has not been done yet. The architecture and steps described in this document are planned for a possible future deployment.

## 8. Future Improvements

Some improvements that can be made when moving the project to AWS include:

- Deploying the containers using Amazon ECS and Fargate.
- Setting up HTTPS using AWS Certificate Manager.
- Adding automatic scaling based on application traffic.
- Monitoring application performance and logs through CloudWatch.
- Automating Docker image updates and deployment using GitHub Actions.
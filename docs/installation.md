# Installation Guide

## 1. Introduction

This guide shows how to download and run the E-Commerce Purchase-Intent Prediction project on your local machine.
The project can be started easily using Docker Compose, which takes care of building and running the required services.

## 2. Prerequisites

Before starting, make sure you have installed the following:

- Git
- Docker Desktop
- Windows, Linux or macOS

If you are using Windows, open Docker Desktop and make sure it is running before executing the project commands.

## 3. Clone the Repository

First, open your terminal or command prompt and download the project from GitHub using these commands:

```bash
git clone https://github.com/Tom2711-stack/E-commerce-Purchase-Intent.git
cd E-commerce-Purchase-Intent
```

The first command downloads the project, and the second command takes you inside the project folder.

## 4. Run Using Docker

Once you are inside the project directory, run the following command to build the images and start the application:

```bash
docker compose up --build
```

This command builds and starts the two main services:

- FastAPI prediction service
- Streamlit dashboard

During the first run, Docker may take a few minutes to download the required packages, install dependencies and build the images.

Once everything starts successfully, both services will be ready to use.

## 5. Access the Applications

After Docker Compose finishes starting the containers, open your browser and visit the following URLs:

| Service             | URL                                                          |
| ------------------- | ------------------------------------------------------------ |
| Streamlit Dashboard | [http://localhost:8501](http://localhost:8501)               |
| FastAPI             | [http://localhost:8000](http://localhost:8000)               |
| Swagger API Docs    | [http://localhost:8000/docs](http://localhost:8000/docs)     |
| API Health Check    | [http://localhost:8000/health](http://localhost:8000/health) |

You can use the Streamlit dashboard to explore the project and make predictions. The Swagger page can be used to test the API endpoints.

## 6. Stop the Application

When you are finished using the application, open the terminal where Docker Compose is running and execute:

```bash
docker compose down
```

This stops and removes the running containers.

## 7. Troubleshooting

Here are a few common problems you might face while running the project and how to check them.

**Docker is not running**

Open Docker Desktop and wait for the Docker engine to start properly. Then try running the command again.

**Port already in use**

If the application fails to start because a port is already in use, check whether another application is using ports 8000 or 8501.

**API is not responding**

First, check whether the containers are running properly:

```bash
docker compose ps
```

If you want to check what is happening inside the containers, view the application logs:

```bash
docker compose logs
```

**Rebuild the application**

If you have made changes to the application code or dependencies, run the following command again to rebuild the images and start the services:

```bash
docker compose up --build
```

## 8. Project Repository

You can find the complete project source code on GitHub:

[https://github.com/Tom2711-stack/E-commerce-Purchase-Intent](https://github.com/Tom2711-stack/E-commerce-Purchase-Intent)
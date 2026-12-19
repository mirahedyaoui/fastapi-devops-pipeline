# FastAPI DevOps CI/CD Pipeline

An end-to-end automated CI/CD pipeline that tests, containerizes, publishes, and deploys a FastAPI + PostgreSQL Task Manager API to **AWS EC2** using **Docker**, **GitHub Actions**, and **GitHub Container Registry (GHCR)**.

## Architecture & Pipeline Flow

```mermaid
flowchart LR
    A[Developer Push to main] --> B[GitHub Actions: Run pytest]
    B -->|Pass| C[Build Multi-Stage Docker Image]
    C --> D[Push to GHCR]
    D --> E[SSH into AWS EC2]
    E --> F[Pull Image & Restart Containers]
    F --> G[FastAPI + PostgreSQL Live]
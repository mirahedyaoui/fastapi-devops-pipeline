# FastAPI DevSecOps CI/CD Pipeline

![CI/CD Pipeline](https://github.com/mirahedyaoui/fastapi-devops-pipeline/actions/workflows/ci-cd.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-Multi--Stage-2496ED?logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![AWS EC2](https://img.shields.io/badge/AWS-EC2-FF9900?logo=amazonaws&logoColor=white)

An end-to-end **DevSecOps CI/CD pipeline** for a containerized **FastAPI + PostgreSQL** microservice, automating secret scanning, static code analysis, automated testing, container vulnerability scanning, image publishing, and deployment to **AWS EC2**.

---

## Architecture Overview

```mermaid
flowchart LR
    A[Developer Push to main] --> B[Gitleaks Secret Scan]
    A --> C[SonarCloud SAST & Quality]
    A --> D[pytest Unit Tests]
    D --> E[Docker Multi-Stage Build]
    E --> F[Push to GHCR]
    F --> G[Trivy CVE Image Scan]
    G --> H[SSH Deploy to AWS EC2]
    H --> I[(PostgreSQL 16 + FastAPI)]
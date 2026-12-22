# FastAPI DevSecOps CI/CD Pipeline

![CI/CD Pipeline](https://github.com/mirahedyaoui/fastapi-devops-pipeline/actions/workflows/ci-cd.yml/badge.svg)
![Docker](https://img.shields.io/badge/Docker-Multi--Stage-2496ED?logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![AWS EC2](https://img.shields.io/badge/AWS-EC2-FF9900?logo=amazonaws&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform&logoColor=white)

An end-to-end **DevSecOps CI/CD & IaC pipeline** for a containerized **FastAPI + PostgreSQL** microservice, automating infrastructure provisioning with **Terraform**, secret scanning, static code analysis, automated testing, container vulnerability scanning, image publishing, and deployment to **AWS EC2**.

---

## Architecture Overview

```mermaid
flowchart LR
    T[Terraform IaC] -->|Provisions| H[AWS EC2 & Security Group]
    A[Developer Push to main] --> B[Gitleaks Secret Scan]
    A --> C[SonarCloud SAST & Quality]
    A --> D[pytest Unit Tests]
    D --> E[Docker Multi-Stage Build]
    E --> F[Push to GHCR]
    F --> G[Trivy CVE Image Scan]
    G --> H
    H --> I[(PostgreSQL 16 + FastAPI)]
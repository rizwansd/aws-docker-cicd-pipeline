Automated Containerized CI/CD Pipeline on AWS

An end-to-end Continuous Integration and Continuous Deployment (CI/CD) pipeline that automatically builds, containerizes, and deploys a Python FastAPI application to an AWS EC2 instance on every push to main.

Architecture Workflow

<img width="734" height="94" alt="diagram" src="https://github.com/user-attachments/assets/eec28dab-1887-4db4-8a18-10c70750feb4" />

Tech Stack

• Application: Python 3.10, FastAPI, Uvicorn
• Containerization: Docker, Docker Hub
• CI/CD Automation: GitHub Actions
• Cloud & OS: AWS EC2 (Ubuntu 22.04 LTS), AWS Security Groups, Linux

Key Features

• Automated Image Builds: Every commit pushed to main triggers a GitHub Actions runner to build a lightweight python:3.10-slim Docker image and push it to Docker     Hub.
• Zero-Manual-Intervention Deployment: Connects securely to AWS EC2 over SSH, pulls the latest image, stops/removes the outdated container, and starts the updated    service automatically.
• Secret Management: Uses encrypted GitHub Repository Secrets (DOCKER_USERNAME, DOCKER_PASSWORD, EC2_HOST, EC2_SSH_KEY) to keep credentials out of source control.
• Health Monitoring: Exposes /health and interactive Swagger UI (/docs) endpoints to verify deployment status.

Project Structure

<img width="545" height="182" alt="Prj_struct_devops_cicd" src="https://github.com/user-attachments/assets/4f66d4b7-148e-4b25-b082-8e1433cce6c4" />

Setup & Configuration

1. AWS EC2 & Docker Setup

        • Launched an Ubuntu 22.04 EC2 instance and configured inbound Security Group rules for Port 22 (SSH) and Port 8000 (TCP).

        • Installed Docker Engine and configured non-root user permissions (usermod -aG docker ubuntu).

2. GitHub Repository Secrets

Configured four encrypted repository secrets under Settings > Secrets and variables > Actions:
        • DOCKER_USERNAME — Docker Hub account username

        • DOCKER_PASSWORD — Docker Hub Personal Access Token

        • EC2_HOST — Public IPv4 address of the EC2 instance

        • EC2_SSH_KEY — Private .pem key for SSH authentication

Deployment Proof

Note: Replace the placeholders below by dragging and dropping your screenshots directly into the GitHub README.md editor.

GitHub Actions Pipeline Success

<img width="1920" height="1080" alt="Github_action_success_CICD" src="https://github.com/user-attachments/assets/65c57ac8-7284-4c5d-a1f5-963bda256729" />

Live API Response on AWS EC2

<img width="1920" height="1080" alt="Live_cicd_demo" src="https://github.com/user-attachments/assets/8f134a6d-106b-4605-9da3-4bd9de0428a7" />

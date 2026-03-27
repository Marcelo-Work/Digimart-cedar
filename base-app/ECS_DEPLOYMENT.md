# DigiMart ECS Deployment Guide

## Architecture Overview

DigiMart runs on AWS ECS Fargate with two containers:
- **frontend-nginx**: Serves static Svelte files and proxies API requests
- **backend**: Django application with SQLite database

## Prerequisites

- AWS CLI configured with appropriate permissions
- Docker installed locally
- ECR repositories created (run build-and-push-ecs.sh)

## Deployment Steps

### 1. Build and Push Images
```bash
chmod +x build-and-push-ecs.sh
./build-and-push-ecs.sh
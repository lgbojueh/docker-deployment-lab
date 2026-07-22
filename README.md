# Docker Deployment Lab

A full-stack containerized web application featuring a Flask REST API, an interactive HTML/CSS/JavaScript frontend, Gunicorn, Docker health checks, and a non-root application user.

## Overview

This project demonstrates how to package and run a complete frontend and backend application inside a Docker container.

The frontend communicates with the Flask backend through a REST API. Gunicorn runs the application inside the container, while Docker monitors its health through a dedicated endpoint.

## Problem Solved

Applications can behave differently across development, testing, and production environments. Docker solves this problem by packaging the application, runtime, and dependencies into a consistent and portable container.

This project demonstrates:

- Reproducible application environments
- Frontend and backend integration
- REST API development
- Production-style Python serving with Gunicorn
- Container health monitoring
- Non-root container security
- Port configuration and container networking

## Features

- Interactive web interface
- Python and Flask backend
- REST API integration
- Gunicorn application server
- Docker image based on Python 3.12 Slim
- Docker health check
- Non-root application user
- Environment-based port configuration
- Responsive user interface
- Structured JSON API responses

## Technology Stack

### Frontend

- HTML5
- CSS3
- Vanilla JavaScript
- Fetch API

### Backend

- Python 3.12
- Flask
- Gunicorn

### DevOps

- Docker
- Docker health checks
- Linux-based container environment
- Port mapping
- Environment variables

## Project Structure

```text
docker-deployment-lab/
├── app/
│   ├── public/
│   │   └── index.html
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the interactive frontend |
| GET | `/health` | Returns container and application health information |
| GET | `/api/info` | Returns application technology information |

### Example Health Response

```json
{
  "service": "Docker Deployment Lab",
  "status": "healthy",
  "timestamp": "2026-07-15T19:44:45.906Z"
}
```

### Example Application Information

```json
{
  "application": "Docker Deployment Lab",
  "backend": "Python and Flask",
  "frontend": "HTML, CSS and JavaScript",
  "containerized": true
}
```

## Prerequisites

Install the following before running the project:

- [Git](https://git-scm.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)

Verify Docker is installed:

```bash
docker --version
```

Make sure Docker Desktop is running before building the image.

## Run Locally with Docker

### 1. Clone the repository

```bash
git clone https://github.com/lgbojueh/docker-deployment-lab.git
cd docker-deployment-lab
```

### 2. Build the Docker image

```bash
docker build -t docker-deployment-lab ./app
```

### 3. Run the container

```bash
docker run --rm \
  --name docker-deployment-lab \
  -p 8080:8080 \
  docker-deployment-lab
```

### 4. Open the application

Visit:

```text
http://localhost:8080
```

Select **Check Application** to send a request from the frontend to the Flask REST API.

### 5. View the health endpoint

Visit:

```text
http://localhost:8080/health
```

Or test it from Terminal:

```bash
curl http://localhost:8080/health
```

### 6. Stop the application

Press:

```text
Control + C
```

Because the container was started with `--rm`, Docker removes it automatically after it stops.

## Run in the Background

Start the container in detached mode:

```bash
docker run -d \
  --name docker-deployment-lab \
  -p 8080:8080 \
  docker-deployment-lab
```

View running containers:

```bash
docker ps
```

View application logs:

```bash
docker logs docker-deployment-lab
```

Follow the logs continuously:

```bash
docker logs -f docker-deployment-lab
```

Stop and remove the container:

```bash
docker stop docker-deployment-lab
docker rm docker-deployment-lab
```

## Check Container Health

After the container starts, run:

```bash
docker ps
```

The status should eventually show:

```text
healthy
```

Inspect the detailed health information:

```bash
docker inspect \
  --format='{{json .State.Health}}' \
  docker-deployment-lab
```

## Architecture

```text
Web Browser
     |
     | HTTP request on port 8080
     v
Docker Container
     |
     ├── Gunicorn
     |      |
     |      v
     ├── Flask Backend
     |      |
     |      ├── GET /health
     |      └── GET /api/info
     |
     └── HTML/CSS/JavaScript Frontend
```

The frontend uses the Fetch API to request application information from the Flask backend without refreshing the page.

## Dockerfile Highlights

### Lightweight base image

```dockerfile
FROM python:3.12-slim
```

The slim image reduces unnecessary packages and image size.

### Dependency caching

The dependency file is copied before the application code:

```dockerfile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
```

This allows Docker to reuse cached dependency layers when only application code changes.

### Non-root user

The application runs as a non-root user:

```dockerfile
RUN useradd --create-home appuser
USER appuser
```

This reduces the impact of a potential container compromise.

### Health check

Docker periodically checks the Flask health endpoint:

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')" || exit 1
```

### Production-style server

Gunicorn serves the Flask application:

```dockerfile
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
```

## Troubleshooting

### Docker daemon is not running

Open Docker Desktop and wait for it to finish starting.

### Port 8080 is already in use

Run the application on another local port:

```bash
docker run --rm \
  --name docker-deployment-lab \
  -p 8081:8080 \
  docker-deployment-lab
```

Then open:

```text
http://localhost:8081
```

### Container exits unexpectedly

Check the logs:

```bash
docker logs docker-deployment-lab
```

### Rebuild after changing the code

```bash
docker build --no-cache -t docker-deployment-lab ./app
```

### Remove the local image

```bash
docker image rm docker-deployment-lab
```

## Security Practices

- Runs the application as a non-root user
- Uses a minimal Python base image
- Does not include credentials in the source code
- Uses a dedicated health endpoint
- Uses Gunicorn instead of Flask’s development server
- Installs only documented Python dependencies

This project is a learning and portfolio application. Additional configuration would be required before using it in a production environment.

## What This Project Demonstrates

- Docker image creation
- Container lifecycle management
- Frontend and backend integration
- Python REST API development
- Gunicorn configuration
- Linux container fundamentals
- Port mapping
- Health monitoring
- Basic container security
- Technical documentation

## Future Improvements

- Add automated tests
- Add a GitHub Actions workflow
- Publish the image to GitHub Container Registry
- Add Docker Compose
- Add structured application logging
- Add environment-based configuration
- Add image vulnerability scanning
- Deploy the container to a cloud platform
- Add Kubernetes deployment manifests

## Author

**Lyoneh Gbojueh**

- GitHub: [github.com/lgbojueh](https://github.com/lgbojueh)
- LinkedIn: [Lyoneh Gbojueh](https://www.linkedin.com/in/lyoneh-gbojueh-988275255)
- Email: [lyonehgbojueh32@gmail.com](mailto:lyonehgbojueh32@gmail.com)

## License

This project is available under the [MIT License](LICENSE).

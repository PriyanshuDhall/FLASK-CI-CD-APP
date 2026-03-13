# 🐳 Dockerized Flask App with CI/CD

A production-ready Flask web application containerized with Docker and automated via a GitHub Actions CI/CD pipeline.

## 🚀 Features

- **Flask** web application with blueprints and health check endpoint
- **Docker** containerization for consistent, portable deployment
- **GitHub Actions** CI/CD pipeline: lint → test → build image → deploy
- **Gunicorn** WSGI server for production
- **pytest** unit tests

## 📁 Project Structure

```
flask-cicd-app/
├── app/
│   ├── __init__.py       # App factory
│   └── routes.py         # Route handlers
├── templates/
│   ├── index.html
│   └── about.html
├── static/
│   └── style.css
├── tests/
│   └── test_app.py
├── .github/
│   └── workflows/
│       └── ci-cd.yml     # GitHub Actions pipeline
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── run.py
└── README.md
```

## 🏃 Running Locally

### With Python
```bash
pip install -r requirements.txt
python run.py
```

### With Docker
```bash
docker build -t flask-cicd-app .
docker run -p 5000:5000 flask-cicd-app
```

### With Docker Compose
```bash
docker-compose up --build
```

App will be available at `http://localhost:5000`

## 🧪 Running Tests
```bash
pytest tests/ -v
```

## ⚙️ CI/CD Pipeline

The GitHub Actions workflow (`.github/workflows/ci-cd.yml`) triggers on every push/PR to `main`:

1. **Test** — Install deps, run pytest
2. **Build** — Build Docker image, push to Docker Hub (tagged with branch + SHA)
3. **Deploy** — SSH into server, pull & restart container (main branch only)

### Required GitHub Secrets

| Secret | Description |
|--------|-------------|
| `DOCKER_USERNAME` | Docker Hub username |
| `DOCKER_PASSWORD` | Docker Hub password/token |
| `DEPLOY_HOST` | Server IP/hostname |
| `DEPLOY_USER` | SSH username |
| `DEPLOY_SSH_KEY` | Private SSH key |

## 📡 Endpoints

| Route | Description |
|-------|-------------|
| `/` | Home page |
| `/about` | About page |
| `/health` | JSON health check |

# Online Shopping App

This is a production-ready online shopping web application with React (frontend) and Django REST Framework (backend). See README sections in rontend and ackend.

## Quick start

1. Copy .env.example to .env and adjust values.
2. Run docker-compose up --build.
3. Visit frontend at http://localhost:5173 and API at http://localhost:8000.

## Repo structure

- rontend/ React + Vite + TS + Tailwind
- ackend/ Django + DRF + PostgreSQL + Redis + Celery
- infra/ Deployment manifests (Docker/K8s) and scripts
- .github/workflows/ CI/CD pipelines
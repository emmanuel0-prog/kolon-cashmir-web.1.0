SHELL:=/bin/bash
.PHONY: dev backend frontend migrate superuser build-frontend

dev:
	cd backend && source .venv/bin/activate && python manage.py runserver 0.0.0.0:8000 &
	cd frontend && npm run dev

migrate:
	cd backend && source .venv/bin/activate && python manage.py migrate

superuser:
	cd backend && source .venv/bin/activate && python manage.py createsuperuser

build-frontend:
	cd frontend && npm run build

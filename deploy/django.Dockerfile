FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt /app/backend/requirements.txt
RUN pip install --no-cache-dir -r /app/backend/requirements.txt
COPY backend /app/backend
WORKDIR /app/backend
RUN python manage.py collectstatic --noinput || true
CMD ["gunicorn","-c","gunicorn.conf.py","backend.wsgi:application"]

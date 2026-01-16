FROM python:3.11-slim
WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app .
EXPOSE 5045
CMD ["gunicorn", "-b", "0.0.0.0:5045", "main:app"]

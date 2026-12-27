FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend ./backend
RUN mkdir -p /data/uploads
ENV UPLOAD_DIR=/data/uploads MAX_UPLOAD_MB=500
EXPOSE 8000
CMD ["uvicorn","backend.server:app","--host","0.0.0.0","--port","8000"]

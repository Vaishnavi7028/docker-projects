FROM python:3.10-slim
WORKDIR /app
COPY requirments.txt .
RUN pip install --no-cache-dir -r requirments.txt
COPY app.py .
EXPOSE 5000
CMD ["python","app.py"]


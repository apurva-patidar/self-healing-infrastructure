FROM python:3.12-slim

RUN pip install --no-cache-dir flask ansible docker

RUN ansible-galaxy collection install community.docker

WORKDIR /app

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]

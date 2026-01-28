# Lightweight Python Image
FROM python:3.9-slim

# Working Directory set karo
WORKDIR /app

# Files copy karo
COPY . .

# Libraries install karo
RUN pip install --no-cache-dir -r requirements.txt

# Port 5000 kholo
EXPOSE 5000

# App start karo
CMD ["python", "app.py"]

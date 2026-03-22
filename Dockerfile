# Using slim python image as base parent image
FROM python:3.9-slim

# Setting working directory as the container
WORKDIR /app

# Copying requirements.txt and installing them 
COPY requirements.txt .
RUN pip install -r requirements.txt

# copying rest of the code
COPY . .

# Telling container to run python command 
CMD ["python", "app.py"]


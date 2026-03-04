# BASE IMAGE
FROM python:3.12-slim

# WORKDIR
WORKDIR /app

# COPY CODE
COPY . .

# INSTALL DEPENDENCIES
RUN pip install -r requirements.txt

# EXPOSE PORT
EXPOSE 8501

# RUN & SERVE APPLICATION
CMD ["streamlit","run","app.py"]

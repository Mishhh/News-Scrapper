FROM python:3.11-slim
RUN useradd --create-home appuser
WORKDIR /home/appuser/app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY scrape_business_articles.py .
USER appuser
CMD ["python", "scrape_business_articles.py"]

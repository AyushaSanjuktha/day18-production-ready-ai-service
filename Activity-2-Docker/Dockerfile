FROM python:3.12-slim
WORKDIR /app
COPY day18/main.py ./main.py
COPY src/ ./src/
COPY data/policies/ ./data/policies/
ENV PYTHONPATH=/app/src
RUN pip install --no-cache-dir \
    fastapi \
    "uvicorn[standard]" \
    chromadb \
    google-genai \
    python-dotenv
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

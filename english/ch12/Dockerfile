# SPDX-License-Identifier: MIT
# Buddhived (बुद्धिवेद): AI Programming: Chapter 12, 12.4 Docker: the same everywhere
FROM python:3.12-slim
WORKDIR /service
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
ENV SERVICE_KEY=change-me
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]

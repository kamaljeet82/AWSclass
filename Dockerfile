# Stage 1: Builder

FROM Python:3.12-slim AS builder(last pushed 2 days ago)

WORKDIR /app

# create virtual environment

RUN python -m venv /opt/venv

# Activate virtual environment

PATH ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements.txt

COPY requirements.txt .

# Install Dependencies

RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: Production Stage

FROM python:3.12-slim AS production (last pushed 2 days ago)

WORKDIR /app
# Copy virtual environment from builder

COPY --from=builder /opt/venv /opt/venv

# set environment variables
ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONNUMBUFFERED=1

COPY app.py .

# create not root user

RUN useradd --create-home appuser

USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind","0.0.0.0:5000","app:app"]
# 🤖 JARVIS COMPARES - Dockerfile
# Built with 2024-2025 Docker best practices
# This file tells Docker how to build the Jarvis Compares container

# Use specific version (not :latest) for reproducible builds
# python:3.11-slim is security-focused and smaller than full python:3.11
FROM python:3.11.9-slim-bookworm

# Set metadata (information about this Docker image)
LABEL maintainer="Engineering Team" \
      description="Jarvis Compares - Engineering Document Comparison Tool" \
      version="1.0" \
      org.opencontainers.image.source="https://github.com/your-org/jarvis-compares"

# Set environment variables
# PYTHONUNBUFFERED=1 means Python output appears immediately in logs
# PYTHONDONTWRITEBYTECODE=1 prevents Python from writing .pyc files
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DEFAULT_DPI=200 \
    DEFAULT_SENSITIVITY=0.15 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies in a single RUN to reduce layers
# Combine apt-get update && install && cleanup in one command to reduce image size
RUN apt-get update && apt-get install -y --no-install-recommends \
    poppler-utils \
    libgl1-mesa-glx \
    libglib2.0-0 \
    fonts-dejavu-core \
    curl \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

# Create non-root user for security (best practice - don't run as root!)
# Use UID/GID > 10000 to avoid conflicts with host systems
RUN groupadd -g 10001 jarvis && \
    useradd -u 10000 -g jarvis -m -s /bin/bash jarvis

# Create working directory and set ownership
WORKDIR /app

# Copy requirements first (for Docker layer caching optimization)
# This layer only rebuilds when requirements.txt changes
COPY --chown=jarvis:jarvis requirements.txt .

# Install Python packages as non-root user
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY --chown=jarvis:jarvis app/ /app/

# Create directories with proper permissions BEFORE switching to non-root user
RUN mkdir -p /input /output /app/temp && \
    chown -R jarvis:jarvis /input /output /app

# Switch to non-root user (SECURITY BEST PRACTICE)
USER jarvis

# Expose port 5000 for web interface
EXPOSE 5000

# Health check - Docker monitors container health
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1

# Use ENTRYPOINT + CMD for better signal handling
ENTRYPOINT ["python"]
CMD ["/app/web_app.py"]

# BEST PRACTICES APPLIED:
# ✅ Specific version tag (not :latest)
# ✅ Slim base image (smaller, more secure)
# ✅ Combined RUN commands (fewer layers)
# ✅ Proper layer ordering (dependencies before code)
# ✅ Non-root user (security)
# ✅ Cleaned apt cache (smaller image)
# ✅ Health check included
# ✅ Proper file ownership
# ✅ Environment variables optimized

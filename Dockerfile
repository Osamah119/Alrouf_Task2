# Use Python 3.11 slim image for optimal size and security
# استخدام صورة Python 3.11 المبسطة للحصول على حجم وأمان مثاليين
FROM python:3.11-slim

# Set working directory / تعيين مجلد العمل
WORKDIR /app

# Set environment variables / تعيين متغيرات البيئة
ENV PYTHONPATH=/app
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies / تثبيت تبعيات النظام
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies / نسخ المتطلبات وتثبيت تبعيات Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code / نسخ كود التطبيق
COPY app/ ./app/

# Create non-root user for security / إنشاء مستخدم غير جذر للأمان
RUN adduser --disabled-password --gecos '' --shell /bin/bash appuser && \
    chown -R appuser:appuser /app
USER appuser

# Expose port / كشف المنفذ
EXPOSE 8000

# Health check / فحص الحالة الصحية
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Command to run the application / الأمر لتشغيل التطبيق
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

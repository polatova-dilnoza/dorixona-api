FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt .
# Tizim paketlari xavfsizlik yangilanishlari; ilova o'rnatilgach pip/setuptools o'chiriladi:
# ishlab chiqarish image'ida paket o'rnatuvchi kerak emas (Trivy topgan urllib3/msgpack zaifliklari pip ichida edi)
RUN apt-get update && apt-get upgrade -y --no-install-recommends && rm -rf /var/lib/apt/lists/* \
 && pip install --no-cache-dir -r requirements.txt \
 && pip uninstall -y pip setuptools wheel \
 && useradd -r -u 1008 dorixona
COPY app ./app
USER dorixona
ARG VERSIYA=dev
ENV VERSIYA=${VERSIYA}
EXPOSE 8000
HEALTHCHECK --interval=15s CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

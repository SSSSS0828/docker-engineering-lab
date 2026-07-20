FROM python:3.11-slim

WORKDIR /app

# 创建固定 UID/GID 的非 root 用户
RUN groupadd --gid 10001 appgroup \
    && useradd \
       --uid 10001 \
       --gid 10001 \
       --no-log-init \
       --no-create-home \
       --shell /usr/sbin/nologin \
       appuser \
    && mkdir -p /data \
    && chown 10001:10001 /data

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=10001:10001 app.py .

# 后续进程使用普通用户运行
USER 10001:10001

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]

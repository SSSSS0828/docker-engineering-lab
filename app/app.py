from flask import Flask
import os
from pathlib import Path

app = Flask(__name__)

@app.get("/")
def index():
    environment = os.getenv("APP_ENV", "development")
    return {
        "service": "docker-engineering-app",
	"version": "1.2.1",
        "environment": environment,
        "status": "running-v2"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}, 200

@app.get("/counter")
def counter():
    data_dir = Path("/data")
    data_dir.mkdir(parents=True, exist_ok=True)

    counter_file = data_dir / "counter.txt"

    if counter_file.exists():
        value = int(counter_file.read_text())
    else:
        value = 0

    value += 1
    counter_file.write_text(str(value))

    return {
        "counter": value,
        "file": str(counter_file)
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

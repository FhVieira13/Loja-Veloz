import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Servico de PAGAMENTOS funcionando!"

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", 5002))
    app.run(host=host, port=port)


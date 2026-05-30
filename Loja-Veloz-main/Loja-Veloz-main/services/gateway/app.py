import os
from flask import Flask
import requests

app = Flask(__name__)

PEDIDOS_URL = os.environ.get("PEDIDOS_URL", "http://127.0.0.1:5001")
PAGAMENTOS_URL = os.environ.get("PAGAMENTOS_URL", "http://127.0.0.1:5002")
ESTOQUE_URL = os.environ.get("ESTOQUE_URL", "http://127.0.0.1:5003")

@app.route("/")
def home():
    return "API Gateway - Pedidos Veloz"

@app.route("/pedidos")
def pedidos():
    return requests.get(PEDIDOS_URL).text

@app.route("/pagamentos")
def pagamentos():
    return requests.get(PAGAMENTOS_URL).text

@app.route("/estoque")
def estoque():
    return requests.get(ESTOQUE_URL).text

if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", 8080))
    app.run(host=host, port=port)


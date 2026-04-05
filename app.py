from flask import Flask

app = Flask(__name__)

@app.get("/")
def index():
    return "{'versao':'1.0.0'}", 200

@app.get("/health")
def healthCheck():
    return "{'online':'true'}", 200
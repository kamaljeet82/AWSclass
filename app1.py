from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Docker Multi-Stage Build!</h1>
    <h2>Containerized Flask Application</h2>
    """

@app.route("/hostname")
def hostname():
    return socket.gethostname()

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
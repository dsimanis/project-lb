from flask import Flask, jsonify
import subprocess
import socket

app = Flask(__name__)

@app.route("/", methods=["POST"])
def route_post():
    subprocess.Popen(
        ["python3", "/home/ec2-user/project-lb/stress_cpu.py"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return jsonify({"status": "stress test initiated"}), 200

@app.route("/", methods=["GET"])
def route_get():
    hostname = socket.gethostname()
    private_ip = socket.gethostbyname(hostname)
    return jsonify({"private_ip": private_ip}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)

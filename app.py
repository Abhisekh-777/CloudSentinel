from flask import Flask, jsonify
import psutil
import socket
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "Service": "CloudSentinel API",
        "Status": "Active",
        "Version": "1.0.0",
        "Maintainer": "Abhisekh (DevOps Engineer)"
    })

@app.route('/monitor')
def monitor():
    # Ye server ka LIVE data nikalega (Dynamic)
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    hostname = socket.gethostname()
    
    return jsonify({
        "Server_ID": hostname,
        "Timestamp": str(datetime.datetime.now()),
        "CPU_Load": f"{cpu_usage}%",
        "RAM_Usage": f"{ram_usage}%",
        "Message": "System is running smoothly under DevOps Control."
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

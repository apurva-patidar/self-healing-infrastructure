from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/alert", methods=["POST"])
def handle_alert():
    data = request.get_json(silent=True) or {}

    alerts = data.get("alerts", [])

    for alert in alerts:
        if (
            alert.get("status") == "firing"
            and alert.get("labels", {}).get("alertname") == "NginxDown"
        ):
            result = subprocess.run(
                ["ansible-playbook", "/ansible/recovery.yml"],
                capture_output=True,
                text=True,
                timeout=120
            )

            if result.returncode != 0:
                print(result.stderr, flush=True)
                return jsonify({"status": "recovery_failed"}), 500

            print(result.stdout, flush=True)

    return jsonify({"status": "processed"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

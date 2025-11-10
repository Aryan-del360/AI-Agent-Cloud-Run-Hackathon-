import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def health():
    return jsonify({"status": "ok", "service": "social_media_agent"})


@app.route('/webhook', methods=['POST'])
def webhook():
    payload = request.get_json(silent=True)
    # Placeholder: in production this would validate signature and push event to orchestrator
    print('Received webhook:', payload)
    return jsonify({"status": "received", "payload": payload}), 200


@app.route('/instagram/send', methods=['POST'])
def instagram_send():
    data = request.get_json(silent=True) or {}
    recipient = data.get('recipient')
    message = data.get('message')
    # Placeholder integration - real implementation uses InstagramDMService
    print(f"Pretend sending Instagram DM to {recipient}: {message}")
    return jsonify({"status": "sent", "recipient": recipient}), 200


if __name__ == '__main__':
    port = int(os.getenv('PORT', '8080'))
    app.run(host='0.0.0.0', port=port)

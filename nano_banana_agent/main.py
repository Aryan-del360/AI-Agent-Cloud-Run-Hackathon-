import os
import uuid
from flask import Flask, request, jsonify
from PIL import Image

app = Flask(__name__)

@app.route('/', methods=['GET'])
def health():
    return jsonify({"status": "ok", "service": "nano_banana_agent"})


@app.route('/try-on', methods=['POST'])
def try_on():
    """Accepts a user photo upload and returns a placeholder 'try-on' preview path.
    This is a scaffold: real overlay/ML would be added later.
    """
    if 'photo' not in request.files:
        return jsonify({"error": "missing file field 'photo'"}), 400

    photo = request.files['photo']
    filename = f"/tmp/{uuid.uuid4().hex}_{photo.filename}"
    photo.save(filename)

    # Minimal validation / processing placeholder
    try:
        img = Image.open(filename)
        img.verify()
    except Exception:
        return jsonify({"error": "invalid image"}), 400

    # For now we just acknowledge receipt and return a placeholder preview id
    preview_id = uuid.uuid4().hex
    return jsonify({"status": "ok", "preview_id": preview_id, "saved": filename}), 200


if __name__ == '__main__':
    port = int(os.getenv('PORT', '8080'))
    app.run(host='0.0.0.0', port=port)

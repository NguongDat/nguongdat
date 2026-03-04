from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher # <-- Giờ cái này sẽ hoạt động

app = Flask(__name__)
cipher = CaesarCipher()

@app.route('/api/caesar/encrypt', methods=['POST'])
def encrypt():
    data = request.get_json()
    plain_text = data.get('plain_text', '')
    key = data.get('key', 0)
    result = cipher.encrypt_text(plain_text, int(key))
    return jsonify({"cipher_text": result})

@app.route('/api/caesar/decrypt', methods=['POST'])
def decrypt():
    data = request.get_json()
    cipher_text = data.get('cipher_text', '')
    key = data.get('key', 0)
    result = cipher.decrypt_text(cipher_text, int(key))
    return jsonify({"plain_text": result})

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
from flask import Flask, request, jsonify
import hashlib
import os

app = Flask(__name__)

# --- 設定項目（ご自身の値に書き換えてください） ---
# 1. 自分で決めた32文字以上のトークン
VERIFICATION_TOKEN = "Abcd1234Efgh5678Iklm9012Opqr3456" 
# 2. eBayで確認した TOSHIKIM- で始まる名前
RUNAME = "TOSHIKI_MORI-TOSHIKIM--PRD-f-clbigg" 

@app.route('/ebay/webhook', methods=['GET'])
def ebay_challenge():
    # eBayから送られてくる一時的な確認コード
    challenge_code = request.args.get('challenge_code')
    
    if not challenge_code:
        return "Missing challenge_code", 400

    # eBayの公式ルールに基づいたハッシュ計算
    # challenge_code + verification_token + RuName を結合してSHA256で暗号化
    m = hashlib.sha256()
    m.update(challenge_code.encode())
    m.update(VERIFICATION_TOKEN.encode())
    m.update(RUNAME.encode())
    
    response_hash = m.hexdigest()
    
    # eBayが求める特定のJSON形式で返答する
    return jsonify({"challengeResponse": response_hash}), 200

@app.route('/')
def home():
    return "eBay Webhook Server is running!", 200

if __name__ == "__main__":
    # Renderなどのクラウド環境で動かすための設定
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
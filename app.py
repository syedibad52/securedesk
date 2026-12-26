"""Flask entry point for Vercel or local development."""
from flask import Flask, request, jsonify, send_from_directory
from werkzeug.exceptions import HTTPException
from pathlib import Path
from security import account_check

ROOT = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=str(ROOT / 'static'))
app.config['MAX_CONTENT_LENGTH'] = 8192

@app.after_request
def security_headers(response):
    response.headers['Cache-Control'] = 'no-store'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Referrer-Policy'] = 'no-referrer'
    response.headers['Content-Security-Policy'] = "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
    return response

@app.get('/')
def index():
    return send_from_directory(ROOT / 'static', 'index.html')

@app.post('/api/check')
def check():
    try:
        return jsonify(account_check(request.get_json(silent=True)))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    except HTTPException as exc:
        return jsonify(error=exc.name), exc.code
    except Exception:
        return jsonify(error='Unable to complete the demo.'), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=False)

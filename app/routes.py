from flask import Blueprint, request, jsonify, send_from_directory
from app.services.translator import translator

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return send_from_directory('static', 'index.html')

@main.route('/translate', methods=['POST'])
def translate_text():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
    
    text = data.get('text')
    source_lang = data.get('source_lang')
    target_lang = data.get('target_lang')

    if not text or not source_lang or not target_lang:
        return jsonify({"error": "Missing required fields: text, source_lang, target_lang"}), 400

    try:
        translated_text = translator.translate(text, source_lang, target_lang)
        return jsonify({"translated_text": translated_text})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "Translation failed", "details": str(e)}), 500

@main.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

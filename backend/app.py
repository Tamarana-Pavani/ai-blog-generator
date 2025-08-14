import os
import requests
import re
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder='../', static_url_path='/')
CORS(app)

# It's best to set this as an environment variable
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyCJGB5_n4hUOhgRGd3kyjlG8_7B37T0JlU")
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/generate-blog', methods=['POST'])
def generate_blog():
    data = request.get_json()
    if not data or 'topic' not in data:
        return jsonify({"error": "Topic is required."}), 400
    
    topic = data['topic']
    prompt = f"""
    Provide detailed information about: "{topic}".
    
    Write in plain text format only. Do not use any HTML tags, markdown, or special formatting.
    Use simple paragraphs separated by blank lines.
    Be informative and comprehensive.
    """

    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }
    headers = {
        'Content-Type': 'application/json',
        'X-goog-api-key': GEMINI_API_KEY
    }

    try:
        response = requests.post(GEMINI_API_URL, headers=headers, json=payload)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        api_data = response.json()
        
        # Defensive coding: check for the presence of expected keys
        if "candidates" in api_data and api_data["candidates"]:
            candidate = api_data["candidates"][0]
            if "content" in candidate and "parts" in candidate["content"] and candidate["content"]["parts"]:
                blog_content = candidate["content"]["parts"][0].get("text", "")
                
                # Remove any HTML tags that might be present
                clean_content = re.sub(r'<[^>]+>', '', blog_content)
                
                return jsonify({"blog_post": clean_content})

        # If the expected structure is not found, return a detailed error
        error_details = api_data.get("error", {}).get("message", "No content generated or unexpected API response format.")
        return jsonify({"error": f"Failed to generate blog post from API: {error_details}"}), 500

    except requests.exceptions.RequestException as e:
        # Handle network-related errors
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)

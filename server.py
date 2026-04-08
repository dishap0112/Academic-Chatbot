from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os
from dotenv import load_dotenv

# 1. Load the API Key from the .env file
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)
# 2. Allow the React frontend to talk to this server
CORS(app) 

@app.route('/api/chat', methods=['POST'])
def chat_proxy():
    try:
        # Get the history sent by the React frontend
        data = request.json
        history = data.get('history', [])

        # 3. Prepare the request for Google Gemini
        # We use the raw REST API here so it mimics your JS logic perfectly
        model_name = "gemini-flash-latest"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        
        payload = {
            "contents": history,
            "generationConfig": {
                "maxOutputTokens": 1000,
                "temperature": 0.7
            }
        }

        # 4. Send to Google (The "Fetch" equivalent in Python)
        response = requests.post(
            url, 
            json=payload, 
            params={"key": API_KEY}, 
            headers={"Content-Type": "application/json"}
        )

        # 5. Check for errors
        response.raise_for_status() # Crashes if Google returns an error (400/500)
        
        # 6. Send the exact Google JSON back to React
        return jsonify(response.json())

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Runs on http://localhost:5000 by default
    app.run(port=5000, debug=True)
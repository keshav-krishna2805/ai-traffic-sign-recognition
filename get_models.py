import requests, os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
models = requests.get('https://generativelanguage.googleapis.com/v1beta/models?key=' + api_key).json()['models']
with open('models_utf8.txt', 'w', encoding='utf-8') as f:
    for m in models:
        if 'generateContent' in m.get('supportedGenerationMethods', []):
            f.write(m['name'] + '\n')

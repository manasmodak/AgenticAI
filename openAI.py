from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
openai = OpenAI()

google_api_key = os.getenv('GOOGLE_API_KEY')

content = "list out top 10 world's greatest invention, and just add only one line as " \
"description after each invention"
messages = [{"role": "user", "content": content}]

gemini = OpenAI(api_key=google_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
model_name = "gemini-2.5-flash"

response = gemini.chat.completions.create(model=model_name, messages=messages)
answer = response.choices[0].message.content

print(answer)





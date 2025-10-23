from dotenv import load_dotenv
from openai import OpenAI
import os

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
openai = OpenAI()

# Retrieve Google API key from environment variables
google_api_key = os.getenv('GOOGLE_API_KEY')

# Define the content for the chat completion
content = "list out top 10 world's greatest invention, and just add only one line as " \
"description after each invention"

# Create messages for the chat completion
messages = [{"role": "user", "content": content}]

# Initialize Gemini client with Google API key and base URL
gemini = OpenAI(api_key=google_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
# Specify the model name
model_name = "gemini-2.5-flash"

# Create chat completion request
response = gemini.chat.completions.create(model=model_name, messages=messages)

# Extract and print the answer from the response
answer = response.choices[0].message.content
print(answer)





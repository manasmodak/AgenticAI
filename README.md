# Google Gemini AI API Integration with OpenAI API Support

This Python script demonstrates how to integrate the Google Gemini AI API using OpenAI API support. The script is designed to interact with the Gemini AI model to generate a chat completion based on user-defined content. Below is a detailed explanation of the script and its components.

---

## Prerequisites

Before running this script, ensure you have the following:

1. **Python Installed**: Python 3.7 or higher is recommended.
2. **Required Libraries**: Install the following Python libraries:
   - `python-dotenv`
   - `openai`
3. **Google API Key**: Obtain a valid Google API key to access the Gemini AI API.
4. **Environment File**: Create a `.env` file in the same directory as the script to securely store your Google API key.

---

## File Structure

```
AgenticAI/
├── openAI.py       # The main Python script
├── .env            # Environment file (not included in the repository)
```

---

## Script Explanation

### 1. **Environment Variables**

The script uses the `python-dotenv` library to load environment variables from a `.env` file. This ensures sensitive information, such as API keys, is not hardcoded into the script.

```python
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Retrieve Google API key from environment variables
google_api_key = os.getenv('GOOGLE_API_KEY')
```

- **`.env` File Example**:
  ```
  GOOGLE_API_KEY=your_google_api_key_here
  ```

### 2. **OpenAI Initialization**

The script initializes the OpenAI client. This is a placeholder for OpenAI API support.

```python
from openai import OpenAI

# Initialize OpenAI client
openai = OpenAI()
```

### 3. **Content Definition**

The content for the chat completion is defined as a string. In this example, the script asks for the top 10 greatest inventions with a one-line description for each.

```python
content = "list out top 10 world's greatest invention, and just add only one line as description after each invention"

# Create messages for the chat completion
messages = [{"role": "user", "content": content}]
```

### 4. **Gemini Client Initialization**

The Gemini client is initialized using the Google API key and the base URL for the Gemini API. The model name is specified as `gemini-2.5-flash`.

```python
# Initialize Gemini client with Google API key and base URL
gemini = OpenAI(api_key=google_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

# Specify the model name
model_name = "gemini-2.5-flash"
```

### 5. **Chat Completion Request**

The script sends a chat completion request to the Gemini API and retrieves the response.

```python
# Create chat completion request
response = gemini.chat.completions.create(model=model_name, messages=messages)

# Extract and print the answer from the response
answer = response.choices[0].message.content
print(answer)
```

- **Response Handling**: The script extracts the content of the first choice in the response and prints it to the console.

---

## How to Run the Script

1. Clone the repository or download the script.
2. Navigate to the directory containing the script.
3. Install the required libraries:
   ```bash
   pip install python-dotenv openai
   ```
4. Create a `.env` file and add your Google API key:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```
5. Run the script:
   ```bash
   python openAI.py
   ```

---

## Notes

- Ensure your `.env` file is included in your `.gitignore` file to prevent sensitive information from being pushed to the repository.
- The script assumes the Google Gemini API is compatible with the OpenAI client. Adjustments may be needed based on the actual API specifications.

---

## Example Output

When the script is executed successfully, it will print the top 10 greatest inventions with a one-line description for each. For example:

```
1. The Wheel: Revolutionized transportation and machinery.
2. The Printing Press: Enabled mass communication and education.
...
10. The Internet: Connected the world like never before.
```

---

## Troubleshooting

- **Invalid API Key**: Ensure your Google API key is correct and has the necessary permissions.
- **Missing Libraries**: Install the required libraries using `pip`.
- **Environment Variables Not Loaded**: Verify the `.env` file is in the correct directory and properly formatted.

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Author

**Manas Modak**

For any questions or feedback, feel free to reach out!

---
from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
# Initialize Gemini model

model = init_chat_model("google_genai:gemini-3.5-flash-lite")

# Send a message
response = model.invoke("Give me something about Jaipur")

# Print response
print(response.content)
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# SEC API Key
SEC_API_KEY = os.getenv("SEC_API_KEY")

# TogetherAI API Key
TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")

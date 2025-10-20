from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Retrieve GitHub token
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

if not GITHUB_TOKEN:
    raise ValueError("GitHub token not found!")

print("GitHub token loaded successfully.")
# from google import genai
# import os
#
# _client = None
#
# def get_client():
#     global _client
#     if _client is None:
#         api_key = os.getenv("GEMINI_API_KEY")
#         if not api_key:
#             raise ValueError("GEMINI_API_KEY not found in environment variables")
#         _client = genai.Client(api_key=api_key)
#     return _client
#
# def generate_study_plan(prompt: str) -> str:
#     client = get_client()
#     response = client.models.generate_content(
#         model="models/gemini-2.5-flash",
#         contents=prompt
#     )
#     return response.text
#




# gemini_service.py
from google import genai  # Correct import for genai
import os

_client = None

def get_client():
    global _client
    if _client is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        _client = genai.Client(api_key=api_key)  # Instantiate Client with API key
    return _client

def generate_study_plan(prompt: str) -> str:
    client = get_client()
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",  # Correct model name
        contents=prompt
    )
    return response.text  # Return the generated text

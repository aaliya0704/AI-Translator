import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


# This function is called when we test in the terminal if the api key is missing, using this command:
# python -c "from src.config import get_api_key; get_api_key(); print('API key loaded successfully!')" -> here the get_api_key() retrieves the api key
def get_api_key():
    if (
        not OPENAI_API_KEY
    ):  # if the OPENAI_API_KEY is not found python raises a value error
        raise ValueError(
            "OPENAI_API_KEY Key is missing, please chaeck your .env file"
        )  # Else -> key is found -> the key is returned to whoever called this get_api_key()
    return OPENAI_API_KEY


# we import this get_api_key() function in the translator.py file, so that translator.py can retrieve the API key by calleing this function, and without directly accessing the .env file.
# earlier we had imported the Ordinary python variable storing the API key, from config.py into converter.py, so that comverter .py can retrieve the API key without accessing the .env file.

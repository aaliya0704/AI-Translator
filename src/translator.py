
# importing the OpenAI class form the openai package, later we will create an object by calling the OpenAI class constructor
from src.config import get_api_key
from src.logger import logger

from openai import (
    OpenAI,
    APIConnectionError,  # The SDK cannot establish a connection or communicate successfully to the API server
    APIStatusError, # Other unsuccessful HTTP status responses
    AuthenticationError,  # API authentication fails
    BadRequestError,  # The server rejects an invalid request
    RateLimitError,  
    OpenAIError  # General SDK error not already handled above
)

# creating the openai object by calling the OpenAI class contructor. We pass the API key in the constructor which creates an object (instance) of the OpenAI class -> then store that object in the client variable
client = OpenAI(api_key=get_api_key())

# now we select the openai model:
MODEL = "gpt-6-luna"
# when we make the API request we will pass this MODEL to the API server
# we also check if python can initialize the client (initializing means whether python can assign the created object to the client variable), with this command in the terminal:
# python -c "from src.translator import client; print(type(client).__name__)" -> returns OpenAI (sucessful)
# This test only initialises the local client. It does not send an API request or consume your credits.

# now w are done with OpenAI client initialisation

# Specifying the languages to be supported by our translator in a python dictionry:
SUPPORTED_LANGUAGES ={
    "french": "French",
    "spanish": "Spanish",
    "german": "German"
}

# now we define a funtion for translating any english text into one of the specified languages in our "SUPPORTED_LANGUAGES" Dictionary:
# user would type a text in english and the text will be converted into the language that the user specifies in the terget_language variable (if it is supported language)

# Function to translate the "text" into -> "target_language"
def translate_text(text:str, target_language:str) -> str: # passing the english text(indicating it will accept only a string value) and the target_language parameter and indicating that it only accepts string inputs:
    # text:str -> this is a type hint
    # -> str is also a type hint. this -> str at the end indicates that the function is supposed to return a string
    # test is the variable that will store the string that the user will type in English
    # target_language is the language in which the user wants his text to be converted (one of the 3 languages)
    # 1. VALIDATING THE INPUT TEXT:
    if not isinstance(text, str) or not text.strip(): # if the input text is not a string or if the string is empty/has only white spaces -> returns  value error:
        raise ValueError("Please  provide valid text to translate")

    # 2. VALIDATING THE TARGET_LANGUAGE:
    if not isinstance(target_language, str): # if the target language is not a string
        raise ValueError("the target language must be a string")

    # the dictionary SUPPORTED_LANGUAGES contains a bunch of languages to choose from, so based on what language language the user wants we will retrieve that language using the specified key associated to that language value.
    # the target_langauge entered by the user may not be in a good form, so we remove any whitespaces (at the start and end of the target_language) and convert the resulting text to lowercase, so that it becomes compatible with each "key" of the dictionary, as the keys are written in lowercase -> now that we have a clean target_language text we pass it as a key to the geit() which retrieve its value from the dictionary -> storing that value back inside the target_language variable:
    target_language = SUPPORTED_LANGUAGES.get(target_language.strip().lower())
    # if the user migt have entered some target_language that is not a supported language, so .get() will not find the specified cleaned target_language in the dictionary, so it will return None.

# now we check if the resulting target_language conatins None or a valid text string:
    if target_language is None:
        raise ValueError("Unsupported language. Choose from French, Spanish, or German")    
    # Otherwise if the target_language matches one of the 3 dictionary languages: we will get ready to translate that target_language into English and Print the log message:
    logger.info("Translaiting Text into %s...", target_language)

    # sending the translation request to OpenAI:
    # before sending the request always enclise it inside the try block to prevent the program crashout
    try: # ecnclosing the request inside the try block so that if any error occurs during the request sending process, try block will raise an exception and oass the error to the except block to handle it.

        response = client.responses.create( # client has responses resource -> responses resources -> has client() provided by the response API
            model=MODEL, # Here we're giving the model two different pieces of information: instructions and input
            instructions=( # instructions tells the model HOW to perform the task -> this tells the model how to workout the text and the translation process
                f"You are a professional translator. "
                f"Translate the users text into {target_language}. "
                f"Preserve the original meaning, tone, and format. "
                f"Return only the translated text."

            ),
            input=text, # input tells the model WHAT to work on -> this has the text which is to be translated into the target_language
            max_output_tokens=500
        )
    # here is what happened so far:
    # the responses resource provided by the client has given our python application the access to the create()
    # python calls this create() with the model, input, instruction, and the no. of max tokens.
    # the create() prepares an API request to be send to the OpenAI server.
    # the python SDK handles the task of sending the API request to the OpenAI Server -> it sends it as an HTTP request to the Server.
    # Responses API recieves the http request at the OpenAI server
    # it gives the instructions and the input to the MODEL, and the model generates the output -> that is, the model translates the text into target_language following the instructions.
    # Responses API sends the outsput as an HTTP response back to the SDK
    # SDK converts it into a standard python response object and hands it over to create()
    # create() returns the object to the place from where it was called.
    # we assign this response object to a "response" variable

# This response object has many details related to the API, so now we extract only the translated output returned by the model:
        translation = response.output_text.strip() # -> remove any empty spaces from the translated text and store it in a new "translation" variable
        logger.info("Translation completed successfully.")
        return translation # this is what finally is to be returned by the function translate_text() to whichever part of our Python application that called translate_text()
    # if no errors occur the try block is executed smoothly and no exception is raised, but in case of an exception we must handle it using several specific handlers.
    # now we will address all the kinds of errors being raised by the try block, using the imports we made earlier:
    except AuthenticationError as error:
        # now we log this error
        logger.error("OpenAI authentication failed: %s", error)
        # this catches an AuthenticationError and raises a RuntimeError instead.
        raise RuntimeError( # the error is converted into a RuntimeError
            "Authentication failed. please check your API key"
        ) from error

    except RateLimitError as error:
        logger.error("OpenAI rate limit or quote error: %s", error)
        # catches an RateLimitError and raises a RuntimeError instead.
        raise RuntimeError(
            "API Rate limit or quota exceeded. Check your API usage "
        ) from error

    except APIConnectionError as error:
        logger.error("Could not connect to OpenAI: %s", error)
        raise RuntimeError(
            "Unable to connect to OpenAI. Check your internet connection."
        ) from error

    except BadRequestError as error:
        logger.error("Invalid API request: %s", error)
        raise RuntimeError(
            "The API rejected the request. PLease check the input"
        ) from error
    
    except APIStatusError as error:
        logger.error("OpenAI API returned HTTP %s: %s", error.status_code, error)
        raise RuntimeError(
            f"OpenAI API request failed with status code "
            f"{error.status_code}"
        ) from error

    except OpenAIError as error:
        logger.error("Unexpected OpenAI SDK error: %s", error)
        raise RuntimeError(
            "An Unexpected OpenAI API error occured."
        ) from error

    # the reason why we put all specific exceptions handlers before the general OpenAIError handler is that the specific exception handlers can deal with known situations. If we put the general handler first, it could catch an exception before the specific handlers get a chance to handle their respective errors.


if __name__ == "__main__": # this is where the program starts from  -> python has honoured translator.py as the main module, so this condition satisfies and the if block executes
    sample_text = "Good morning. How are you?" # as soon as  the program starts we display the sample text as the user is supposed to type Here, we create a variable called sample_text and assign an English sentence to it -> Its purpose is to provide sample input for testing our translation function.

    # right after this we call the translate_text() to show what will be returned when he types the text in english.
    result = translate_text(sample_text, "German") # just like we passed a sample text, we will aslo pass a sample supported language -> lets say "French"
    # printing the result:
    print("Here is the translation")
    print(result)
    # here as soon as we called the translate_text() function -> pythin checks if the sample text and the entered Lnaguage are both strings and are not empty -> after ensuring this python will send a request to the OpenAI API with the sample text and the instructions to be used by the model to translate that sample text into French -> that translated text along with other details are stored in the response object -> we then extract only the translated text from the response and store it in the translation variable -> that translation variable is then printed as a result.

    # we run this file as :  python -m src.translator
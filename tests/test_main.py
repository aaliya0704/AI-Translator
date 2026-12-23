from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from pathlib import Path
# this is a test and we dont need to run it in the browser so we use AppTest, which allows us to simulate the execution of our app through python
APP_PATH = Path(__file__).resolve().parents[1] / "src" / "main.py" # here we specify the path of the file that AppTest should execute


# TEST 1 — INITIAL APPLICATION RENDERING

def test_app_renders_successfully():
    app = AppTest.from_file(APP_PATH).run() # we run the file specified at the APP_PATH and -> the instance of the running app is stored in app object
    assert not app.exception  # app.extensions contains all the exceptions captured during the app's execution
    # we check if there is no exception -> test continues -> if there is even one excption the test fails
    assert  app.title[0].value == "🌍 AI Translator"
    assert app.subheader[0].value == "English Input"
    assert app.subheader[1].value == "Translation Result"

    assert app.info[0].value == (
        "Your translated text will appear here."
    )


# TEST 2 — SUCCESSFUL TRANSLATION

def test_successful_translation():

    with patch(
        "src.translator.translate_text",
        return_value="Bonjour, comment allez-vous?"
    ) as mock_translate:
# here patch has temporarily replaced the translate_text funcion with the mock_translate function which is a mock object. -> so during the test when this translate_text() is called python actually calls the mock_translate() and returns the specific text.
        
        # once the pacth performs its task we start the app execution:
        app = AppTest.from_file(APP_PATH).run()

        # In out frontend, we have created 2 text areas:
        # The english input text area -> this area is at index [0]
        # the translation output text area -> this area is at index [1]
        app.text_area[0].set_value("Good morning. How are you?")
        app.selectbox[0].select("French") # here we have selected the first language which is "French"
        # simulating clicking the submit button after simulating the target language and the translation text 
        app.button[0].click().run() # here we are simulating clicking the first button -> the first button is the translate button -> then we rerun the application

        mock_translate.assert_called_once_with(
            "Good morning. How are you?",
            "French"
        )         # the test will fail if either of the 2 things dont happen

        assert app.text_area[1].value == (
            "Bonjour, comment allez-vous?"
        ) # we check if the value of the 2nd test area is exactly as specified

        assert app.success[0].value == (
            "Translation completed successfully!"
        ) # verifying that this successful message appears
        assert not app.exception # now we see if there are any exceptions caught so far


# TEST 3 — EMPTY INPUT VALIDATION

def test_empty_input_validation():
    with patch(
        "src.translator.translate_text",
        side_effect=ValueError(
            "Please provide valid text to translate."
        )
    ) as mock_translate:

        app = AppTest.from_file(APP_PATH).run()
        app.button[0].click().run()
        # here we are not simulating any target languag or text selection and directly click the submitting button

        mock_translate.assert_called_once_with("", "French")
        assert app.error[0].value == (
            "Please provide valid text to translate."
        )
        assert not app.exception

# TEST 4 — API ERROR HANDLING

def test_api_error_handling():
    # When an API connection fails, you catch the original APIConnectionError and raise a RuntimeError:
    with patch(
        "src.translator.translate_text",
        side_effect=RuntimeError(
            "Unable to connect to OpenAI. "
            "Check your internet connection."
        )
    ):

        # since a widget has been clicked we rerun the app again from the specified APP_PATH and store the running instance in app:
        app = AppTest.from_file(APP_PATH).run()

        # Simulating some englisk text in the input text area -> whcih is text_area[0] of the app:
        app.text_area[0].set_value("Hello")

        # Simulating clicking the Submit button:
        app.button[0].click().run()

        # verifying that the error is displayed with this specified value:
        assert app.error[0].value == (
            "Unable to connect to OpenAI. "
            "Check your internet connection."
        )

        # checking if there are no exceptions raised so far -> if this condition satisfies -> test passes.

# TEST 5 -> CLEAR BUTTON FUNCTIONALITY

def test_clear_button():

    # patch replaces the translate_text() with a mock object temporraily:
    with patch(
        "src.translator.translate_text",
        return_value="Bonjour"
    ):

    # re running the app after patching is done
        app = AppTest.from_file(APP_PATH).run()

        # Entering the english text in the input text area at index [0]:
        app.text_area[0].set_value("Hello")

        # simulating clicking the submit button:
        app.button[0].click().run()

        # confirming that the translation was genearted ain the output area at index [1]:
        assert app.text_area[1].value == "Bonjour"  # if this condition is true -> test passes

        # Simulating clicking the clear button:
        app.button[1].click().run()

        # confirming that the input text_area[0] is cleared:
        assert app.text_area[0].value == ""

        # confirming that the initial message is displayed again:
        assert app.info[0].value == (
            "Your translated text will appear here."
        )

        # Confirming that the application has no exceptions so far:
        assert not app.exception


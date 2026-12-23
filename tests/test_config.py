# TEST 1 -> API CONFIGURATION TESTING:
# testing if our application can handle missing API credentials

# Here we test what happens if the OPENAI_API_KEY is missing
import pytest
import src.config as config


# monkeypatch is a pytest fixture that lets us temporarily modify something during a test.

def test_missing_api_key(monkeypatch):

    # Now we temporarily:
    # access the config mocule we imported -> access its OPENAI_API_KEY -> change its value to None
    monkeypatch.setattr(config, "APIKEY_OPEN_AI", None)

    # now since the openai api key has been changed temporarily we run our pytest to see if it validates the get_api_key() of config.py and raises a Value error due to the missing api key. if it does -> test passes:
    with pytest.raises(
        ValueError,
        match="APIKEY_OPEN_AI Key is missing, please chaeck your .env file"
    ):
        config.get_api_key()


# TEST 2 -> TESTING VALID API KEY:
# CHECKING OF THE API KEY actually exists then does the get_api_key() function return correctly:

# we replace the OPENAI_API_KEY with a dummy key:
def test_valid_api_key(monkeypatch):
    monkeypatch.setattr(
        config,
        "APIKEY_OPEN_AI",
        "test_api_key"
    )
    result = config.get_api_key()
    assert result == "test_api_key"

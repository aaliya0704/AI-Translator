from src.logger import logger


def test_logger_records_info_message(caplog):

    with caplog.at_level("INFO", logger=logger.name):

        logger.info("Test log message")

    assert "Test log message" in caplog.text


def test_logger_records_error_message(caplog):

    with caplog.at_level("ERROR", logger=logger.name):

        logger.error("Test error message")

    assert "Test error message" in caplog.text
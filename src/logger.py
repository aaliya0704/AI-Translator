import logging
import os

# creating a log fle we want the msgs to be displayed in
os.makedirs(
    "logs", exist_ok=True
)  # this creates a logs directory if it already does not exist. without "exist_ok=True' pythin raises a FileExistsError if the folder already exists

# Now we configure logging level, logging format, and logging handlers using the basicConfig():
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[  # a handler handles where the log messages should be sent
        # FileHandler -> this handler sends the log messages to any specified file
        # StreamHandler -> this handler sends the log messages to the terminal
        logging.FileHandler(
            "logs/app.log", encoding="utf-8"
        ),  # this creates a file handler that sends/writes log messages into a file named "app.log" located inside the logs directory
        logging.StreamHandler(),  # This creates a StreamHandler that sends log messages to the terminal
    ],  # now the same log message will be displayed in both the app.log file and the terminal
)
logger = logging.getLogger(
    __name__
)  # this creates a logger object using the getLogger() of the logging module. THis logger object is then stored inside a variable named "logger". we use this logger object to generate log messages for the module/file which imports this logger. we import this logger in required files So that when that file wants to generate a log or record any events, it uses this logger object like this -> logger.INFO("Message!")
# The __name__ variable is evaluated in the file where getLogger() is called
# A logger generates log records, while handlers determine where those records are sent.

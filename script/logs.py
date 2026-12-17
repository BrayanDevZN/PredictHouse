import logging
import sys
from functools import partialmethod

SUCCESS = 25  # entre INFO (20) e WARNING (30)
logging.addLevelName(SUCCESS, "SUCCESS")


class Logger(logging.Logger):
    success = partialmethod(logging.Logger.log, SUCCESS)


logging.setLoggerClass(Logger)
logger = logging.getLogger("predicthouse")
logging.setLoggerClass(logging.Logger)
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(filename)s:%(lineno)d | %(message)s",
            datefmt="%H:%M:%S",
        )
    )
    logger.addHandler(handler)

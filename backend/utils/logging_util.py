import sys
import logging

logger = logging.getLogger("app")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.DEBUG)

formatter = logging.Formatter('[%(asctime)s] - [%(levelname)s] - %(message)s')
console_handler.setFormatter(formatter)

logger.addHandler(console_handler)

def logInfo(httpMethod, fileName, message):
    logger.info(f"[{httpMethod}][{fileName}] {message}")

def logWarn(httpMethod, fileName, message):
    logger.warning(f"[{httpMethod}][{fileName}] {message}")

def logError(httpMethod, fileName, message):
    logger.error(f"[{httpMethod}][{fileName}] {message}")
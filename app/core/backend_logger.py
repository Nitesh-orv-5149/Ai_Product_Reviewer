import logging

logger = logging.getLogger("backend_logger")
logger.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter("%(asctime)s || %(levelname)s || %(message)s"))

logger.addHandler(console_handler)
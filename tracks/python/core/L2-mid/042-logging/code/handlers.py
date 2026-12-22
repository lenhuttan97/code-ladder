import logging
import os
import tempfile

from app_logging import configure

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "app.log")
    configure(path)
    logger = logging.getLogger("shop")
    logger.debug("cart loaded")
    logger.error("payment failed")
    logging.shutdown()
    with open(path, encoding="utf-8") as file:
        lines = file.read().splitlines()
    print("in file:", [line.split(" ", 2)[2] for line in lines])

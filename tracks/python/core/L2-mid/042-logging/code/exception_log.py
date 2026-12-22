import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logger = logging.getLogger(__name__)


def parse_price(text):
    try:
        return int(text)
    except ValueError:
        logger.exception("bad price text=%r, using 0", text)
        return 0


print("result:", parse_price("12k"))

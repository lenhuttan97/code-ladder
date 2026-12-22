import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logger = logging.getLogger(__name__)


def import_rows(rows):
    imported = 0
    for number, row in enumerate(rows, start=1):
        try:
            int(row)
        except ValueError:
            logger.warning("skipped row=%d value=%r", number, row)
            continue
        imported += 1
    logger.info("import finished imported=%d skipped=%d", imported, len(rows) - imported)
    return imported


import_rows(["10", "x", "30"])

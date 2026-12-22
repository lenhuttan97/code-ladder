import logging
import sys

logger = logging.getLogger("fresh")
print("level before configuration:", logging.getLevelName(logger.getEffectiveLevel()))
logger.info("this line is lost")

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s", stream=sys.stdout)
logging.basicConfig(level=logging.DEBUG, format="SECOND %(message)s")
logger.debug("still hidden: the second basicConfig did nothing")
logger.info("visible")

extra = logging.StreamHandler(sys.stdout)
logger.addHandler(extra)
logger.info("printed twice")


class Expensive:
    def __str__(self):
        print("  (building text)")
        return "report"


logger.removeHandler(extra)
logger.debug("lazy %s", Expensive())
logger.debug(f"eager {Expensive()}")

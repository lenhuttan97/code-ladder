import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
logger = logging.getLogger("shop.orders")


def place_order(order_id, quantity):
    logger.debug("checking order %s", order_id)
    if quantity > 100:
        logger.warning("large order id=%s quantity=%d", order_id, quantity)
    logger.info("order placed id=%s", order_id)


place_order("A1", 3)
place_order("A2", 500)

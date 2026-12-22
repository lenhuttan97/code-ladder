"""Solutions for the exercises."""
import json
import logging
import re


class RedactFilter(logging.Filter):
    """Hide values that follow password= or token=."""

    _SECRET = re.compile(r"\b(password|token)=\S+", re.IGNORECASE)

    def filter(self, record):
        record.msg = self._SECRET.sub(r"\1=***", record.getMessage())
        record.args = ()
        return True


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"level": record.levelname, "logger": record.name, "message": record.getMessage()}
        if record.exc_info:
            data["error"] = record.exc_info[0].__name__
        return json.dumps(data, ensure_ascii=False)


def charge(gateway, order_id, logger):
    """Log a failure once, where it is handled."""
    try:
        gateway(order_id)
    except ConnectionError:
        logger.exception("charge failed order_id=%s", order_id)
        return False
    logger.info("charged order_id=%s", order_id)
    return True

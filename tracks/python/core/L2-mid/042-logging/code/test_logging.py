import io
import json
import logging
import unittest

from you_do import JsonFormatter, RedactFilter, charge


class LoggingTest(unittest.TestCase):
    def setUp(self):
        self.stream = io.StringIO()
        self.handler = logging.StreamHandler(self.stream)
        self.logger = logging.Logger("test")
        self.logger.addHandler(self.handler)

    def test_redact(self):
        self.handler.addFilter(RedactFilter())
        self.logger.info("login user=%s password=%s", "lan", "s3cret")
        self.assertEqual(self.stream.getvalue(), "login user=lan password=***\n")

    def test_json(self):
        self.handler.setFormatter(JsonFormatter())
        self.logger.info("xin chào %s", "Lan")
        self.assertEqual(json.loads(self.stream.getvalue()),
                         {"level": "INFO", "logger": "test", "message": "xin chào Lan"})

    def test_charge(self):
        logger = logging.getLogger("charge")

        def broken(order_id):
            raise ConnectionError("down")

        with self.assertLogs(logger, "INFO") as captured:
            self.assertFalse(charge(broken, "A1", logger))
            self.assertTrue(charge(lambda order_id: None, "A2", logger))
        self.assertEqual([record.levelname for record in captured.records], ["ERROR", "INFO"])
        self.assertIsNotNone(captured.records[0].exc_info)


if __name__ == "__main__":
    unittest.main()

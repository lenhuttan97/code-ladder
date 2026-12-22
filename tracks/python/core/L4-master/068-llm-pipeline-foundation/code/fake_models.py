# module: stand-ins for the real model.
from pipeline import TextModel


class KeywordModel(TextModel):
    """Good enough to be a baseline: no model should score below it."""

    def complete(self, system, message):
        text = message.lower()
        if "refund" in text or "money back" in text:
            return '{"label": "refund"}'
        if "late" in text or "where is" in text:
            return '{"label": "delivery"}'
        return '{"label": "other"}'


class ScriptedModel(TextModel):
    """Replies in order; an exception in the list is raised."""

    def __init__(self, *replies):
        self._replies = list(replies)
        self.calls = 0

    def complete(self, system, message):
        self.calls += 1
        reply = self._replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply

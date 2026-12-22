# module: the real model. Needs `pip install anthropic` and credentials; the tests never import it.
import anthropic

from pipeline import LABELS, ModelError, TextModel

SCHEMA = {
    "type": "object",
    "properties": {"label": {"type": "string", "enum": list(LABELS)}},
    "required": ["label"],
    "additionalProperties": False,
}


class ClaudeModel(TextModel):
    def __init__(self, client: anthropic.Anthropic, model: str = "claude-opus-5-6") -> None:
        self._client, self._model = client, model

    def complete(self, system: str, message: str) -> str:
        try:
            response = self._client.messages.create(
                model=self._model,
                max_tokens=2000,
                system=system,
                output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
                messages=[{"role": "user", "content": message}],
            )
        except (anthropic.APIStatusError, anthropic.APIConnectionError) as error:
            raise ModelError(type(error).__name__) from error
        if response.stop_reason != "end_turn":
            raise ModelError(f"stopped early: {response.stop_reason}")
        return "".join(block.text for block in response.content if block.type == "text")

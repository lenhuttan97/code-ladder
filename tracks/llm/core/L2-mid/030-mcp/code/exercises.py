"""Solutions for the You Do exercises."""


def to_model_tools(mcp_tools, allowed):
    """Model tool definitions for the allowed MCP tools, sorted by name."""
    return [
        {"name": t.name, "description": t.description, "input_schema": t.input_schema}
        for t in sorted(mcp_tools, key=lambda t: t.name)
        if t.name in allowed
    ]


def undescribed(mcp_tools):
    """Tools whose description is too short to tell a model when to use them."""
    return [t.name for t in mcp_tools if len((t.description or "").split()) < 5]


def result_text(result):
    """All text blocks of a tool result, one per line."""
    return "\n".join(c.text for c in result.content if c.type == "text")

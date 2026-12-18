# Minimal MCP-style helper

This is a lightweight sketch, not a full production MCP server.

It can be turned into a proper MCP server (using the official `mcp` Python SDK or equivalent) that exposes:

- `list_modes`
- `get_mode_help`
- `get_system_prompt_fragment(mode)` (requires extracting the big system_instruction blocks)

For now it serves as a starting point and documentation of the intended tool surface.

To run a real MCP server you would typically:

```bash
pip install mcp
# then implement Server + tools that read from ../templates and ../references
```

See the official Model Context Protocol docs for the current recommended Python/Node patterns.

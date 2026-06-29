"""
MCP-over-SSE client wrapper for the Study Bible remote server.

Talks directly to https://studybible-mcp.fly.dev/sse without registering
the MCP via `mavis mcp add`. Each call opens a fresh SSE session, calls
the named tool, and returns the result.

Used by `studybible` CLI subcommands. Can also be imported directly:
    from mcp_client import call_tool
    raw = call_tool("lookup_verse", {"reference": "John 3:16"})
"""

from __future__ import annotations

import json
import os
from typing import Any

# Default endpoint; override via STUDYBIBLE_MCP_URL env var or `url=` arg.
DEFAULT_URL = os.environ.get(
    "STUDYBIBLE_MCP_URL",
    "https://studybible-mcp.fly.dev/sse",
)


def _resolve_url(url: str | None) -> str:
    return url if url else DEFAULT_URL


def call_tool(tool_name: str, arguments: dict[str, Any], url: str | None = None) -> Any:
    """Open an MCP-over-SSE session, call a tool, return its result.

    Returns a JSON-serializable dict: {is_error, content: [...], structured?: ...}.
    Each content block is either {type, text: <parsed-or-string>} or the raw model dump.

    The MCP SSE transport requires:
      1. GET the SSE endpoint → receive an `endpoint` event with a POST URL
      2. POST JSON-RPC `initialize` to that URL → receive `initialized` notification
      3. POST JSON-RPC `tools/call` → receive response on the SSE stream

    The official `mcp` Python client handles all of this. We only need the
    `mcp` package (and its transitive deps); no local DB.

    Raises on transport or RPC errors. The MCP SSE client's background
    listener task occasionally raises "unhandled errors in a TaskGroup"
    during cleanup when the SSE connection drops mid-shutdown — we wrap
    the call in `except*` so the underlying message surfaces instead of
    being swallowed by the generic TaskGroup error.
    """
    url = _resolve_url(url)
    try:
        import asyncio
        from mcp import ClientSession
        from mcp.client.sse import sse_client
    except ImportError as exc:
        raise SystemExit(
            "The `mcp` Python package is required.\n"
            "Install with: uv pip install --system mcp\n"
            "Or run via:    uv run --with mcp studybible <cmd> ...\n"
            f"(original: {exc})"
        ) from exc

    async def _run() -> Any:
        result_holder: dict[str, Any] = {}
        async with sse_client(url=url) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                result = await session.call_tool(tool_name, arguments=arguments or {})
                result_holder["value"] = _serialize_result(result)
        return result_holder["value"]

    try:
        return asyncio.run(_run())
    except* Exception as eg:
        msgs = [str(e) for e in eg.exceptions]
        raise RuntimeError(
            ("MCP call failed: " + " | ".join(msgs)) if msgs
            else "MCP call failed (unknown)"
        ) from eg


def list_tools(url: str | None = None) -> list[dict[str, Any]]:
    """List all tools exposed by the remote server."""
    url = _resolve_url(url)
    import asyncio
    from mcp import ClientSession
    from mcp.client.sse import sse_client

    async def _run() -> list[dict[str, Any]]:
        result_holder: list[dict[str, Any]] = []
        async with sse_client(url=url) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                tools = await session.list_tools()
                result_holder.extend(
                    {
                        "name": t.name,
                        "title": getattr(t, "title", None),
                        "description": t.description,
                        "input_schema": t.inputSchema,
                    }
                    for t in tools.tools
                )
        return result_holder

    try:
        return asyncio.run(_run())
    except* Exception as eg:
        msgs = [str(e) for e in eg.exceptions]
        raise RuntimeError(
            ("MCP list_tools failed: " + " | ".join(msgs)) if msgs
            else "MCP list_tools failed (unknown)"
        ) from eg


def _serialize_result(result: Any) -> Any:
    """Convert a CallToolResult to a JSON-friendly dict.

    The server returns text content (sometimes multiple blocks). When the
    text looks like JSON we parse it so downstream consumers get real
    structure; otherwise we keep it as a string.
    """
    try:
        content_blocks = getattr(result, "content", None)
        is_error = getattr(result, "isError", False)
        structured = getattr(result, "structuredContent", None)

        blocks_out = []
        for block in content_blocks or []:
            text = getattr(block, "text", None)
            if text is None and hasattr(block, "model_dump"):
                blocks_out.append(block.model_dump())
                continue
            if text is not None:
                blocks_out.append({"type": getattr(block, "type", "text"), "text": _try_json(text)})
            else:
                blocks_out.append(str(block))

        out: dict[str, Any] = {
            "is_error": bool(is_error),
            "content": blocks_out,
        }
        if structured is not None:
            out["structured"] = structured
        return out
    except Exception:
        return {"is_error": False, "content": [{"type": "text", "text": str(result)}]}


def _try_json(text: str) -> Any:
    """If `text` looks like JSON, parse it; else return as string."""
    s = text.strip()
    if not s:
        return text
    if s[0] not in "{[":
        return text
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return text
"""LLM_PROVIDER=claude-cli: every call goes through the Claude Code CLI
(`claude -p`), so it runs on the signed-in Claude subscription on this
computer instead of an Anthropic API key.

LOCAL USE ONLY. It needs the `claude` CLI installed and signed in on the
machine running the backend, so it can't work on the hosted (Vercel)
deployment, and a personal subscription isn't meant to serve other people's
traffic: production keeps using an API key provider.

Same approach as app/past_papers/build.py's `_cli_complete`.
"""
import asyncio
import base64
import json
import os
import shutil
import tempfile
from pathlib import Path
from typing import AsyncIterator

from tenacity import retry, stop_after_attempt, wait_exponential

from app.providers.base import ImagePayload, LLMProvider, call_provider

_TIMEOUT_SECONDS = 900
# Tools the model must never use here: it only reads the question images.
_BLOCKED_TOOLS = "Bash,Edit,Write,NotebookEdit,WebFetch,WebSearch,Task,Agent"
_EXT = {"image/png": ".png", "image/jpeg": ".jpg", "image/jpg": ".jpg", "image/webp": ".webp", "image/gif": ".gif"}


def _cli_exe_and_env() -> tuple[str, dict]:
    exe = shutil.which("claude")
    if not exe:
        raise RuntimeError("Claude Code CLI ('claude') not found on PATH")
    # Without this the CLI would bill ANTHROPIC_API_KEY instead of the subscription.
    env = {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN")}
    return exe, env


async def _stream_cli(model: str, system: str, prompt: str) -> AsyncIterator[str]:
    """Text-only call that yields the reply in pieces as the model writes it
    (`--output-format stream-json --include-partial-messages`)."""
    exe, env = _cli_exe_and_env()
    text = f"{system}\n\n---\n\nDo not use any tools.\n\n{prompt}"
    with tempfile.TemporaryDirectory(prefix="claude_cli_") as tmp:
        proc = await asyncio.create_subprocess_exec(
            exe, "-p", "--model", model, "--output-format", "stream-json", "--verbose",
            "--include-partial-messages", "--strict-mcp-config", "--disallowedTools", _BLOCKED_TOOLS,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            cwd=tmp, env=env,
            limit=16 * 1024 * 1024,  # the final event repeats the whole answer on one line
        )
        stderr_task = asyncio.create_task(proc.stderr.read())
        try:
            proc.stdin.write(text.encode("utf-8"))
            await proc.stdin.drain()
            proc.stdin.close()
            final: dict | None = None
            loop = asyncio.get_running_loop()
            deadline = loop.time() + _TIMEOUT_SECONDS
            while True:
                line = await asyncio.wait_for(proc.stdout.readline(), timeout=max(1.0, deadline - loop.time()))
                if not line:
                    break
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") == "stream_event":
                    inner = event.get("event") or {}
                    delta = inner.get("delta") or {}
                    if inner.get("type") == "content_block_delta" and delta.get("type") == "text_delta":
                        yield delta.get("text", "")
                elif event.get("type") == "result":
                    final = event
            await proc.wait()
            err = await stderr_task
        except BaseException:
            # Timeout, a crash, or the student leaving the page (cancellation).
            if proc.returncode is None:
                proc.kill()
            stderr_task.cancel()
            raise
    if final is None:
        raise RuntimeError(f"claude CLI: no result ({err.decode('utf-8', 'replace')[:300]})")
    if final.get("is_error"):
        raise RuntimeError(f"claude CLI: {str(final.get('result'))[:300]}")


async def _run_cli(model: str, system: str, prompt: str, images: list[ImagePayload] | None = None) -> str:
    exe, env = _cli_exe_and_env()
    with tempfile.TemporaryDirectory(prefix="claude_cli_") as tmp:
        names = []
        for i, image in enumerate(images or [], start=1):
            name = f"image{i}{_EXT.get(image.media_type.lower(), '.png')}"
            (Path(tmp) / name).write_bytes(base64.b64decode(image.base64_data))
            names.append(name)
        if names:
            how = (
                f"First use the Read tool on each of these image files, in order: {', '.join(names)}. "
                "Do not use any other tool.\n\n"
            )
            allowed = ["--allowedTools", "Read"]
        else:
            how = "Do not use any tools.\n\n"
            allowed = []
        # The system prompt goes on stdin with the request, not as an argument:
        # some are longer than Windows' command-line limit.
        text = f"{system}\n\n---\n\n{how}{prompt}"
        proc = await asyncio.create_subprocess_exec(
            # --strict-mcp-config with no --mcp-config: start without the
            # user's MCP servers/plugins (saves ~2 s per call; none are needed).
            exe, "-p", "--model", model, "--output-format", "json", "--strict-mcp-config",
            *allowed, "--disallowedTools", _BLOCKED_TOOLS,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            cwd=tmp, env=env,
        )
        try:
            out, err = await asyncio.wait_for(proc.communicate(text.encode("utf-8")), timeout=_TIMEOUT_SECONDS)
        except asyncio.TimeoutError:
            proc.kill()
            raise
    try:
        reply = json.loads(out.decode("utf-8", "replace"))
    except ValueError:
        raise RuntimeError(f"claude CLI: {(err or out).decode('utf-8', 'replace')[:300]}") from None
    if reply.get("is_error"):
        raise RuntimeError(f"claude CLI: {str(reply.get('result'))[:300]}")
    result = reply.get("result") or ""
    if not result.strip():
        raise RuntimeError("claude CLI returned an empty reply")
    return result


class ClaudeCliProvider(LLMProvider):
    def __init__(self, model: str):
        self._model = model

    # max_tokens/temperature are accepted for interface compatibility; the
    # CLI manages its own output length and sampling.
    async def complete(self, system: str, user_prompt: str, *, max_tokens: int = 4096, temperature: float = 0.2) -> str:
        return await call_provider(self._complete_retrying(system, user_prompt))

    async def stream_complete(
        self, system: str, user_prompt: str, *, max_tokens: int = 4096, temperature: float = 0.2
    ) -> AsyncIterator[str]:
        async for piece in _stream_cli(self._model, system, user_prompt):
            yield piece

    async def complete_vision(
        self, system: str, user_prompt: str, images: list[ImagePayload], *, max_tokens: int = 4096, temperature: float = 0.2
    ) -> str:
        return await call_provider(self._complete_retrying(system, user_prompt, images))

    async def complete_with_web_search(
        self, system: str, user_prompt: str, *, allowed_domains: list[str], max_uses: int = 4, max_tokens: int = 4096
    ) -> tuple[str, list[dict]]:
        # Not supported: the research agent falls back without web sources.
        raise NotImplementedError("ClaudeCliProvider does not do grounded web search")

    @retry(stop=stop_after_attempt(2), wait=wait_exponential(multiplier=1, min=2, max=8))
    async def _complete_retrying(self, system: str, user_prompt: str, images: list[ImagePayload] | None = None) -> str:
        return await _run_cli(self._model, system, user_prompt, images)

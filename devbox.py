# devbox.py
from __future__ import annotations
import os, shutil, sys

TOOLS = ["git", "node", "docker"]

# Added via Cursor Chat: report which provider keys are PRESENT (never print values)
PROVIDER_KEYS = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "PERPLEXITY_API_KEY",
                 "HF_TOKEN", "GOOGLE_API_KEY"]

def python_version() -> str:
    """The running Python version as 'X.Y.Z'."""
    return ".".join(str(v) for v in sys.version_info[:3])

def tools_present() -> dict[str, bool]:
    """{tool: is_on_PATH} for each developer tool we check."""
    return {tool: shutil.which(tool) is not None for tool in TOOLS}

def editor_cli() -> str | None:
    """First available editor CLI ('cursor' or 'code'), else None."""
    return shutil.which("cursor") or shutil.which("code")

def keys_present() -> dict[str, bool]:
    """{ENV_VAR: is_set_and_nonempty}. Only booleans — values are never read."""
    return {key: bool(os.environ.get(key)) for key in PROVIDER_KEYS}
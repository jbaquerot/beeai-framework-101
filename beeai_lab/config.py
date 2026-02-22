"""
beeai_lab/config.py
-------------------
Environment configuration for the BeeAI Lab notebooks.

Mirrors the logic in t1.py but is designed to be imported rather than
run as a standalone script. Loads a .env file (if present) using
python-dotenv, then falls back to already-set environment variables.

Usage in a notebook cell::

    from beeai_lab.config import configure_env
    configure_env()
"""

import logging
import os

logger = logging.getLogger(__name__)


def configure_env(
    *,
    dotenv_path: str | None = None,
    verbose: bool = True,
) -> dict[str, str | None]:
    """Load credentials and return a summary dict of which vars are set.

    Parameters
    ----------
    dotenv_path:
        Explicit path to a .env file. When *None*, python-dotenv searches
        upward from the current working directory.
    verbose:
        Print a confirmation message when the function completes.

    Returns
    -------
    dict
        Keys are environment variable names; values are the current string
        values (or *None* when not set). Secret values are masked.
    """
    # Load .env file – silently does nothing if the file does not exist.
    try:
        from dotenv import load_dotenv

        load_dotenv(dotenv_path=dotenv_path, override=False)
    except ImportError:
        logger.warning("python-dotenv not installed; skipping .env loading.")

    summary = {
        "MISTRAL_API_KEY": _mask(os.environ.get("MISTRAL_API_KEY")),
        "OPENAI_API_KEY": _mask(os.environ.get("OPENAI_API_KEY")),
    }

    if verbose:
        print("Environment configured successfully!")
        for key, value in summary.items():
            status = value if value else "NOT SET"
            print(f"  {key}: {status}")

    return summary


def _mask(value: str | None) -> str | None:
    """Return a masked version of a secret value for display purposes."""
    if not value:
        return None
    if len(value) <= 8:
        return "****"
    return value[:4] + "****" + value[-4:]

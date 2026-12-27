"""Safe rendering helpers for untrusted RSS and generated editorial content."""

import html
from urllib.parse import urlsplit


def publication_is_approved(value: str | None) -> bool:
    """Require an explicit true opt-in before any publishing workflow starts."""
    return isinstance(value, str) and value.strip().lower() == "true"


def validate_source_url(value: str) -> str:
    """Accept only absolute HTTP(S) source links without embedded credentials."""
    if not isinstance(value, str):
        raise ValueError("Source URL must be a string.")

    candidate = value.strip()
    try:
        parsed = urlsplit(candidate)
        # Accessing .port forces urllib to reject malformed and out-of-range ports.
        _ = parsed.port
    except ValueError as exc:
        raise ValueError("Source URL must be a valid absolute HTTP(S) URL without credentials.") from exc

    if (
        parsed.scheme.lower() not in {"http", "https"}
        or not parsed.hostname
        or parsed.username is not None
        or parsed.password is not None
    ):
        raise ValueError("Source URL must be an absolute HTTP(S) URL without credentials.")

    return candidate


def render_blogger_content(article_text: str, source_url: str) -> str:
    """Render plain text as safe HTML; never treat generated text as markup."""
    safe_text = html.escape(str(article_text), quote=True).replace("\n", "<br>\n")
    safe_url = html.escape(validate_source_url(source_url), quote=True)
    return f"""
    <div style="position: relative; width: 100%; max-width: 650px; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 12px rgba(0,0,0,0.15); font-family: sans-serif;">
        <div style="padding: 20px; line-height: 1.6; font-size: 16px;">
            {safe_text}
        </div>
        <div style="margin-top: 15px; padding: 15px; background: #f4f4f4; text-align: center;">
            <a href="{safe_url}" target="_blank" rel="noopener noreferrer" style="display: inline-block; padding: 10px 20px; background: #6001d2; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold;">
                📸 ছবির ওপর ক্লিক করে আসল সংবাদ ও সোশ্যাল মিডিয়া পোস্ট দেখুন
            </a>
        </div>
    </div>
    """

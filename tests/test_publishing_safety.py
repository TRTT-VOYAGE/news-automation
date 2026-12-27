import os
import subprocess
import sys
import unittest
from pathlib import Path

from publishing_safety import publication_is_approved, render_blogger_content, validate_source_url

ROOT = Path(__file__).resolve().parents[1]


class PublishingSafetyTests(unittest.TestCase):
    def test_source_url_accepts_http_and_https(self):
        self.assertEqual(validate_source_url("https://example.com/story"), "https://example.com/story")
        self.assertEqual(validate_source_url("http://example.com/story"), "http://example.com/story")

    def test_source_url_rejects_non_http_schemes_and_relative_urls(self):
        for value in ("javascript:alert(1)", "data:text/html,test", "//example.com/story", "/story"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_source_url(value)

    def test_source_url_rejects_malformed_ports_and_authorities(self):
        for value in ("https://example.com:not-a-port/story", "https://example.com:99999/story", "https://[::1/story"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_source_url(value)

    def test_source_url_rejects_embedded_credentials(self):
        with self.assertRaises(ValueError):
            validate_source_url("https://user:password@example.com/story")

    def test_generated_markup_is_escaped_and_link_is_safe(self):
        rendered = render_blogger_content('<script>alert("x")</script>\nNews & updates', "https://example.com/?a=1&b=2")
        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("News &amp; updates", rendered)
        self.assertIn('href="https://example.com/?a=1&amp;b=2"', rendered)
        self.assertIn('rel="noopener noreferrer"', rendered)

    def test_only_explicit_true_enables_publishing(self):
        for value in (None, "", "false", "0", "yes", " true "):
            with self.subTest(value=value):
                self.assertFalse(publication_is_approved(value))
        self.assertTrue(publication_is_approved("true"))
        self.assertTrue(publication_is_approved("TRUE"))

    def test_missing_approval_exits_before_provider_imports_or_network(self):
        env = {key: value for key, value in os.environ.items() if key != "PUBLISH_APPROVED"}
        result = subprocess.run(
            [sys.executable, str(ROOT / "main.py")],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=5,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("PUBLISH_APPROVED", result.stdout)


if __name__ == "__main__":
    unittest.main()

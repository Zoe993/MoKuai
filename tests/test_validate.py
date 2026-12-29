import os
import tempfile
import unittest

import validate as v


def module(body, arguments=None):
    lines = ["#!name=T", "#!desc=t"]
    if arguments:
        lines.append("#!arguments=" + arguments)
    lines.append("")
    lines.append(body)
    return "\n".join(lines) + "\n"


class PlaceholderHostname(unittest.TestCase):
    def check(self, text):
        v.ERRORS.clear()
        v.WARNINGS.clear()
        with tempfile.NamedTemporaryFile(
                "w", suffix=".sgmodule", delete=False,
                encoding="utf-8") as f:
            f.write(text)
            path = f.name
        try:
            v.validate_file(path, False)
        finally:
            os.unlink(path)
        return list(v.ERRORS)

    def test_dummy_placeholders(self):
        self.assertEqual(v.dummy_placeholders("*.{{{domain}}}"), "*.0")
        self.assertEqual(
            v.dummy_placeholders("example.com:{{{port}}}"),
            "example.com:0")
        self.assertEqual(v.dummy_placeholders("{{{alias}}}"), "0")
        self.assertEqual(v.dummy_placeholders("example.com"),
                         "example.com")

    def test_embedded_placeholder_in_mitm_hostname(self):
        errors = self.check(module(
            "[MITM]\nhostname = %APPEND% *.{{{domain}}}",
            "domain:example.com"))
        self.assertEqual(errors, [])

    def test_placeholder_port_in_mitm_hostname(self):
        errors = self.check(module(
            "[MITM]\nhostname = %APPEND% example.com:{{{port}}}",
            "port:443"))
        self.assertEqual(errors, [])

    def test_placeholder_value_in_host_section(self):
        errors = self.check(module(
            "[Host]\nfoo.example.com = {{{alias}}}",
            "alias:example.com"))
        self.assertEqual(errors, [])

    def test_whole_host_placeholder_still_ok(self):
        errors = self.check(module(
            "[MITM]\nhostname = %APPEND% {{{name}}}",
            "name:example.com"))
        self.assertEqual(errors, [])

    def test_bad_hostname_still_errors(self):
        # The dummy substitution must not mask genuinely bad syntax.
        errors = self.check(module(
            "[MITM]\nhostname = %APPEND% bad!.example.com"))
        self.assertTrue(any("bad MITM hostname" in e for e in errors),
                        errors)

    def test_bad_host_value_still_errors(self):
        errors = self.check(module(
            "[Host]\nfoo.example.com = bad!value"))
        self.assertTrue(any("not an IP, alias" in e for e in errors),
                        errors)


if __name__ == "__main__":
    unittest.main()

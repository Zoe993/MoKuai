"""Offline regression tests; all main() outputs live in temporary directories."""
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import multisource as m


class MultisourceFixesTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="multisource-test-")
        self.previous_cwd = os.getcwd()
        os.chdir(self.temp.name)
        Path("modules").mkdir()
        Path("scripts").mkdir()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(os.chdir, self.previous_cwd)
        self.candidates = [dict(name="mock%d" % i, kind="mock%d" % i,
                                site="test", url="https://example.test/%d" % i,
                                updated="2026-01-01", format="surge")
                           for i in range(100)]
        self.previous = []
        self.results = {}
        self.manual = set()
        self.stderr = io.StringIO()

    @staticmethod
    def module(name, script=None, desc=None):
        text = "#!name=%s\n" % name
        if desc:
            text += "#!desc=%s\n" % desc
        if script:
            return text + ("[Script]\nx = type=http-response, "
                           "pattern=^https://example.test/, script-path=%s\n"
                           % script)
        return text + "[Rule]\nDOMAIN,example.test,REJECT\n"

    def write(self, path, content):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(content, encoding="utf-8")

    def preserve(self, name="preserved", script=None, desc=None):
        output = "modules/%s.sgmodule" % name
        self.write(output, self.module(name, script, desc))
        self.previous.append(dict(name=name, kind=m.kind_key(name),
                                  site="test", url="https://example.test/old",
                                  output=output, updated_at="2026-01-01"))
        return output

    def run_main(self, excluded=()):
        self.write("sources.json", json.dumps(self.previous))
        self.write("exclude.json", json.dumps({"excluded": list(excluded)}))
        self.write("manual-modules.json", json.dumps(list(self.manual)))

        def evaluate(candidate):
            text, extras = self.results.get(
                candidate["name"], (self.module(candidate["name"]), {}))
            return (dict(candidate, coverage=1, score=1, dropped_ratio=0),
                    (text, extras, ""), None)

        with contextlib.ExitStack() as stack:
            stack.enter_context(patch.object(m, "CATALOGS", [lambda: self.candidates]))
            stack.enter_context(patch.object(m, "evaluate", side_effect=evaluate))
            stack.enter_context(patch.object(m, "validate_text", return_value=[]))
            stack.enter_context(patch.object(m, "github_commit_date", return_value=None))
            stack.enter_context(patch.object(m.conv, "write_modules_index"))
            stack.enter_context(patch.object(m.conv, "fetch", side_effect=
                                          AssertionError("network forbidden")))
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            stack.enter_context(contextlib.redirect_stderr(self.stderr))
            return m.main()

    def test_preserved_module_retains_script_and_removes_true_orphans(self):
        output = self.preserve(script=m.conv.REPO_RAW + "scripts/old.js")
        self.write("scripts/old.js", "$done({});")
        self.write("scripts/orphan.js", "orphan")
        self.write("scripts/nested/orphan.js", "orphan")
        self.assertEqual(self.run_main(), 0)
        self.assertTrue(Path(output).is_file())
        self.assertTrue(Path("scripts/old.js").is_file())
        self.assertFalse(Path("scripts/orphan.js").exists())
        self.assertFalse(Path("scripts/nested/orphan.js").exists())
        self.assertIn("preserved", {s["kind"] for s in
                                  json.loads(Path("sources.json").read_text())})

    def test_excluded_previous_module_and_its_orphan_are_removed(self):
        output = self.preserve(script=m.conv.REPO_RAW + "scripts/old.js")
        self.write("scripts/old.js", "old")
        self.assertEqual(self.run_main(excluded={"preserved"}), 0)
        self.assertFalse(Path(output).exists())
        self.assertFalse(Path("scripts/old.js").exists())
        sources = json.loads(Path("sources.json").read_text())
        self.assertNotIn("preserved", {s["kind"] for s in sources})
        self.assertNotIn("preserved", json.loads(Path("dedupe.json").read_text())["kinds"])

    def test_excluded_kind_normalization_applies_to_previous_module(self):
        output = self.preserve(name="Example去广告")
        self.assertEqual(self.run_main(excluded={"Example"}), 0)
        self.assertFalse(Path(output).exists())

    def test_cookie_capture_previous_name_is_filtered(self):
        output = self.preserve(name="Cookie获取")
        self.assertEqual(self.run_main(), 0)
        self.assertFalse(Path(output).exists())

    def test_cookie_capture_previous_description_is_filtered(self):
        output = self.preserve(desc="获取 Token")
        self.assertEqual(self.run_main(), 0)
        self.assertFalse(Path(output).exists())

    def test_missing_preserved_dependency_fails_before_outputs_change(self):
        output = self.preserve(script=m.conv.REPO_RAW + "scripts/missing.js")
        before = Path(output).read_text()
        self.write("scripts/orphan.js", "untouched on failure")
        self.assertEqual(self.run_main(), 1)
        self.assertIn("scripts/missing.js", self.stderr.getvalue())
        self.assertIn(output, self.stderr.getvalue())
        self.assertEqual(Path(output).read_text(), before)
        self.assertTrue(Path("scripts/orphan.js").exists())
        self.assertFalse(Path("modules/mock0.sgmodule").exists())
        self.assertFalse(Path("stats.json").exists())

    def test_new_winner_existing_dependency_without_extras_is_retained(self):
        self.results["mock0"] = (self.module(
            "mock0", m.conv.REPO_RAW + "scripts/existing.js"), {})
        self.write("scripts/existing.js", "existing")
        self.assertEqual(self.run_main(), 0)
        self.assertTrue(Path("scripts/existing.js").is_file())

    def test_generated_dependency_is_available_to_preserved_module(self):
        self.preserve(script=m.conv.REPO_RAW + "scripts/generated.js")
        self.results["mock0"] = (self.module("mock0"),
                                 {"scripts/generated.js": "$done({});"})
        self.assertEqual(self.run_main(), 0)
        self.assertEqual(Path("scripts/generated.js").read_text(), "$done({});\n")

    def test_manual_module_dependency_is_retained(self):
        self.write("modules/manual.sgmodule", self.module(
            "manual", m.conv.REPO_RAW + "scripts/manual.js"))
        self.manual.add("modules/manual.sgmodule")
        self.write("scripts/manual.js", "manual")
        self.assertEqual(self.run_main(), 0)
        self.assertTrue(Path("scripts/manual.js").is_file())

    def test_missing_manual_dependency_fails(self):
        self.write("modules/manual.sgmodule", self.module(
            "manual", m.conv.REPO_RAW + "scripts/missing.js"))
        self.manual.add("modules/manual.sgmodule")
        self.assertEqual(self.run_main(), 1)
        self.assertIn("missing local script", self.stderr.getvalue())

    def test_script_reference_parsing_handles_local_legacy_and_external(self):
        scripts = [m.conv.REPO_RAW + "scripts/nested/test%20file.js?v=1#x",
                   "https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/scripts/old.js",
                   "scripts/relative.js", "https://external.test/scripts/remote.js"]
        text = "\n".join(self.module("test", '"%s"' % s) for s in scripts)
        self.assertEqual(m.local_script_dependencies(text),
                         {"scripts/nested/test file.js", "scripts/old.js",
                          "scripts/relative.js"})

    def test_catalog_bobo_parses_platforms_and_skips_scripts(self):
        payload = json.dumps({"items": [
            {"name": "甲", "platform": "surge", "isJs": False,
             "file": "Jia.sgmodule", "category": "去广告", "desc": "d",
             "authors": [{"name": "a1"}],
             "snippetRaw": "https://example.test/Jia.sgmodule"},
            {"name": "乙", "platform": "qx", "isJs": True,
             "file": "Yi.js", "authors": [],
             "snippetRaw": "https://example.test/Yi.js"},
            {"name": "丙", "platform": "loon", "isJs": False,
             "file": "Bing.plugin", "authors": [{"name": "a2"}],
             "snippetRaw": "https://example.test/Bing.plugin"},
        ]})
        with patch.object(m, "fetch", return_value=payload):
            got = m.catalog_bobo()
        self.assertEqual([(c["name"], c["format"]) for c in got],
                         [("甲", "surge"), ("丙", "loon")])
        self.assertTrue(all(c["site"] == "BOBO Module Hub" for c in got))

    def test_catalog_bobo_empty_index_fails_closed(self):
        with patch.object(m, "fetch", return_value='{"items": []}'):
            with self.assertRaises(ValueError):
                m.catalog_bobo()

    def test_catalog_qsoyq_parses_tables_and_skips_api_rows(self):
        page = ("<h2>去广告</h2><table><tr><td>哔哩哔哩</td>"
                "<td><a href=https://raw.githubusercontent.com/qsoyq/"
                "stash/main/override/ad/bilibili.stoverride>仓库地址</a></td>"
                "<td><a href=https://link.stash.ws/install-override/x>"
                "安装地址</a></td><td></td></tr>"
                "<tr><td>在线API条目</td>"
                "<td><a href=https://p.19940731.xyz/api/stash/stoverride/x>"
                "在线API</a></td><td></td><td></td></tr></table>")
        with patch.object(m, "fetch", return_value=page):
            got = m.catalog_qsoyq()
        self.assertEqual([(c["name"], c["format"], c["category"])
                          for c in got],
                         [("哔哩哔哩", "stash", "去广告")])
        self.assertTrue(all(c["site"] == "qsoyq/stash" for c in got))

    def test_catalog_qsoyq_empty_page_fails_closed(self):
        with patch.object(m, "fetch", return_value="<html>no rows</html>"):
            with self.assertRaises(ValueError):
                m.catalog_qsoyq()

    def test_huangdou_is_not_excluded(self):
        # Zoe 2026-12-21 改口：BOBO 来源的黄豆短剧模块不排除
        excluded = m.conv.load_excluded()
        kinds = {m.kind_key(e) for e in excluded}
        self.assertFalse(m.filtered_module(
            "黄豆短剧VIP解锁", m.kind_key("黄豆短剧VIP解锁"), "",
            excluded, kinds))

    def test_fetch_delegates_security_and_preserves_user_agent_timeout(self):
        with patch.object(m.conv, "fetch", return_value="ok") as fetch:
            self.assertEqual(m.fetch("https://example.test/", ua="Loon", timeout=7), "ok")
            fetch.assert_called_once_with("https://example.test/", ua="Loon", timeout=7)


if __name__ == "__main__":
    unittest.main()


class FusionTests(unittest.TestCase):
    SKEL = ("#!name=测试\n#!desc=骨架\n#!date=2026-12-01\n\n[Rule]\n"
            "DOMAIN-SUFFIX,ads.example.com,REJECT\n"
            "DOMAIN,keep.example.com,DIRECT\n\n[MITM]\n"
            "hostname = %APPEND% *.example.com\n")
    DONOR = ("#!name=测试去广告\n#!desc=捐赠\n\n[Rule]\n"
             "DOMAIN-SUFFIX,ads.example.com,REJECT\n"          # duplicate
             "DOMAIN,tracker.ads.example.com,REJECT\n"        # covered
             "DOMAIN,keep.example.com,REJECT\n"               # conflict
             "DOMAIN-SUFFIX,newads.example.com,REJECT\n"      # merge
             "BOGUS-TYPE,x.example.com,REJECT\n"              # invalid
             "DOMAIN,bad policy.example.com,REJECT\n"         # invalid
             "\n[Script]\n"
             "s1 = type=http-response, pattern=^https://a\\.example\\.com/, script-path=https://example.com/a.js, requires-body=true\n"
             "s2 = type=http-response, pattern=^https://b\\.example\\.com/, script-path=http://example.com/b.js, requires-body=true\n"
             "\n[MITM]\n"
             "hostname = %APPEND% *.example.com, api.example.net\n")

    def test_fusion_filters_and_credits(self):
        text, stats = m.fuse_modules(
            self.SKEL, "骨架站",
            [({"site": "捐赠站", "author": "作者甲"}, self.DONOR)])
        self.assertIn("newads.example.com", text)
        self.assertNotIn("tracker.ads.example.com", text)
        self.assertNotIn("BOGUS-TYPE", text)
        self.assertIn("DOMAIN,keep.example.com,DIRECT", text)
        self.assertNotIn("DOMAIN,keep.example.com,REJECT", text)
        self.assertIn("https://example.com/a.js", text)
        self.assertNotIn("http://example.com/b.js", text)
        self.assertIn("api.example.net", text)
        self.assertIn("融合来源：骨架站、捐赠站（作者甲）。", text)
        self.assertGreaterEqual(stats["duplicate"], 2)
        self.assertGreaterEqual(stats["conflict"], 1)
        self.assertGreaterEqual(stats["invalid"], 2)
        self.assertEqual(m.validate_text(text), [])

    def test_fusion_idempotent_credit(self):
        once, _ = m.fuse_modules(
            self.SKEL, "骨架站", [({"site": "捐赠站"}, self.DONOR)])
        twice, _ = m.fuse_modules(
            once, "骨架站", [({"site": "捐赠站"}, self.DONOR)])
        self.assertEqual(twice.count("融合来源"), 1)

    def test_stale_donor_rules_only(self):
        donor = ("#!name=测试\n#!date=2020-01-01\n\n[Rule]\n"
                 "DOMAIN-SUFFIX,oldads.example.com,REJECT\n\n[Script]\n"
                 "old = type=http-response, pattern=^https://c\\.example\\.com/, script-path=https://example.com/old.js, requires-body=true\n")
        text, stats = m.fuse_modules(
            self.SKEL, "骨架站",
            [({"site": "旧站", "updated": "2020-01-01"}, donor)])
        self.assertIn("oldads.example.com", text)
        self.assertNotIn("old.js", text)
        self.assertEqual(stats["stale_skipped"], 1)


class UpstreamFollowTest(unittest.TestCase):
    """Semi-sync: verbatim follow of one upstream original."""

    CURRENT = ("#!name=红果短剧去广告\n#!desc=x\n#!version=v1\n\n[Rule]\n"
               "DOMAIN-SUFFIX,ads.example.com,REJECT\n")
    UPDATED = ("#!name=红果短剧去广告\n#!desc=x\n#!version=v2\n\n[Rule]\n"
               "DOMAIN-SUFFIX,ads.example.com,REJECT\n"
               "DOMAIN-SUFFIX,newads.example.com,REJECT\n")

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="follow-test-")
        self.addCleanup(self.temp.cleanup)
        self.path = os.path.join(self.temp.name, "HongGuoDuanJu.sgmodule")
        Path(self.path).write_text(self.CURRENT, encoding="utf-8")

    def test_unchanged_when_upstream_matches(self):
        status, text = m.follow_upstream(
            self.path, "https://example.test/hongguo.sgmodule",
            fetch_fn=lambda url: self.CURRENT)
        self.assertEqual((status, text), ("unchanged", None))

    def test_updated_verbatim_when_upstream_changes(self):
        status, text = m.follow_upstream(
            self.path, "https://example.test/hongguo.sgmodule",
            fetch_fn=lambda url: self.UPDATED)
        self.assertEqual(status, "updated")
        self.assertEqual(text, self.UPDATED)

    def test_kept_on_fetch_failure(self):
        def boom(url):
            raise OSError("network down")
        status, text = m.follow_upstream(
            self.path, "https://example.test/hongguo.sgmodule",
            fetch_fn=boom)
        self.assertEqual((status, text), ("kept", None))
        self.assertEqual(Path(self.path).read_text(encoding="utf-8"),
                         self.CURRENT)

    def test_kept_on_invalid_upstream(self):
        for bad in ("<html>not a module</html>",
                    "#!name=x\n\n[Rule]\nBOGUSLINE\n"):
            status, text = m.follow_upstream(
                self.path, "https://example.test/hongguo.sgmodule",
                fetch_fn=lambda url, bad=bad: bad)
            self.assertEqual((status, text), ("kept", None))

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

    def test_huangdou_single_source_semi_sync(self):
        # Zoe 2026-12-22 定版：删 BOBO 黄豆，只用
        # huangdouduanju.pages.dev 新源半同步，其他来源不融回
        self.assertIn("modules/huangdou.sgmodule", m.NO_FUSION)
        self.assertEqual(
            m.UPSTREAM_FOLLOW["modules/huangdou.sgmodule"],
            "https://huangdouduanju.pages.dev/modules/"
            "huangdou.sgmodule")
        repo = Path(__file__).resolve().parents[1]
        self.assertIn("modules/huangdou.sgmodule",
                      m.conv.load_manual(
                          str(repo / "manual-modules.json")))
        self.assertEqual(
            m.FORMAT_FOLLOW["qx/huangdou.conf"][0], "qx")
        self.assertEqual(
            m.FORMAT_FOLLOW["loon/huangdou.lpx"][0], "loon")

    def test_haijiao_single_source_semi_sync(self):
        # Zoe 2026-12-22: 删旧海角，只用 haijiaovip.pages.dev 半同步
        self.assertIn("modules/haijiao.sgmodule", m.NO_FUSION)
        self.assertEqual(
            m.UPSTREAM_FOLLOW["modules/haijiao.sgmodule"],
            "https://haijiaovip.pages.dev/modules/haijiao.sgmodule")
        repo = Path(__file__).resolve().parents[1]
        self.assertIn("modules/haijiao.sgmodule",
                      m.conv.load_manual(
                          str(repo / "manual-modules.json")))
        self.assertEqual(m.FORMAT_FOLLOW["qx/haijiao.conf"][0], "qx")
        self.assertEqual(
            m.FORMAT_FOLLOW["loon/haijiao.lpx"][0], "loon")

    def test_siri_llm_follow_fuse(self):
        # Zoe 2026-12-22: Siri 大模型加进融合，骨架跟随作者上游，
        # 同类 donor 只融验证增量，各格式原版跟随
        self.assertIn("modules/siri-llm.sgmodule", m.FOLLOW_FUSE)
        self.assertNotIn("modules/siri-llm.sgmodule", m.NO_FUSION)
        self.assertEqual(
            m.UPSTREAM_FOLLOW["modules/siri-llm.sgmodule"],
            "https://raw.githubusercontent.com/SirilLM/siri-llm/"
            "main/Siri.LLM.sgmodule")
        repo = Path(__file__).resolve().parents[1]
        self.assertIn("modules/siri-llm.sgmodule",
                      m.conv.load_manual(
                          str(repo / "manual-modules.json")))
        for rel, fmt in (("qx/siri-llm.conf", "qx"),
                         ("loon/siri-llm.lpx", "loon"),
                         ("stash/siri-llm.stoverride", "stash"),
                         ("shadowrocket/siri-llm.module",
                          "shadowrocket")):
            self.assertEqual(m.FORMAT_FOLLOW[rel][0], fmt)

    def test_follow_upstream_accepts_spaced_name_header(self):
        text = "#!name = Siri 大模型\n#!desc=x\n\n[MITM]\n" \
               "hostname = %APPEND% a.cc\n"
        status, followed = m.follow_upstream(
            "modules/__nonexistent_siri__.sgmodule", "https://x",
            fetch_fn=lambda url: text)
        self.assertEqual(status, "updated")

    def test_format_follow_qx_bare_and_stash_yaml(self):
        import os, tempfile
        qx = ("^https://a\\.cc/ url script-echo-response "
              "https://a.cc/x.js\n\nhostname = a.cc\n")
        stash = "name: 'Siri 大模型'\ndesc: 'x'\n"
        orig = dict(m.FORMAT_FOLLOW)
        try:
            m.FORMAT_FOLLOW.clear()
            m.FORMAT_FOLLOW["qx/__t_siri__.conf"] = ("qx", "https://x/q")
            m.FORMAT_FOLLOW["stash/__t_siri__.stoverride"] = \
                ("stash", "https://x/s")
            keep = set()
            m.follow_format_originals(
                keep, fetch_fn=lambda url: qx if url.endswith("/q")
                else stash)
            self.assertIn("qx/__t_siri__.conf", keep)
            self.assertIn("stash/__t_siri__.stoverride", keep)
        finally:
            m.FORMAT_FOLLOW.clear()
            m.FORMAT_FOLLOW.update(orig)
            for rel in ("qx/__t_siri__.conf",
                        "stash/__t_siri__.stoverride"):
                if os.path.exists(rel):
                    os.remove(rel)

    def test_huangdou_follow_accepts_chinese_argument_names(self):
        # 上游中文参数名须改名为 Surge 合法名（validate 步骤无豁免，
        # 2026-12-22 run #43 整轮发布被拦），不能原样放行
        text = ("#!name=黄豆短剧VIP解锁\n#!desc=x\n"
                "#!arguments=日志级别:info, 解析站Token:off, "
                "解析站地址:https://a.cc\n"
                "#!arguments-desc=日志级别: 说明\n\n[Script]\n"
                "x = type=http-request, pattern=^https://a\\.cc/, "
                "script-path=https://a.cc/x.js, "
                "argument=logLevel={{{日志级别}}}"
                "&parseToken={{{解析站Token}}}"
                "&parseBase={{{解析站地址}}}\n")
        status, followed = m.follow_upstream(
            "modules/__nonexistent_huangdou__.sgmodule", "https://x",
            fetch_fn=lambda url: text)
        self.assertEqual(status, "updated")
        self.assertIn("#!arguments=logLevel:info, parseToken:off, "
                      "parseBase:https://a.cc", followed)
        self.assertIn("argument=logLevel={{{logLevel}}}"
                      "&parseToken={{{parseToken}}}"
                      "&parseBase={{{parseBase}}}", followed)
        self.assertNotIn("{{{日志级别}}}", followed)
        self.assertEqual(m.validate_text(followed), [])

    def test_format_follow_strips_qx_headers_and_keeps_on_failure(self):
        import os, tempfile
        keep = set()
        raw = ("#!name=黄豆短剧VIP解锁\n\n[rewrite_local]\n"
               "^https://a\\.cc/ url script-response-body "
               "https://a.cc/x.js\n\n[mitm]\nhostname = a.cc\n")
        cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as td:
            os.chdir(td)
            try:
                m.follow_format_originals(keep, fetch_fn=lambda u: raw)
                qx = open("qx/huangdou.conf").read()
                self.assertNotIn("[rewrite_local]", qx)
                self.assertNotIn("[mitm]", qx)
                self.assertIn("qx/huangdou.conf", keep)
                # 源挂了保留现版且仍豁免清理
                def boom(u):
                    raise OSError("down")
                m.follow_format_originals(keep, fetch_fn=boom)
                self.assertEqual(open("qx/huangdou.conf").read(), qx)
                self.assertIn("qx/huangdou.conf", keep)
            finally:
                os.chdir(cwd)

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


class SyntaxAudit20261221Test(unittest.TestCase):
    """Official-syntax audit fixes (Surge/Loon/QX/Stash/SR/Egern)."""

    def cand(self, fmt):
        return dict(name="t", kind="t", site="test",
                    url="https://example.test/t", format=fmt)

    def convert(self, fmt, text):
        out, _extras, _cov, _ratio = m.convert_candidate(
            self.cand(fmt), text)
        return out

    def test_qx_script_request_is_request_side(self):
        out = self.convert("qx",
            "^https://a.test/ url script-request-header "
            "https://example.test/s.js\n"
            "^https://b.test/ url script-request-body "
            "https://example.test/s.js\n"
            "hostname = a.test, b.test\n")
        self.assertIn("type=http-request", out)
        self.assertNotIn("type=http-response", out)

    def test_qx_echo_response_file_and_no_body_wait(self):
        out = self.convert("qx",
            "^https://a.test/ url echo-response application/json "
            "echo-response https://example.test/data.json\n"
            "^https://b.test/ url script-echo-response "
            "https://example.test/s.js\n"
            "hostname = a.test, b.test\n")
        self.assertIn("data-type=file data=https://example.test/data.json",
                      out)
        self.assertNotIn("requires-body", out)

    def test_qx_task_local_and_remote_sections(self):
        out = self.convert("qx",
            "[task_local]\n0 8 * * * https://example.test/cron.js\n"
            "[filter_remote]\nhttps://example.test/list.txt\n"
            "[rewrite_local]\n^https://a.test/ url reject-200\n"
            "hostname = a.test\n")
        self.assertIn('type=cron, cronexp="0 8 * * *"', out)
        self.assertNotIn("list.txt", out)

    def test_rule_fixes(self):
        b, args = m.ModuleBuilder(), {}
        self.assertEqual(m.fix_rule("DOMAIN,example.com", b, args),
                         "DOMAIN,example.com,DIRECT")
        self.assertEqual(
            m.fix_rule("host-wildcard,*.example.com,reject", b, args),
            "DOMAIN-WILDCARD,*.example.com,REJECT")
        self.assertEqual(
            m.fix_rule("host,x.test,proxy,force-cellular", b, args),
            "DOMAIN,x.test,{{{policy}}}")
        self.assertEqual(
            m.fix_rule("DOMAIN,x.test,REJECT-TINYGIF", b, args),
            "DOMAIN,x.test,REJECT-TINYGIF")
        self.assertEqual(
            m.fix_rule("DOMAIN,x.test,CELLULAR-ONLY", b, args),
            "DOMAIN,x.test,CELLULAR-ONLY")
        self.assertIn('URL-REGEX,"^https://x.test/a{1,3}",REJECT',
                      m.fix_rule("URL-REGEX,^https://x.test/a{1,3},REJECT",
                                 b, args))

    def test_loon_dsl_redirect_mock_header_multi(self):
        out = self.convert("loon",
            "#!name=t\n[Rewrite]\n"
            "response if ${url} ~= /^https:\\/\\/a\\.test\\// then "
            'redirect(307, "https://b.test/")\n'
            "response if ${url} ~= /^https:\\/\\/c\\.test\\// then "
            'response.body.mock("application/json", `{"a":1}`, 201)\n'
            "request if ${url} ~= /^https:\\/\\/d\\.test\\// then "
            'request.header.set("X-A", "1") | reject_dict\n'
            "[MitM]\nhostname = a.test, c.test, d.test\n")
        self.assertIn("https://b.test/ 307", out)
        self.assertIn("status-code=201", out)
        self.assertIn("header-replace X-A 1", out)
        self.assertIn('data="{}"', out)

    def test_loon_classic_header_and_argument_placeholders(self):
        out = self.convert("loon",
            "#!name=t\n[Rewrite]\n"
            "^https://a.test/ header-add X-A 1\n"
            "[Script]\n"
            "http-response ^https://a.test/ script-path="
            "https://example.test/s.js, argument=[{CountryCode}], "
            "binary-body-mode=1\n"
            "[Argument]\nCountryCode = select,CN,tag=地区\n"
            "[MitM]\nhostname = a.test\n")
        self.assertIn("http-request ^https://a.test/ header-add X-A 1", out)
        self.assertIn("argument=CountryCode={{{CountryCode}}}", out)
        self.assertIn("binary-body-mode=true", out)

    def test_loon_script_cron_literal_and_network_changed(self):
        out = self.convert("loon",
            "#!name=t\n[Script]\n"
            'cron "0 8 * * *" then script("https://example.test/c.js")\n'
            'network-changed then script("https://example.test/n.js")\n')
        self.assertIn('type=cron, cronexp="0 8 * * *"', out)
        self.assertIn("type=event, event-name=network-changed", out)

    def test_surge_script_cronexp_quoted_and_template_dropped(self):
        out = self.convert("surge",
            "#!name=t\n[Script]\n"
            "a = type=cron, cronexp=*/5 * * * *, "
            "script-path=https://example.test/a.js\n"
            "b = type=http-response, pattern=^https://a.test/, "
            "script-path=${baseUrl}/b.js\n")
        self.assertIn('cronexp="*/5 * * * *"', out)
        self.assertNotIn("${baseUrl}", out)

    def test_map_local_loon_mock_options(self):
        line = m.fix_map_local_line(
            "^https://a.test/ data-type=json "
            "data-path=https://example.test/d.json status-code=200")
        self.assertIn("data-type=file", line)
        self.assertIn("data=https://example.test/d.json", line)
        self.assertNotIn("data-path", line)

    def test_egern_native_yaml(self):
        out = self.convert("egern",
            "name: t\ndescription: d\n"
            "rules:\n  - domain:\n      match: ads.test\n"
            "      policy: REJECT\n"
            "url_rewrites:\n  - match: ^https://a.test/\n"
            "    location: http://reject-dict/\n"
            "scriptings:\n  - name: s\n"
            "    http_response:\n      match: ^https://a.test/\n"
            "      body_required: true\n"
            "    script_url: https://example.test/s.js\n"
            "mitm:\n  hostnames:\n    - a.test\n")
        self.assertIn("DOMAIN,ads.test,REJECT", out)
        self.assertIn('data="{}"', out)
        self.assertIn("type=http-response", out)
        self.assertIn("hostname = %APPEND% a.test", out)

    def test_normalize_original_shadowrocket_bom_crlf_junk(self):
        raw = ("\ufeff#!name=t\r\n[Script]\r\n"
               "x=type=http-response,pattern=^https://a.test/,"
               "script-path=https://example.test/x.js\r\n"
               "mobile.php\r\n[MITM]\r\n"
               "hostname = %APPEND% a.test\r\n")
        out = m.normalize_original("shadowrocket", raw)
        self.assertTrue(out.startswith("#!name=t\n"))
        self.assertNotIn("\r", out)
        self.assertNotIn("mobile.php\n", out.replace("x.js", ""))
        self.assertIn("hostname = %APPEND% a.test", out)

    def test_normalize_original_stash_http_rewrite_key(self):
        raw = ("name: t\nhttp:\n  rewrite:\n"
               "    - ^https://a.test/ - reject\n")
        out = m.normalize_original("stash", raw)
        self.assertIn("  url-rewrite:", out)
        self.assertNotIn("\n  rewrite:", out)
        # An existing url-rewrite key is left alone (no duplicate).
        raw2 = raw.replace("rewrite:", "url-rewrite:")
        self.assertEqual(m.normalize_original("stash", raw2), raw2)

    def test_normalize_original_qx_section_headers_dropped(self):
        raw = ("[rewrite_local]\n^https://a.test/ url reject\n"
                "[mitm]\nhostname = a.test\n")
        out = m.normalize_original("qx", raw)
        self.assertNotIn("[rewrite_local]", out)
        self.assertNotIn("[mitm]", out)
        self.assertIn("hostname = a.test", out)

    def test_normalize_carried_original_rewrites_in_place(self):
        # Preserved winners carry prev format files untouched; the
        # carried file must be normalized on disk, not just in memory.
        import os
        import tempfile
        raw = ("\ufeff#!name=t\r\n[Script]\r\n"
               "x=type=http-response,pattern=^https://a.test/,"
               "script-path=https://example.test/x.js\r\n"
               "mobile.php\r\n")
        with tempfile.TemporaryDirectory() as td:
            rel = os.path.join(td, "t.module")
            with open(rel, "w", encoding="utf-8", newline="") as fh:
                fh.write(raw)
            self.assertTrue(
                m.normalize_carried_original("shadowrocket", rel))
            with open(rel, "rb") as fh:
                data = fh.read()
            self.assertFalse(data.startswith(b"\xef\xbb\xbf"))
            self.assertNotIn(b"\r", data)
            self.assertNotIn(b"mobile.php", data)
            # Second pass is a no-op.
            self.assertFalse(
                m.normalize_carried_original("shadowrocket", rel))
            # Missing file is left alone, not an error.
            self.assertFalse(m.normalize_carried_original(
                "shadowrocket", os.path.join(td, "nope.module")))


class TikTokRuleFusionTests(unittest.TestCase):
    def test_merge_dedupes_sorts_and_headers(self):
        a = "# c\nDOMAIN-SUFFIX,tiktok.com\nDOMAIN,a.com\n\n"
        b = "DOMAIN-SUFFIX,tiktok.com\nIP-CIDR,1.2.3.0/24\n"
        out = m.merge_tiktok_rules([a, b], "2026-12-21")
        self.assertIn("# TOTAL: 3", out)
        self.assertIn("Reukix/ukix", out)
        self.assertIn("Rabbit-Spec", out)
        self.assertIn("IP-CIDR,1.2.3.0/24,no-resolve", out)
        self.assertEqual(out.count("DOMAIN-SUFFIX,tiktok.com"), 1)

    def test_empty_upstream_raises(self):
        with self.assertRaises(ValueError):
            m.merge_tiktok_rules(["# only comments\n", "DOMAIN,a.com\n"],
                                 "2026-12-21")

    def test_refresh_failure_keeps_current(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "TikTok.list")
            Path(path).write_text("DOMAIN,keep.com\n", encoding="utf-8")
            def boom(url):
                raise OSError("down")
            with self.assertRaises(OSError):
                m.refresh_tiktok_rules(fetch_fn=boom, path=path)
            self.assertEqual(Path(path).read_text(encoding="utf-8"),
                             "DOMAIN,keep.com\n")

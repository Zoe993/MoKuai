#!/usr/bin/env python3
"""Convert Stash .stoverride (YAML) to Surge .sgmodule.

Stdlib only: includes a small YAML subset parser covering the structures
used by Stash overrides (mappings, lists, list-of-mappings, quoted/plain
scalars, block scalars, comments inside lists).

Usage:
  convert.py INPUT.stoverride OUTPUT.sgmodule
  convert.py --all sources.json     # fetch each source URL and convert
"""
import json
import re
import sys
import urllib.request

# ---------------------------------------------------------------- mini YAML

class YamlError(Exception):
    pass


def _scalar(text):
    text = text.strip()
    if text == "" or text in ("~", "null", "Null", "NULL"):
        return None
    if text in ("true", "True"):
        return True
    if text in ("false", "False"):
        return False
    if len(text) >= 2 and text[0] == "'" and text[-1] == "'":
        return text[1:-1].replace("''", "'")
    if len(text) >= 2 and text[0] == '"' and text[-1] == '"':
        try:
            return json.loads(text)
        except Exception:
            return text[1:-1]
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    if re.fullmatch(r"-?\d+\.\d+", text):
        return float(text)
    return text


def _split_key(line):
    """Split 'key: value' respecting quotes. Return (key, value) or None."""
    depth = 0
    quote = None
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch in "[{(":
            depth += 1
        elif ch in "]})":
            depth -= 1
        elif ch == ":" and depth == 0:
            if i + 1 == len(line) or line[i + 1] == " ":
                return line[:i].strip(), line[i + 1:].strip()
    return None


def parse_yaml(text):
    raw_lines = text.splitlines()
    lines = []  # (indent, content, lineno)
    for n, raw in enumerate(raw_lines, 1):
        if raw.strip() == "":
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        lines.append((indent, raw.strip(), n, raw))

    pos = 0

    def peek():
        return lines[pos] if pos < len(lines) else None

    def parse_block(indent):
        nonlocal pos
        node = peek()
        if node is None or node[0] < indent:
            return None
        if node[1].startswith("#"):
            # leading comments: decide by first non-comment line
            for j in range(pos, len(lines)):
                if lines[j][0] < indent:
                    break
                if lines[j][1].startswith("#"):
                    continue
                if lines[j][1].startswith("- ") or lines[j][1] == "-":
                    return parse_list(indent)
                break
            pos += 1
            return parse_block(indent)
        if node[1].startswith("- ") or node[1] == "-":
            return parse_list(indent)
        if _split_key(node[1]) is not None:
            return parse_map(indent)
        # plain scalar (possibly folded over lines)
        pos += 1
        return _scalar(node[1])

    def parse_map(indent):
        nonlocal pos
        out = {}
        while True:
            node = peek()
            if node is None or node[0] != indent or node[1].startswith("#"):
                if node is not None and node[0] == indent and node[1].startswith("#"):
                    pos += 1
                    continue
                break
            kv = _split_key(node[1])
            if kv is None:
                break
            key, value = kv
            key = _scalar(key) if key[:1] in "'\"" else key
            pos += 1
            if value in ("|", "|-", "|+", ">", ">-", ">+"):
                out[key] = parse_block_scalar(indent, value)
            elif value == "":
                nxt = peek()
                if nxt is not None and nxt[0] > indent:
                    out[key] = parse_block(nxt[0])
                elif nxt is not None and nxt[0] == indent and (
                        nxt[1].startswith("- ") or nxt[1] == "-"):
                    out[key] = parse_list(indent)
                else:
                    out[key] = None
            else:
                out[key] = _scalar(value)
        return out

    def parse_block_scalar(parent_indent, style):
        nonlocal pos
        collected = []
        block_indent = None
        while pos < len(lines):
            indent, content, _n, raw = lines[pos]
            if block_indent is None:
                if indent <= parent_indent:
                    break
                block_indent = indent
            if indent < block_indent:
                break
            collected.append(raw[block_indent:])
            pos += 1
        sep = " " if style.startswith(">") else "\n"
        body = sep.join(collected)
        return body if style.endswith("+") else body.rstrip("\n") + ("\n" if style == "|" else "")

    def parse_list(indent):
        nonlocal pos
        out = []
        while True:
            node = peek()
            if node is None or node[0] < indent:
                break
            if node[0] == indent and node[1].startswith("#"):
                out.append({"__comment__": node[1].lstrip("#").strip()})
                pos += 1
                continue
            if node[0] != indent or not (node[1].startswith("- ") or node[1] == "-"):
                break
            item_text = node[1][1:].strip()
            pos += 1
            if item_text == "":
                nxt = peek()
                out.append(parse_block(nxt[0]) if nxt and nxt[0] > indent else None)
                continue
            kv = _split_key(item_text)
            if kv is not None and not item_text.startswith(("'", '"')):
                # list of mappings: first key on the dash line
                item = {}
                key, value = kv
                key = _scalar(key) if key[:1] in "'\"" else key
                child_indent = indent + 2
                if value in ("|", "|-", "|+", ">", ">-", ">+"):
                    item[key] = parse_block_scalar(indent, value)
                elif value == "":
                    nxt = peek()
                    if nxt is not None and nxt[0] > child_indent:
                        item[key] = parse_block(nxt[0])
                    else:
                        item[key] = None
                else:
                    item[key] = _scalar(value)
                nxt = peek()
                if nxt is not None and nxt[0] == child_indent and not nxt[1].startswith("- "):
                    item.update(parse_map(child_indent))
                out.append(item)
            else:
                out.append(_scalar(item_text))
        return out

    if not lines:
        return {}
    result = parse_block(lines[0][0])
    return result if isinstance(result, dict) else {"_root": result}


# ---------------------------------------------------------------- conversion

ARG_RE = re.compile(r"\$\{args\.([A-Za-z0-9_]+)(?:\|[A-Za-z]+)?\}")


def subst(text):
    return ARG_RE.sub(r"{{{\1}}}", str(text))


def fmt_default(value):
    if value is True:
        return "true"
    if value is False:
        return "false"
    return str(value)


def convert(data, source_name=""):
    notes = []
    out = []

    name = data.get("name", source_name or "Converted Module")
    out.append("#!name=%s" % name)
    desc = data.get("desc") or data.get("description") or ""
    version = data.get("version")
    date = data.get("date")
    suffix = "（由 Stash 覆写转换%s）" % (
        "，源版本 %s%s" % (version, "，%s" % date if date else "") if version else "")
    out.append("#!desc=%s%s" % (desc, suffix))
    for field in ("author", "homepage", "icon", "category"):
        if data.get(field):
            out.append("#!%s=%s" % (field, data[field]))

    arguments = data.get("arguments") or {}
    if isinstance(arguments, dict) and arguments:
        pairs = []
        descs = []
        for key, spec in arguments.items():
            spec = spec if isinstance(spec, dict) else {}
            pairs.append("%s:%s" % (key, fmt_default(spec.get("default", ""))))
            title = spec.get("title") or key
            options = spec.get("options") or []
            if options:
                vals = []
                for opt in options:
                    if isinstance(opt, dict):
                        label = opt.get("label")
                        vals.append("%s（%s）" % (opt.get("value"), label) if label else str(opt.get("value")))
                    else:
                        vals.append(str(opt))
                descs.append("%s: %s，可选 %s，默认 %s。填错值会报错。" % (
                    key, title, " / ".join(vals), fmt_default(spec.get("default", ""))))
            elif spec.get("type") == "switch":
                descs.append("%s: %s，true 开 / false 关。" % (key, title))
            else:
                descs.append("%s: %s，默认 %s。" % (
                    key, title, fmt_default(spec.get("default", ""))))
        out.append("#!arguments=%s" % ",".join(pairs))
        out.append("#!arguments-desc=%s" % " ".join(descs))

    http = data.get("http") or {}
    if not isinstance(http, dict):
        http = {}

    # ---- rules
    rules = data.get("rules") or []
    rule_lines = []
    no_track = 0
    for item in rules:
        if isinstance(item, dict) and "__comment__" in item:
            rule_lines.append("# %s" % item["__comment__"])
            continue
        line = subst(item)
        if ",no-track" in line:
            no_track += line.count(",no-track")
            line = line.replace(",no-track", "")
        rule_lines.append(line)
    if no_track:
        notes.append("原版 %d 条规则带 no-track 标记（Stash 专有，命中不记入连接追踪），"
                     "Surge 无此选项，已移除该标记，拦截行为不变。" % no_track)

    # ---- url rewrite (explicit + mock)
    url_lines = []
    for item in http.get("url-rewrite") or []:
        if isinstance(item, dict):
            if "__comment__" in item:
                url_lines.append("# %s" % item["__comment__"])
            continue
        url_lines.append(subst(item))
    mock_count = 0
    for item in http.get("mock") or []:
        if not isinstance(item, dict) or "match" not in item:
            continue
        mock_count += 1
        text = str(item.get("text", "")).strip()
        if text == "{}":
            action = "reject-dict"
        elif text == "[]":
            action = "reject-array"
        elif item.get("status-code") in (200, "200"):
            action = "reject-200"
            notes.append("mock 返回内容非空 JSON（%s），Surge 无完全等价 mock，"
                         "已转为 reject-200。" % text[:40])
        else:
            action = "reject"
            notes.append("mock 状态码 %s 无 Surge 等价，已转为 reject。"
                         % item.get("status-code"))
        url_lines.append("%s - %s" % (subst(item["match"]), action))
    if mock_count:
        notes.append("Stash http.mock 转为 Surge URL Rewrite 的 reject-dict/reject-array"
                     "（同样返回 200 空 JSON），响应头细节可能略有不同。")

    # ---- header rewrite
    header_lines = [subst(i) for i in (http.get("header-rewrite") or [])
                    if not isinstance(i, dict)]

    # ---- body rewrite
    body_map = {
        "response-jq": "http-response-jq",
        "request-jq": "http-request-jq",
        "response-replace-regex": "http-response-replace-regex",
        "request-replace-regex": "http-request-replace-regex",
    }
    body_lines = []
    for item in http.get("body-rewrite") or []:
        if isinstance(item, dict):
            continue
        line = subst(item)
        for stash_kw, surge_kw in body_map.items():
            line = re.sub(r"\s%s\s" % re.escape(stash_kw), " %s " % surge_kw, line, count=1)
        body_lines.append(line)
    if body_lines:
        notes.append("body-rewrite 转为 Surge [Body Rewrite]（http-response-jq / "
                     "http-response-replace-regex 等）。")

    # ---- scripts
    providers = data.get("script-providers") or {}
    script_lines = []
    cron_scripts = ((data.get("cron") or {}).get("script") or []) if isinstance(data.get("cron"), dict) else []
    for item in list(http.get("script") or []) + list(cron_scripts):
        if not isinstance(item, dict):
            continue
        sname = str(item.get("name", "script"))
        provider = providers.get(sname) or {}
        url = provider.get("url") if isinstance(provider, dict) else None
        if not url:
            if isinstance(provider, dict) and provider.get("payload"):
                notes.append("脚本 %s 为内嵌 payload，Surge 模块无法内嵌脚本，"
                             "已跳过（需单独托管 .js 后引用）。" % sname)
            else:
                notes.append("脚本 %s 无远程 script-provider URL，已跳过。" % sname)
            continue
        parts = []
        if item.get("cron"):
            parts.append("type=cron")
            parts.append('cronexp="%s"' % subst(item["cron"]))
        else:
            stype = str(item.get("type", "response")).lower()
            parts.append("type=http-%s" % ("request" if stype == "request" else "response"))
            if item.get("match"):
                parts.append("pattern=%s" % subst(item["match"]))
            if item.get("require-body"):
                parts.append("requires-body=1")
            if item.get("binary-mode"):
                parts.append("binary-body-mode=1")
            if item.get("max-size"):
                parts.append("max-size=%s" % item["max-size"])
        if item.get("timeout"):
            parts.append("timeout=%s" % item["timeout"])
        parts.append("script-path=%s" % url)
        if provider.get("interval"):
            parts.append("script-update-interval=%s" % provider["interval"])
        if item.get("argument"):
            parts.append("argument=%s" % subst(item["argument"]))
        script_lines.append("%s = %s" % (sname, ", ".join(parts)))

    # ---- unsupported keys
    known_http = {"mitm", "mock", "url-rewrite", "header-rewrite", "body-rewrite", "script"}
    for key in http:
        if key not in known_http:
            notes.append("http.%s 无 Surge 等价转换，已跳过。" % key)
    known_top = {"name", "desc", "description", "author", "homepage", "icon", "category",
                 "date", "version", "openUrl", "arguments", "arguments-version",
                 "rules", "http", "script-providers", "cron"}
    for key in data:
        if key not in known_top:
            notes.append("顶层字段 %s 无 Surge 等价转换，已跳过。" % key)

    if notes:
        out.append("# 转换说明：" + " ".join(notes))
    out.append("")

    if rule_lines:
        out.append("[Rule]")
        out.extend(rule_lines)
        out.append("")
    if url_lines:
        out.append("[URL Rewrite]")
        out.extend(url_lines)
        out.append("")
    if header_lines:
        out.append("[Header Rewrite]")
        out.extend(header_lines)
        out.append("")
    if body_lines:
        out.append("[Body Rewrite]")
        out.extend(body_lines)
        out.append("")
    if script_lines:
        out.append("[Script]")
        out.extend(script_lines)
        out.append("")

    mitm = http.get("mitm") or []
    hosts = []
    if isinstance(mitm, dict):
        hosts = mitm.get("hostname") or mitm.get("hostnames") or []
    elif isinstance(mitm, list):
        hosts = [h for h in mitm if isinstance(h, str)]
    if hosts:
        out.append("[MITM]")
        out.append("hostname = %%APPEND%% %s" % ", ".join(subst(h) for h in hosts))
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def convert_text(text, source_name=""):
    return convert(parse_yaml(text), source_name)


def main(argv):
    if len(argv) == 3 and argv[1] == "--all":
        with open(argv[2], encoding="utf-8") as fh:
            sources = json.load(fh)
        # Manual modules (e.g. CK capture) are maintained by hand and must
        # never be overwritten or removed by the upstream conversion.
        protected = set()
        try:
            with open("manual-modules.json", encoding="utf-8") as fh:
                protected = set(json.load(fh))
        except (OSError, ValueError):
            pass
        for src in sources:
            if src.get("output") in protected:
                print("skip protected manual module %s" % src["output"])
                continue
            req = urllib.request.Request(src["url"], headers={"User-Agent": "stash-to-surge"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                text = resp.read().decode("utf-8")
            result = convert_text(text, src.get("name", ""))
            with open(src["output"], "w", encoding="utf-8") as fh:
                fh.write(result)
            print("converted %s -> %s" % (src["url"], src["output"]))
        return 0
    if len(argv) == 3:
        with open(argv[1], encoding="utf-8") as fh:
            text = fh.read()
        result = convert_text(text, argv[1])
        with open(argv[2], "w", encoding="utf-8") as fh:
            fh.write(result)
        print("converted %s -> %s" % (argv[1], argv[2]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

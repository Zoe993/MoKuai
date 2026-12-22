#!/usr/bin/env python3
"""Convert Stash .stoverride (YAML) to Surge .sgmodule.

Stdlib only: includes a small YAML subset parser covering the structures
used by Stash overrides (mappings, lists, list-of-mappings, quoted/plain
scalars, block scalars, comments inside lists).

Usage:
  convert.py INPUT.stoverride OUTPUT.sgmodule
  convert.py --all sources.json     # fetch each source URL and convert
"""
import base64
import json
import os
import re
import sys
import urllib.request
from urllib.parse import urlsplit

REPO_RAW = "https://raw.githubusercontent.com/Zoe993/MoKuai/main/"
UPSTREAM_API = "https://api.github.com/repos/your98k/Rule-Hub/contents/Stash"
UPSTREAM_RAW = "https://raw.githubusercontent.com/your98k/Rule-Hub/main/Stash/"

# Local supplements appended after conversion, keyed by source name, so the
# daily upstream pull cannot overwrite them. Every line must have a source
# (community module / observed request) and use official Surge syntax only
# (manual.nssurge.com); validate.py checks the result like everything else.
SUPPLEMENTS = {
    "PinDuoDuo": {
        # 2026-12-09: homepage subsidy popup survived purification. Upstream
        # covers aquarius/hungary/global/homepage but not the popup-window
        # variant, and PDD also delivers content over the Titan private
        # long-connection (bare-IP http://<ip>/ngrtt/...) which bypasses MITM
        # entirely -- observed live in Zoe's Surge requests
        # (81.69.130.121/ngrtt/zqog, xg.pinduoduo.com:443 not decrypted).
        # Rules below are from Hey-sayiwanna/Surge-Modules PDDPure v10
        # (2026-12-08), which documents exactly this bypass.
        "note": "另补充弹窗层接口与 Titan 私有长连接拦截（来源 "
                "Hey-sayiwanna/Surge-Modules 的 PDDPure v10）：hungary "
                "弹窗窗、vlayer 弹窗页返回空数据，裸 IP /ngrtt/ 通道与 "
                "titan-mt/longlink/xg 长连接域名直接拒绝，强制回退可解密的 "
                "HTTPS，否则弹窗绕过 MITM 净化。",
        "rules": [
            "DOMAIN,titan-mt.pinduoduo.com,REJECT-NO-DROP,extended-matching",
            "DOMAIN,longlink.pinduoduo.com,REJECT-NO-DROP,extended-matching",
            "DOMAIN,xg.pinduoduo.com,REJECT-NO-DROP,extended-matching",
            r"URL-REGEX,^http://(?:[0-9]+\.){3}[0-9]+(?::[0-9]+)?/ngrtt/,REJECT-NO-DROP",
            r"URL-REGEX,^http://\[[0-9a-fA-F:]+\](?::[0-9]+)?/ngrtt/,REJECT-NO-DROP",
        ],
        "map_local": [
            r'^https://api\.(?:pinduoduo|yangkeduo)\.com/api/(?:aquarius|flow)/hungary/(?:window/)?global/ data-type=text data="{\"result\":{\"list\":[]},\"list\":[]}" status-code=200 header="Content-Type: application/json"',
            r'^https://m\.pinduoduo\.net/(?:vlayer_tab_popup\.html|mhu_lucky_prefetch\.json) data-type=text data="{}" status-code=200 header="Content-Type: application/json"',
        ],
    },
}


# ---------------------------------------------------------------- mini YAML

class YamlError(Exception):
    pass


def _scalar(text):
    if text.strip() in ("#!replace", "#!append"):
        return ""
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
            return json.loads(text, strict=False)
        except Exception:
            body = re.sub(r"\\U([0-9a-fA-F]{8})",
                          lambda m: chr(int(m.group(1), 16)), text[1:-1])
            body = re.sub(r"\\u([0-9a-fA-F]{4})",
                          lambda m: chr(int(m.group(1), 16)), body)
            return (body.replace("\\\\", "\x00").replace("\\n", "\n")
                    .replace("\\t", "\t").replace("\\r", "\r")
                    .replace('\\"', '"').replace("\x00", "\\"))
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

    def read_quoted(value):
        # consume continuation lines of a multi-line double-quoted scalar
        nonlocal pos
        if not value.startswith('"'):
            return value
        def closed(text):
            i = 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == '"':
                    return i == len(text) - 1
                i += 1
            return False
        while not closed(value) and pos < len(lines):
            nxt = lines[pos][1]
            pos += 1
            trailing = len(value) - len(value.rstrip("\\"))
            if trailing % 2 == 1:
                value = value[:-1] + nxt  # escaped line break
            else:
                value += " " + nxt  # YAML folding
        return value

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
            if value.strip() in ("#!replace", "#!append"):
                value = ""  # Stash merge directive, block follows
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
                out[key] = _scalar(read_quoted(value))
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
                    item[key] = _scalar(read_quoted(value))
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

ARG_RE = re.compile(r"\$\{args\.([\w.]+)(\|[A-Za-z]+)?\}")

_ARG_RENAME = {}


def arg_name(name):
    """Surge parameter names: letters/numbers/underscores only."""
    if name in _ARG_RENAME:
        return _ARG_RENAME[name]
    new = re.sub(r"[^A-Za-z0-9_]+", "_", name).strip("_")
    if not new or new[0].isdigit():
        import hashlib as _hl
        new = "arg_" + _hl.sha1(name.encode()).hexdigest()[:8]
    _ARG_RENAME[name] = new
    return new


def subst(text, arguments=None):
    """${args.x} -> {{{x}}}. The |json modifier means the value is
    inserted as a JSON literal: string/select/input values must be
    quoted ("{{{x}}}"), switch/number values stay bare. Stripping the
    modifier unquoted produced invalid JSON like {'tgapp':Telegram}
    (audit 2026-12-09, 455 places)."""
    text = str(text).replace("$${args.", "\x00args.")
    def _sub(m):
        name, modifier = m.group(1), m.group(2)
        if modifier == "|json" and arguments is not None:
            spec = arguments.get(name) or arguments.get(arg_name(name)) or {}
            if isinstance(spec, dict):
                default = spec.get("default")
                if spec.get("type") == "switch" or \
                        isinstance(default, (bool, int, float)):
                    return "{{{%s}}}" % arg_name(name)
            return '"{{{%s}}}"' % arg_name(name)
        return "{{{%s}}}" % arg_name(name)
    return ARG_RE.sub(_sub, text).replace("\x00args.", "${args.")


def fmt_default(value):
    if value is True:
        return "true"
    if value is False:
        return "false"
    return str(value)


def fmt_argument_value(value):
    """Value for a #!arguments=name:value pair.

    Surge rejects a bare empty value ("模块头部的参数声明格式错误：ProxyHKG:")
    and splits unquoted values on commas, so empty defaults and values
    containing a comma/# or edge whitespace must be double-quoted
    (name:"" / name:"a,b"), matching hand-written modules like Sub-Store.
    """
    text = fmt_default(value)
    if text == "" or any(c in text for c in ',#"') or text != text.strip():
        return '"%s"' % text.replace('"', '\\"')
    return text


# Policies Surge knows natively. Anything else in a rule's policy slot
# (Stash/mihomo builtins like PROXY/GLOBAL, or an upstream custom group
# name) is unknown to Surge and makes it warn "使用了未知策略的规则" for
# every such rule, so it is mapped to a {{{policy}}} module argument
# defaulting to Proxy (the usual Surge proxy group name).
SURGE_BUILTIN_POLICIES = {"DIRECT", "REJECT", "REJECT-DROP",
                          "REJECT-NO-DROP", "REJECT-TINYGIF", "CELLULAR",
                          "CELLULAR-ONLY", "HYBRID", "NO-HYBRID"}
STASH_PROXY_POLICIES = {"PROXY", "GLOBAL"}


def rule_policy_span(line):
    """(policy, start, end) of a rule line's policy token, or None."""
    if re.match(r"(AND|OR|NOT),", line):
        start = line.find("(")
        if start < 0:
            return None
        depth = 0
        for i in range(start, len(line)):
            if line[i] == "(":
                depth += 1
            elif line[i] == ")":
                depth -= 1
                if depth == 0:
                    rest = line[i + 1:]
                    if not rest.startswith(","):
                        return None
                    token = rest[1:].split(",", 1)[0]
                    return token.strip(), i + 2, i + 2 + len(token)
        return None
    parts = line.split(",")
    if parts[0].strip() == "FINAL":
        if len(parts) < 2:
            return None
        start = len(parts[0]) + 1
        return parts[1].strip(), start, start + len(parts[1])
    if len(parts) < 3:
        return None
    start = len(parts[0]) + 1 + len(parts[1]) + 1
    return parts[2].strip(), start, start + len(parts[2])


def convert(data, source_name=""):
    notes = []
    out = []
    extras = {}

    def _hdr(v):
        return str(v).replace("\r\n", "\\n").replace("\n", "\\n")
    name = data.get("name", source_name or "Converted Module")
    out.append("#!name=%s" % _hdr(name))
    desc = data.get("desc") or data.get("description") or ""
    version = data.get("version")
    date = data.get("date")
    suffix = "（由 Stash 覆写转换%s）" % (
        "，源版本 %s%s" % (version, "，%s" % date if date else "") if version else "")
    out.append("#!desc=%s%s" % (_hdr(desc), suffix))
    for field in ("author", "homepage", "icon", "category"):
        if data.get(field):
            out.append("#!%s=%s" % (field, _hdr(data[field])))

    # Surge (manual.nssurge.com/profile/module.html):
    #   #!arguments=name:value,name2:value2  referenced as {{{name}}}
    arguments = data.get("arguments") or {}
    if not isinstance(arguments, dict):
        arguments = {}
    arguments = {arg_name(k): v for k, v in arguments.items()}
    # fix argument defaults/options that name a Stash builtin policy
    # (e.g. proxy_policy default PROXY) -- Surge has no such policy
    for key, spec in list(arguments.items()):
        if not isinstance(spec, dict):
            continue
        spec = dict(spec)
        # proxy_policy defaults to the Telegram policy group (Zoe's config
        # has one); other policy params keep the generic Proxy default
        policy_default = "Telegram" if key == "proxy_policy" else "Proxy"
        if str(spec.get("default", "")) in STASH_PROXY_POLICIES \
                or (key == "proxy_policy" and str(spec.get("default", "")) == "Proxy"):
            notes.append("参数 %s 默认值 %s 是 Stash 内置策略（Surge 无此策略），"
                         "已改为 %s，导入后可在模块参数里改成你配置的代理策略组名。"
                         % (key, spec["default"], policy_default))
            spec["default"] = policy_default
        if spec.get("options"):
            options = []
            for opt in spec["options"]:
                if isinstance(opt, dict) and str(opt.get("value", "")) in STASH_PROXY_POLICIES:
                    opt = dict(opt, value=policy_default)
                elif str(opt) in STASH_PROXY_POLICIES:
                    opt = policy_default
                options.append(opt)
            spec["options"] = options
        # Quartz-style cron defaults use '?' for day fields; Surge cron
        # (manual.nssurge.com/scripting/cron.html) uses '*'
        default = str(spec.get("default", ""))
        if "?" in default and re.fullmatch(
                r"[\d*,/\-?A-Za-z]+(?: [\d*,/\-?A-Za-z]+){4,5}", default):
            spec["default"] = default.replace("?", "*")
            notes.append("参数 %s 的 cron 默认值含 Quartz 风格 '?'，"
                         "已改为 Surge 的 '*'。" % key)
        arguments[key] = spec
    # pre-scan rules for bare policies Surge does not know
    unknown_policies = set()
    for item in data.get("rules") or []:
        if isinstance(item, dict):
            continue
        span = rule_policy_span(subst(item, arguments).replace(",no-track", ""))
        if span and span[0] not in SURGE_BUILTIN_POLICIES \
                and not span[0].startswith("{{{"):
            unknown_policies.add(span[0])
    if unknown_policies and "policy" not in arguments:
        arguments["policy"] = {
            "default": "Proxy",
            "title": "代理策略组（改成你配置里的代理策略组名）",
        }
    if arguments:
        pairs = []
        descs = []
        for key, spec in arguments.items():
            spec = spec if isinstance(spec, dict) else {}
            pairs.append("%s:%s" % (key, fmt_argument_value(spec.get("default", ""))))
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
                    key, title, " / ".join(vals), (fmt_default(spec.get("default", "")) or "（空）")))
            elif spec.get("type") == "switch":
                descs.append("%s: %s，true 开 / false 关。" % (key, title))
            else:
                descs.append("%s: %s，默认 %s。" % (
                    key, title, (fmt_default(spec.get("default", "")) or "（空）")))
        out.append("#!arguments=%s" % ",".join(pairs))
        out.append("#!arguments-desc=%s" % " ".join(descs))

    http = data.get("http") or {}
    if not isinstance(http, dict):
        http = {}

    # ---- rules
    # Surge (manual.nssurge.com/rules/overview.html): TYPE,VALUE,POLICY[,flags]
    #   pre-matching only with REJECT-family policies (policies/reject.html).
    rules = data.get("rules") or []
    rule_lines = []
    no_track = 0
    for item in rules:
        if isinstance(item, dict) and "__comment__" in item:
            rule_lines.append("# %s" % item["__comment__"])
            continue
        line = subst(item, arguments)
        if re.match(r"MATCH\s*,", line):
            # Stash MATCH is the catch-all; a module FINAL would shadow
            # the profile rule list, so it is dropped like FINAL.
            notes.append("MATCH 兜底规则已移除（模块内 FINAL 会遮蔽配置规则）。")
            continue
        # Stash rule types with no Surge counterpart (manual.nssurge.com/
        # rules/overview.html type index): DST-PORT is DEST-PORT, and
        # NETWORK,TCP/UDP is PROTOCOL,TCP/UDP in Surge.
        line = re.sub(r"DOMAIN-REGEX,\.(?=[,)])", "DOMAIN-WILDCARD,*",
                      line)
        line = re.sub(r"DOMAIN-REGEX,([^,()]+)",
                      r"URL-REGEX,^https?://(?:\1)(?::\\d+)?/", line)
        line = re.sub(r"\bDST-PORT(?=,)", "DEST-PORT", line)
        line = re.sub(r"\bNETWORK,([A-Za-z]+)",
                      lambda m: "PROTOCOL," + m.group(1).upper(), line)
        # IP-CIDR carrying an IPv6 range is IP-CIDR6 in Surge
        line = re.sub(r"\bIP-CIDR(?=,[0-9A-Fa-f]*:)", "IP-CIDR6", line)
        if re.match(r"IP-CIDR6?,", line) and "no-resolve" not in line:
            line = line.rstrip() + ",no-resolve"
        if ",no-track" in line:
            no_track += line.count(",no-track")
            line = line.replace(",no-track", "")
        span = rule_policy_span(line)
        if span and span[0] in unknown_policies:
            line = line[:span[1]] + "{{{policy}}}" + line[span[2]:]
        rule_lines.append(line)
    if unknown_policies:
        notes.append("原版规则使用 Surge 不认识的策略 %s（Stash 内置/自定义组名），"
                     "已改为模块参数 policy，默认 Proxy，导入后可在模块参数里"
                     "改成你配置的代理策略组名。"
                     % "/".join(sorted(unknown_policies)))
    if no_track:
        notes.append("原版 %d 条规则带 no-track 标记（Stash 专有，命中不记入连接追踪），"
                     "Surge 无此选项，已移除该标记，拦截行为不变。" % no_track)

    # ---- url rewrite (explicit) + mock
    # Surge (manual.nssurge.com/http/url-rewrite.html):
    #   pattern replacement header|302|307|reject   (reject: use _ placeholder)
    # Stash's "transparent" type is Surge's "header" (transparent rewrite).
    # The reject-dict/reject-array/reject-200/reject-img actions are NOT in
    # the official manual; their official equivalent is [Map Local]
    # (manual.nssurge.com/http/map-local.html):
    #   pattern data-type=text data="{}" status-code=200   (empty JSON object)
    #   pattern data-type=text data="[]" status-code=200   (empty JSON array)
    #   pattern data-type=text data="" status-code=200     (empty 200)
    #   pattern data-type=tiny-gif status-code=200         (1px GIF)
    REJECT_VARIANT_MAP = {
        "reject-dict": 'data-type=text data="{}" status-code=200 '
                       'header="Content-Type: application/json"',
        "reject-array": 'data-type=text data="[]" status-code=200 '
                        'header="Content-Type: application/json"',
        "reject-200": 'data-type=text data="" status-code=200',
        "reject-img": "data-type=tiny-gif status-code=200",
        "reject-tinygif": "data-type=tiny-gif status-code=200",
    }
    url_lines = []
    map_local_lines = []
    variant_count = 0
    for item in http.get("url-rewrite") or []:
        if isinstance(item, dict):
            if "__comment__" in item:
                url_lines.append("# %s" % item["__comment__"])
            continue
        line = subst(item, arguments).strip()
        line = re.sub(r"\s+transparent$", " header", line)
        # Stash writes the reject placeholder as '-'; Surge wants '_'
        line = re.sub(r"\s+-\s+(reject(?:-[\w]+)?)$", r" _ \1", line)
        m = re.match(r"^(\S+)\s+_\s+(reject-[\w]+)$", line)
        if m and m.group(2) in REJECT_VARIANT_MAP:
            map_local_lines.append("%s %s" % (m.group(1),
                                              REJECT_VARIANT_MAP[m.group(2)]))
            variant_count += 1
            continue
        url_lines.append(line)
    mock_count = 0
    for item in http.get("mock") or []:
        if not isinstance(item, dict) or "match" not in item:
            continue
        mock_count += 1
        pattern = subst(item["match"], arguments)
        text = str(item.get("text", ""))
        status = item.get("status-code") or 200
        try:
            status = int(status)
        except (TypeError, ValueError):
            status = 200
        if not 200 <= status <= 999:
            notes.append("mock 状态码 %s 超出 Surge Map Local 的 200-999，已改为 200。"
                         % status)
            status = 200
        if "base64" in item:
            # Stash base64 is already encoded binary data, including an
            # explicitly empty body. Do not replace it with text.
            body_type = "base64"
            body = "".join(str(item["base64"] or "").split())
        elif any(ch.isspace() or ch in '"\\' or ord(ch) < 32 for ch in text):
            body_type = "base64"
            body = base64.b64encode(text.encode("utf-8")).decode("ascii")
        else:
            body_type, body = "text", text
        line = '%s data-type=%s data="%s" status-code=%d' % (
            pattern, body_type, body, status)
        response_headers = dict(item.get("headers") or {})
        if ("base64" not in item and text.lstrip().startswith(("{", "["))
                and not any(str(k).lower() == "content-type"
                            for k in response_headers)):
            response_headers["Content-Type"] = "application/json"
        if response_headers:
            # Official map-local.html: header accepts base64-encoded,
            # newline-separated header lines (no colon means base64).
            # This avoids interpreting pipes/quotes inside header values.
            header_text = "\n".join("%s: %s" % (k, v)
                                    for k, v in response_headers.items())
            line += ' header="%s"' % base64.b64encode(
                header_text.encode("utf-8")).decode("ascii")
        map_local_lines.append(line)
    if mock_count or variant_count:
        notes.append("Stash http.mock / reject-dict 等非官方 reject 变体已转为官方 "
                     "[Map Local]（data-type=text 返回空 JSON/空响应、tiny-gif "
                     "返回 1px 图），语义等价。")

    # ---- header rewrite
    # Stash:  pattern request-add|request-del|request-replace|request-replace-regex field [value]
    # Surge (manual.nssurge.com/http/header-rewrite.html):
    #   http-request pattern header-add|header-del|header-replace|header-replace-regex field [value]
    header_lines = []
    for item in http.get("header-rewrite") or []:
        if isinstance(item, dict):
            continue
        line = subst(item, arguments)
        m = re.match(r"^(\S+)\s+(request|response)-(add|del|replace-regex|replace)\s+(.*)$", line)
        if m:
            line = "http-%s %s header-%s %s" % (m.group(2), m.group(1), m.group(3), m.group(4))
        header_lines.append(line)

    # ---- body rewrite
    # Stash:  pattern response-jq|request-jq <jq expr>
    #         pattern response-replace-regex|request-replace-regex <regex> <repl> [...]
    # Surge (manual.nssurge.com/http/body-rewrite.html): type first, then pattern
    #         http-response-jq pattern '<jq expr>'
    #         http-response pattern <regex> <repl> [...]
    body_map = {
        "response-jq": "http-response-jq",
        "request-jq": "http-request-jq",
        "response-replace-regex": "http-response",
        "request-replace-regex": "http-request",
    }
    body_lines = []
    for item in http.get("body-rewrite") or []:
        if isinstance(item, dict):
            continue
        line = subst(item, arguments).strip()
        m = re.match(r"^(\S+)\s+(response-jq|request-jq|"
                     r"response-replace-regex|request-replace-regex|"
                     r"response-json-add|request-json-add|"
                     r"response-json-del|request-json-del|"
                     r"response-json-replace|request-json-replace)\s+(.*)$",
                     line, re.S)
        if not m:
            notes.append("body-rewrite 行无法识别，已跳过：%s" % line[:60])
            continue
        if "-json-" in m.group(2):
            # Stash json-add/del/replace -> Surge jq (path omits leading .)
            _pat, _kw, _tail = m.group(1), m.group(2), m.group(3).strip()
            _kind = "http-response-jq" if _kw.startswith("response") \
                else "http-request-jq"
            def _jqpath(_p):
                _p = _p[1:] if _p.startswith(".") else _p
                _out = ""
                for _seg in re.split(r"\.|(?=\[)", _p):
                    if not _seg:
                        continue
                    if _seg.startswith("["):
                        _out += _seg
                    elif re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", _seg):
                        _out += "." + _seg
                    else:
                        _out += '["%s"]' % _seg.replace('"', '\\"')
                return _out
            if _kw.endswith("-del"):
                _paths = [t for t in re.split(r"[,\s]+", _tail) if t]
                _expr = "del(%s)" % ", ".join(_jqpath(t) for t in _paths)
            else:
                _mm = re.match(r"^(\S+)\s+(.+)$", _tail, re.S)
                if not _mm:
                    notes.append("body-rewrite json 行无法识别，已跳过：%s"
                                 % line[:60])
                    continue
                _path = _jqpath(_mm.group(1))
                if _kw.endswith("-add"):
                    _expr = "if %s == null then %s = %s end" % (
                        _path, _path, _mm.group(2).strip())
                else:
                    _expr = ("if %s != false and %s != null "
                             "then %s = %s end" % (_path, _path, _path,
                                                   _mm.group(2).strip()))
            body_lines.append("%s %s '%s'" % (
                _kind, _pat, _expr.replace("'", "\\u0027")))
            continue
        pattern, stash_kw, tail = m.group(1), m.group(2), m.group(3).strip()
        surge_kw = body_map[stash_kw]
        if stash_kw.endswith("-jq"):
            expr = tail
            # strip one layer of surrounding quotes from the source, if any
            if len(expr) >= 2 and expr[0] == expr[-1] and expr[0] in "'\"":
                expr = expr[1:-1]
            if "'" in expr:
                # Surge tokenizes on spaces; single-quote wrap is the manual's
                # form. Embedded single quotes: close, escaped quote, reopen
                # is shell syntax Surge may not support, so use jq's unicode
                # escape inside string literals instead where possible.
                expr = expr.replace("'", "\\u0027")
            body_lines.append("%s %s '%s'" % (surge_kw, pattern, expr))
        else:
            # regex/replacement pairs are space-separated in both formats.
            # Quote any token containing a quote character so Surge's
            # tokenizer keeps the pairs aligned (manual.nssurge.com/
            # http/body-rewrite.html: arguments may be quote-wrapped).
            tokens = tail.split(" ")
            if len(tokens) % 2 == 0:
                quoted = []
                for tok in tokens:
                    if '"' in tok and "'" not in tok:
                        tok = "'%s'" % tok
                    elif "'" in tok and '"' not in tok:
                        tok = '"%s"' % tok
                    quoted.append(tok)
                tail = " ".join(quoted)
            body_lines.append("%s %s %s" % (surge_kw, pattern, tail))
    if body_lines:
        notes.append("body-rewrite 转为 Surge [Body Rewrite]（http-response-jq / "
                     "http-response 正则替换，类型在前）。")

    # ---- scripts
    # Surge (manual.nssurge.com/scripting/overview.html):
    #   name = type=http-request|http-response|cron|generic,pattern=...,script-path=...
    #   booleans are true/false; parameters comma-separated without spaces.
    providers = data.get("script-providers") or {}
    script_lines = []
    cron_scripts = ((data.get("cron") or {}).get("script") or []) if isinstance(data.get("cron"), dict) else []
    event_scripts = ((data.get("event") or {}).get("script") or []) if isinstance(data.get("event"), dict) else []
    for item in list(http.get("script") or []) + list(cron_scripts) + list(event_scripts):
        if not isinstance(item, dict):
            continue
        sname = str(item.get("name", "script"))
        provider = providers.get(sname) or {}
        url = provider.get("url") if isinstance(provider, dict) else None
        if not url and isinstance(provider, dict) and provider.get("payload"):
            safe = re.sub(r"[^A-Za-z0-9._-]+", "-", "%s.%s" % (source_name, sname))
            path = "scripts/%s.js" % safe
            extras[path] = str(provider["payload"])
            url = REPO_RAW + path
            notes.append("脚本 %s 原为内嵌 payload，已抽取托管到本仓库 %s 并引用。" % (sname, path))
        if not url:
            notes.append("脚本 %s 无远程 script-provider URL，已跳过。" % sname)
            continue
        parts = []
        if item.get("event"):
            _ev = str(item["event"]).lower()
            if _ev not in ("network-changed", "engine-started"):
                notes.append("event.script 事件 %s 无 Surge 等价，已跳过。"
                             % _ev)
                continue
            parts.append("type=event")
            parts.append("event-name=%s" % _ev)
        elif item.get("cron"):
            parts.append("type=cron")
            parts.append('cronexp="%s"' % subst(item["cron"], arguments))
        else:
            stype = str(item.get("type", "response")).lower()
            parts.append("type=http-%s" % ("request" if stype == "request" else "response"))
            if item.get("match"):
                parts.append("pattern=%s" % subst(item["match"], arguments))
            if item.get("require-body"):
                parts.append("requires-body=true")
            if item.get("binary-mode"):
                parts.append("binary-body-mode=true")
            if item.get("max-size"):
                parts.append("max-size=%s" % item["max-size"])
        if item.get("engine") and str(item["engine"]).lower() in (
                "jsc", "webview", "webkit"):
            _eng = str(item["engine"]).lower()
            parts.append("engine=%s" % ("webview" if _eng == "webkit"
                                        else _eng))
        if item.get("timeout"):
            parts.append("timeout=%s" % item["timeout"])
        parts.append("script-path=%s" % url)
        if provider.get("interval"):
            parts.append("script-update-interval=%s" % provider["interval"])
        if item.get("argument"):
            arg = subst(item["argument"], arguments)
            if "," in arg or " " in arg:
                if '"' in arg and "'" not in arg:
                    arg = "'%s'" % arg
                elif '"' in arg:
                    arg = '"%s"' % arg.replace('"', "'")
                else:
                    arg = '"%s"' % arg
            parts.append("argument=%s" % arg)
        script_lines.append("%s = %s" % (sname, ",".join(parts)))

    # ---- argument wiring: parameters never referenced via ${args.}
    # (Stash scripts read them automatically; Surge scripts only get
    # what argument= passes). Synthesize argument=k={{{k}}}&... onto
    # scripts that have none, cron first (audit 2026-12-09).
    body_all = "\n".join(rule_lines + url_lines + map_local_lines
                          + header_lines + body_lines + script_lines)
    used_args = set(re.findall(r"\{\{\{([^}]+)\}\}\}", body_all))
    unused_args = [k for k in arguments if k not in used_args]
    if unused_args and script_lines:
        synth = "&".join("%s={{{%s}}}" % (k, k) for k in unused_args)
        wired = []
        for line in script_lines:
            if "argument=" not in line:
                line = line + ",argument=" + synth
            wired.append(line)
        script_lines = wired
        notes.append("未被 ${args.} 引用的参数 %s 已合成 argument= 传给"
                     "脚本（Surge 不会自动传参）。" % "/".join(unused_args))
    elif unused_args:
        for k in unused_args:
            arguments.pop(k, None)
        # header already emitted; rebuild arguments lines without them
        out = [l for l in out if not l.startswith("#!arguments")]
        if arguments:
            pairs = ["%s:%s" % (k, fmt_argument_value(
                (v or {}).get("default", "") if isinstance(v, dict) else ""))
                for k, v in arguments.items()]
            out.insert(2, "#!arguments=%s" % ",".join(pairs))
    # duplicate script names get numeric suffixes
    seen_names, deduped = {}, []
    for line in script_lines:
        if "=" in line:
            nm, rest = line.split("=", 1)
            nm = nm.strip()
            seen_names[nm] = seen_names.get(nm, 0) + 1
            if seen_names[nm] > 1:
                line = "%s_%d =%s" % (nm, seen_names[nm], rest)
        deduped.append(line)
    script_lines = deduped

    _body = "\n".join(rule_lines + url_lines + map_local_lines
                        + header_lines + body_lines + script_lines)
    _undeclared = [arg_name(n) for n in sorted(set(re.findall(
        r"\{\{\{([^{}]+)\}\}\}", _body)))
        if arg_name(n) not in arguments]
    if _undeclared:
        for n in _undeclared:
            arguments[n] = {"default": ""}
        out = [l for l in out if not l.startswith("#!arguments=")]
        _pairs = ["%s:%s" % (k, fmt_argument_value(
            (v or {}).get("default", "") if isinstance(v, dict) else ""))
            for k, v in arguments.items()]
        out.insert(2, "#!arguments=%s" % ",".join(_pairs))
        notes.append("参数 %s 上游未声明，已补声明（默认空）。"
                     % "/".join(_undeclared))

    # ---- local supplements (see SUPPLEMENTS; survive daily upstream pull)
    supplement = SUPPLEMENTS.get(source_name)
    if supplement:
        for line in supplement.get("rules") or []:
            if line not in rule_lines:
                rule_lines.append(line)
        for line in supplement.get("map_local") or []:
            if line not in map_local_lines:
                map_local_lines.append(line)
        if supplement.get("note"):
            notes.append(supplement["note"])

    # ---- unsupported keys
    known_http = {"mitm", "mock", "url-rewrite", "header-rewrite",
                  "body-rewrite", "script", "force-http-engine"}
    for key in http:
        if key not in known_http:
            notes.append("http.%s 无 Surge 等价转换，已跳过。" % key)
    known_top = {"name", "desc", "description", "author", "homepage", "icon", "category",
                 "date", "version", "openUrl", "arguments", "arguments-version",
                 "rules", "http", "script-providers", "cron", "event"}
    for key in data:
        if key not in known_top:
            notes.append("顶层字段 %s 无 Surge 等价转换，已跳过。" % key)

    force_hosts = http.get("force-http-engine") or []
    if force_hosts:
        notes.append("http.force-http-engine 转为 [General] "
                     "force-http-engine-hosts（%APPEND% 追加）。")
    if notes:
        out.append("# 转换说明：" + " ".join(notes))
    out.append("")

    if force_hosts:
        out.append("[General]")
        out.append("force-http-engine-hosts = %%APPEND%% %s"
                   % ", ".join(subst(h, arguments) for h in force_hosts))
        out.append("")
    if rule_lines:
        out.append("[Rule]")
        out.extend(rule_lines)
        out.append("")
    if url_lines:
        out.append("[URL Rewrite]")
        out.extend(url_lines)
        out.append("")
    if map_local_lines:
        out.append("[Map Local]")
        out.extend(map_local_lines)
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
        # Surge (manual.nssurge.com/profile/host-list.html + profile/module.html):
        #   hostname = %APPEND% host[:port]; ":0" = all ports, Stash ":*" invalid
        hosts = [re.sub(r":\*$", ":0", subst(h, arguments).strip()) for h in hosts]
        out.append("hostname = %%APPEND%% %s" % ", ".join(hosts))
        out.append("")

    _text = "\n".join(out).rstrip() + "\n"
    _text = re.sub(r"\{\{\{([^{}]+)\}\}\}",
                   lambda m: "{{{%s}}}" % arg_name(m.group(1)), _text)
    return _text, extras


def convert_text(text, source_name=""):
    try:
        import yaml
        data = yaml.safe_load(text)
        if not isinstance(data, dict):
            data = {"_root": data}
    except ImportError:
        data = parse_yaml(text)
    return convert(data, source_name)


class _SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected is not None:
            before, after = urlsplit(req.full_url), urlsplit(redirected.full_url)
            if (after.scheme != "https" or before.hostname != after.hostname
                    or before.port != after.port):
                redirected.remove_header("Authorization")
        return redirected


def fetch(url, ua="stash-to-surge", timeout=60):
    headers = {"User-Agent": ua}
    token = os.environ.get("GITHUB_TOKEN")
    parsed = urlsplit(url)
    if token and parsed.scheme == "https" and parsed.hostname == "api.github.com":
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    opener = urllib.request.build_opener(_SafeRedirectHandler())
    with opener.open(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def load_excluded(path="exclude.json"):
    """Module names never to include (see exclude.json for reasons)."""
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return set()
    names = data.get("excluded", []) if isinstance(data, dict) else data
    return set(names)


def load_manual(path="manual-modules.json"):
    """Hand-maintained module paths that auto-conversion must never touch.

    These live in modules/ alongside converted outputs but do not come from
    upstream; stale cleanup and auto-discovery must leave them alone.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return set()
    paths = data.get("modules", []) if isinstance(data, dict) else data
    return set(paths)


def discover_sources():
    excluded = load_excluded()
    manual = load_manual()
    listing = json.loads(fetch(UPSTREAM_API))
    sources = []
    for item in sorted(listing, key=lambda x: x["name"].lower()):
        if item.get("type") == "file" and item["name"].endswith(".stoverride"):
            name = item["name"][:-len(".stoverride")]
            if name in excluded:
                print("excluded %s (exclude.json)" % name)
                continue
            if "modules/%s.sgmodule" % name in manual:
                print("skipped %s (manual-modules.json)" % name)
                continue
            sources.append({"name": name,
                            "output": "modules/%s.sgmodule" % name,
                            "url": UPSTREAM_RAW + item["name"]})
    return sources


def run_all(sources):
    manual = load_manual()
    ok, failed, all_extras = 0, [], {}
    for src in sources:
        if src["output"] in manual:
            print("skipped %s (manual-modules.json)" % src["output"])
            continue
        try:
            text = fetch(src["url"])
            result, extras = convert_text(text, src.get("name", ""))
            os.makedirs(os.path.dirname(src["output"]) or ".", exist_ok=True)
            with open(src["output"], "w", encoding="utf-8") as fh:
                fh.write(result)
            all_extras.update(extras)
            ok += 1
            print("converted %s -> %s" % (src["url"], src["output"]))
        except Exception as exc:  # one bad source must not kill the rest
            failed.append((src.get("name", src["url"]), exc))
            print("FAILED %s: %s" % (src["url"], exc), file=sys.stderr)
    for path, content in all_extras.items():
        if path in manual:
            print("skipped %s (manual-modules.json)" % path)
            continue
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content if content.endswith("\n") else content + "\n")
    # drop stale outputs no longer upstream / no longer referenced;
    # hand-maintained modules (manual-modules.json) are never removed
    keep = {src["output"] for src in sources} | manual
    if os.path.isdir("modules"):
        for fn in os.listdir("modules"):
            if "modules/" + fn not in keep:
                os.remove("modules/" + fn)
                print("removed stale modules/%s" % fn)
    # Protect scripts referenced by every final module, including outputs
    # retained after a failed fetch, not only hand-maintained modules.
    referenced_scripts = set()
    final_modules = set(manual)
    if os.path.isdir("modules"):
        final_modules.update(os.path.join("modules", fn)
                             for fn in os.listdir("modules")
                             if fn.endswith(".sgmodule"))
    for path in final_modules:
        try:
            with open(path, encoding="utf-8") as fh:
                referenced_scripts.update(re.findall(r"scripts/[\w.\-]+", fh.read()))
        except OSError:
            pass
    if os.path.isdir("scripts"):
        for fn in os.listdir("scripts"):
            if "scripts/" + fn not in all_extras and "scripts/" + fn not in referenced_scripts:
                os.remove("scripts/" + fn)
                print("removed stale scripts/%s" % fn)
    print("done: %d ok, %d failed, %d hosted scripts" % (ok, len(failed), len(all_extras)))
    for name, exc in failed:
        print("  failed: %s (%s)" % (name, exc), file=sys.stderr)
    return 0 if ok else 1


def update_readme(path, sources):
    lines = []
    for src in sources:
        title = src["name"]
        try:
            with open(src["output"], encoding="utf-8") as fh:
                first = fh.readline().strip()
            if first.startswith("#!name="):
                title = first[len("#!name="):]
        except OSError:
            pass
        lines.append("- **%s** (`%s`)\n  `%s%s`" % (title, src["name"], REPO_RAW, src["output"]))
    block = "<!-- MODULES:BEGIN -->\n" + "\n".join(lines) + "\n<!-- MODULES:END -->"
    with open(path, encoding="utf-8") as fh:
        readme = fh.read()
    readme = re.sub(r"<!-- MODULES:BEGIN -->.*?<!-- MODULES:END -->", block, readme, flags=re.S)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(readme)


def normalize_category(category, name="", desc=""):
    """Merge every upstream category into five (Zoe 2026-12-09):
    去广告 / 功能增强 / 会员解锁 / 网络隐私 / 其他. Author-name
    categories （奶思的模块/Google/zqzess...) are not categories;
    the source label already distinguishes them."""
    first = re.split(r"[,，、/]", (category or "").strip())[0].strip().lower()
    text = (name + " " + desc).lower()
    if first in ("去广告", "app adblock", "surge去广告", "🚫 ad block",
                 "奶思的模块"):
        return "去广告"
    if first in ("会员解锁", "解锁会员", "解锁", "内购解锁", "18+"):
        return "会员解锁"
    if first in ("网络隐私", "网络优化", "网络", "dns", "ipv6",
                 "网络检测"):
        return "网络隐私"
    if first in ("功能增强", "工具", "实用工具", "本地工具",
                 "utilities", "tweaks", "enhancement", "panels",
                 "影音", "定时任务", "签到", "ck获取", "配置管理",
                 "ai分流", "boxjs", "apple", "surge"):
        return "功能增强"
    if first in ("", "bookmarks", "basic", "key", "mk", "appraven"):
        return "其他"
    # author/series categories: classify by what the module does
    if re.search(r"会员|解锁|内购|vip|premium", text):
        return "会员解锁"
    if re.search(r"去广告|广告拦截|广告屏蔽|净化|adblock|去开屏", text):
        return "去广告"
    if re.search(r"dns|隐私|vpn|代理|分流", text):
        return "网络隐私"
    return "功能增强"


def _manual_formats(fn):
    """Format buttons for hand-maintained modules: surge plus any
    native-format original with the same stem already in the repo
    (e.g. huangdou qx/loon followed verbatim, Zoe 2026-12-22)."""
    stem = fn[:-len(".sgmodule")]
    formats = {"surge": REPO_RAW + "modules/" + urllib.parse.quote(fn)}
    for fmt, directory, exts in (
            ("loon", "loon", (".lpx", ".plugin")),
            ("qx", "qx", (".conf",)),
            ("stash", "stash", (".stoverride",)),
            ("shadowrocket", "shadowrocket", (".module",)),
            ("egern", "egern", (".sgmodule",))):
        for ext in exts:
            rel = "%s/%s%s" % (directory, stem, ext)
            if os.path.exists(rel):
                formats[fmt] = REPO_RAW + rel
                break
    return formats


def write_modules_index(path="modules.json"):
    """Static index for the surge模块 web page: one JSON file instead of
    GitHub API + per-module fetches (unauthenticated API rate limits and
    140+ requests made the page fail/slow on phones). Scans modules/ so
    hand-maintained modules are included too."""
    import urllib.parse
    # source label per output file, from multisource winners
    # (sources.json "site") and hand-maintained modules; shown on the
    # surge模块 web page (Zoe 2026-12-09: every module notes its source)
    source_by_file = {}
    formats_by_file = {}
    # updated_at/popularity for web page sorting (Zoe 2026-12-09),
    # computed by multisource.py into sources.json; None when unknown
    meta_by_file = {}
    try:
        with open("sources.json", encoding="utf-8") as fh:
            for src in json.load(fh):
                if src.get("output"):
                    base = os.path.basename(src["output"])
                    if src.get("fused_sources") and \
                            len(src["fused_sources"]) > 1:
                        # fused module: credit every contributing source
                        source_by_file[base] = "、".join(
                            src["fused_sources"])
                    elif src.get("site"):
                        source_by_file[base] = src["site"]
                    if src.get("formats"):
                        formats_by_file[base] = src["formats"]
                    meta_by_file[base] = {
                        "updated_at": src.get("updated_at"),
                        "popularity": src.get("popularity"),
                        "sites_count": src.get("sites_count"),
                        "candidates_count": src.get("candidates_count"),
                    }
    except (OSError, ValueError):
        pass
    manual_files = set()
    for manual_path in load_manual():
        manual_files.add(os.path.basename(manual_path))
        source_by_file[os.path.basename(manual_path)] = "手工"
        try:
            with open(manual_path, encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"#!desc=.*融合来源：(.+?)。?\s*$",
                                 line.strip())
                    if m:
                        source_by_file[os.path.basename(manual_path)] = \
                            m.group(1)
                        break
                    if line.startswith("["):
                        break
        except OSError:
            pass
    items = []
    if os.path.isdir("modules"):
        for fn in sorted(os.listdir("modules"), key=str.lower):
            if not fn.lower().endswith(".sgmodule"):
                continue
            name = fn[:-len(".sgmodule")]
            desc = ""
            category = ""
            header_date = None
            try:
                with open(os.path.join("modules", fn), encoding="utf-8", errors="replace") as fh:
                    for _ in range(15):
                        line = fh.readline()
                        if not line:
                            break
                        m = re.match(r"#!name=(.+)", line)
                        if m:
                            name = m.group(1).strip()
                        m = re.match(r"#!desc=(.+)", line)
                        if m:
                            desc = m.group(1).strip()
                        m = re.match(r"#!category=(.+)", line)
                        if m:
                            category = m.group(1).strip()
                        m = re.match(r"#!date=(\d{4})[-./](\d{1,2})[-./](\d{1,2})", line)
                        if m:
                            header_date = "%s-%02d-%02d" % (
                                m.group(1), int(m.group(2)), int(m.group(3)))
            except OSError:
                pass
            meta = meta_by_file.get(fn, {})
            items.append({
                "file": fn,
                "name": name,
                "desc": desc,
                "category": normalize_category(category, name, desc),
                "source": source_by_file.get(fn, "Rule-Hub"),
                "updated_at": meta.get("updated_at") or header_date,
                "popularity": meta.get("popularity"),
                "sites_count": meta.get("sites_count"),
                "candidates_count": meta.get("candidates_count"),
                # manual modules: native-format originals in repo
                # (FORMAT_FOLLOW) must show even if sources.json
                # still carries a stale surge-only entry
                "formats": ({**(formats_by_file.get(fn) or {}),
                             **_manual_formats(fn)}
                            if fn in manual_files
                            else formats_by_file.get(fn)
                            or _manual_formats(fn)),
                "url": REPO_RAW + "modules/" + urllib.parse.quote(fn),
            })
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(items, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print("modules.json: %d modules" % len(items))
    return len(items)


def main(argv):
    if len(argv) == 2 and argv[1] == "--index":
        write_modules_index()
        return 0
    if len(argv) >= 2 and argv[1] == "--discover":
        sources = discover_sources()
        print("discovered %d upstream modules" % len(sources))
        with open("sources.json", "w", encoding="utf-8") as fh:
            json.dump(sources, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        rc = run_all(sources)
        if os.path.exists("README.md"):
            update_readme("README.md", sources)
        write_modules_index()
        return rc
    if len(argv) == 3 and argv[1] == "--all":
        with open(argv[2], encoding="utf-8") as fh:
            sources = json.load(fh)
        excluded = load_excluded()
        sources = [s for s in sources if s.get("name") not in excluded]
        rc = run_all(sources)
        write_modules_index()
        return rc
    if len(argv) == 3:
        with open(argv[1], encoding="utf-8") as fh:
            text = fh.read()
        result, extras = convert_text(text, os.path.splitext(os.path.basename(argv[1]))[0])
        with open(argv[2], "w", encoding="utf-8") as fh:
            fh.write(result)
        for path, content in extras.items():
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(content)
        print("converted %s -> %s" % (argv[1], argv[2]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))

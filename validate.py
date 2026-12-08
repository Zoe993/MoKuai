#!/usr/bin/env python3
"""Strict Surge .sgmodule syntax validator.

Checks every modules/*.sgmodule against Surge's official module syntax
(manual.nssurge.com). Hard errors exit non-zero and fail CI so a broken
module is never committed; harmless community-convention differences
(e.g. Sub-Store's requires-body=1) are warnings only.

Historical bugs this must never let through again:
  - bare PROXY/GLOBAL policy (Stash built-ins, unknown to Surge)
  - argument declarations with empty default (ProxyHKG:) or an
    unquoted comma/# in the default
  - Body Rewrite in Stash order (pattern first); Surge wants the
    type first: http-response-jq <pattern> '<jq>'
  - URL Rewrite action `transparent` and `-` placeholder
    (Surge: `header` and `_`)
  - Header Rewrite in Stash order (pattern request-add ...)
  - MITM hostname `:*` port (Surge: `:0`)
  - residual Stash syntax: ${args}, no-track, http.mock
"""

import glob
import json
import os
import re
import shlex
import subprocess
import sys

ERRORS = []
WARNINGS = []


def err(path, lineno, msg):
    ERRORS.append("%s:%d: %s" % (path, lineno, msg))


def warn(path, lineno, msg):
    WARNINGS.append("%s:%d: %s" % (path, lineno, msg))


BUILTIN_POLICIES = {"DIRECT", "REJECT", "REJECT-DROP", "REJECT-TINYGIF"}
RULE_TYPES = {
    "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD",
    "IP-CIDR", "IP-CIDR6", "GEOIP", "IP-ASN", "URL-REGEX",
    "AND", "OR", "NOT", "FINAL", "RULE-SET", "DOMAIN-SET",
    "PROCESS-NAME", "DEST-PORT", "SRC-IP", "SRC-PORT", "PROTOCOL",
    "USER-AGENT", "SUBNET", "IN-PORT", "DEVICE-NAME", "MAC-ADDRESS",
    "CELLULAR-RADIO", "SSID", "BSSID", "SCRIPT", "DOMAIN-REGEX",
}
RULE_OPTIONS = {"pre-matching", "no-resolve", "extended-matching", "dns-failed"}
URL_ACTIONS = {
    "header", "302", "307", "reject", "reject-200", "reject-dict",
    "reject-array", "reject-img", "reject-tinygif",
}
HEADER_ACTIONS = {"header-add", "header-del", "header-replace", "header-replace-regex"}
BODY_TYPES = {"http-request", "http-response", "http-request-jq", "http-response-jq"}
SCRIPT_TYPES = {
    "http-request", "http-response", "cron", "generic", "event",
    "rule", "dns", "tls", "network-changed",
}
SECTIONS = {
    "General", "Proxy", "Proxy Group", "Rule", "Host", "URL Rewrite",
    "Header Rewrite", "Body Rewrite", "Map Local", "Script", "Panel",
    "MITM", "Keystore",
}
PLACEHOLDER_RE = re.compile(r"\{\{\{([A-Za-z0-9_-]+)\}\}\}")


def split_top(text, sep=","):
    """Split on sep outside quotes and parentheses."""
    parts, buf, depth, quote = [], [], 0, None
    for ch in text:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth -= 1
            buf.append(ch)
        elif ch == sep and depth == 0:
            parts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    parts.append("".join(buf))
    return parts


def parse_arguments(path, lineno, value):
    """#!arguments=name:value,...  (manual: profile/module.html)"""
    args = {}
    for item in split_top(value):
        item = item.strip()
        if not item:
            err(path, lineno, "empty item in #!arguments (unquoted comma in a default?)")
            continue
        if ":" not in item:
            err(path, lineno, "argument %r has no ':' (want name:value)" % item)
            continue
        name, default = item.split(":", 1)
        name, default = name.strip(), default.strip()
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            err(path, lineno, "bad argument name %r" % name)
            continue
        if name in args:
            err(path, lineno, "duplicate argument %r" % name)
        if default == "":
            err(path, lineno,
                "argument %s: has empty default (Surge rejects this; use %s:\"\")"
                % (name, name))
        elif default[0] in "\"'" and not (len(default) >= 2 and default[-1] == default[0]):
            err(path, lineno, "argument %s default has unbalanced quote" % name)
        elif default[0] not in "\"'" and "#" in default:
            err(path, lineno, "argument %s default contains unquoted #" % name)
        args[name] = default.strip("\"'")
    return args


def check_rule(path, lineno, line, group_names):
    if "no-track" in line:
        err(path, lineno, "residual Stash no-track marker")
    parts = split_top(line)
    rtype = parts[0].strip()
    if rtype not in RULE_TYPES:
        err(path, lineno, "unknown rule type %r" % rtype)
        return
    if line.count("(") != line.count(")"):
        err(path, lineno, "unbalanced parentheses in rule")
        return
    rest = [p.strip() for p in parts[1:]]
    options = []
    while rest and rest[-1] in RULE_OPTIONS:
        options.append(rest.pop())
    if not rest:
        err(path, lineno, "rule has no policy")
        return
    policy = rest[-1]
    if rtype not in ("AND", "OR", "NOT", "FINAL") and len(rest) < 2:
        err(path, lineno, "rule missing value/policy")
        return
    if policy in ("PROXY", "GLOBAL"):
        err(path, lineno, "bare %s policy is unknown to Surge (use a {{{policy}}} argument)" % policy)
    elif policy in BUILTIN_POLICIES or PLACEHOLDER_RE.fullmatch(policy) or policy in group_names:
        pass
    else:
        err(path, lineno, "unknown bare policy %r (modules must use built-ins or {{{arguments}}})" % policy)
    if "pre-matching" in options and policy == "DIRECT":
        err(path, lineno, "pre-matching only works with REJECT-family policies")


def shlex_split(path, lineno, line):
    try:
        return shlex.split(line)
    except ValueError as exc:
        err(path, lineno, "unbalanced quotes: %s" % exc)
        return None


def check_url_rewrite(path, lineno, line):
    toks = shlex_split(path, lineno, line)
    if toks is None:
        return
    if len(toks) != 3:
        err(path, lineno, "URL Rewrite wants exactly: pattern replacement action (got %d fields)" % len(toks))
        return
    _pattern, replacement, action = toks
    if action == "transparent":
        err(path, lineno, "Stash action 'transparent' (Surge: 'header')")
    elif action not in URL_ACTIONS:
        err(path, lineno, "unknown URL Rewrite action %r" % action)
    if action.startswith("reject"):
        if replacement == "-":
            err(path, lineno, "reject placeholder '-' is Stash style (Surge: '_')")
        elif replacement != "_":
            err(path, lineno, "reject replacement must be '_' (got %r)" % replacement)
    elif replacement in ("_", "-"):
        err(path, lineno, "action %s needs a real replacement URL" % action)


def check_header_rewrite(path, lineno, line):
    toks = shlex_split(path, lineno, line)
    if toks is None:
        return
    if toks[0] not in ("http-request", "http-response"):
        err(path, lineno, "Header Rewrite must start with http-request/http-response (Stash order?)")
        return
    if len(toks) < 4 or toks[2] not in HEADER_ACTIONS:
        err(path, lineno, "Header Rewrite wants: type pattern header-* ...")
        return
    action = toks[2]
    want = {"header-del": 4, "header-add": 5, "header-replace": 5,
            "header-replace-regex": 6}[action]
    if len(toks) < want:
        err(path, lineno, "%s needs at least %d fields" % (action, want))


def check_body_rewrite(path, lineno, line, arguments, jq_available):
    first = line.split(" ", 1)[0]
    if first not in BODY_TYPES:
        err(path, lineno,
            "Body Rewrite must start with http-request/http-response[-jq] "
            "(pattern-first is Stash order and silently does nothing in Surge)")
        return
    if len(line.split(" ")) < 3:
        err(path, lineno, "Body Rewrite missing pattern/expression")
        return
    if first.endswith("-jq"):
        toks = shlex_split(path, lineno, line)
        if toks is None:
            return
        if len(toks) != 3:
            err(path, lineno, "jq Body Rewrite wants exactly: type pattern 'expression'")
            return
        expr = PLACEHOLDER_RE.sub(lambda m: arguments.get(m.group(1), "true"), toks[2])
        if jq_available and not expr.startswith("jq-path="):
            proc = subprocess.run(
                ["jq", "-n", expr], capture_output=True, text=True, timeout=10)
            # jq exit 3 = compile error; 5 = runtime error on null input (fine)
            if proc.returncode == 3:
                err(path, lineno, "jq expression does not compile: %s"
                    % proc.stderr.strip().splitlines()[-1][:160])
    else:
        naive = line.split(" ")[2:]
        if len(naive) % 2 != 0:
            err(path, lineno, "regex Body Rewrite needs regex/replacement pairs")
        for tok in naive:
            if tok[:1] in "\"'":
                if len(tok) < 2 or tok[-1] != tok[0]:
                    err(path, lineno, "unbalanced quote in Body Rewrite token %r" % tok[:40])
            elif '"' in tok or "'" in tok:
                err(path, lineno,
                    "unquoted quote in Body Rewrite token %r (wrap it in quotes)"
                    % tok[:40])


def check_script(path, lineno, line):
    if "=" not in line:
        err(path, lineno, "Script line wants: name = type=...,script-path=...")
        return
    name, rest = line.split("=", 1)
    if not name.strip():
        err(path, lineno, "Script line has empty name")
        return
    params = {}
    known = ("type|pattern|script-path|script-update-interval|requires-body|"
             "binary-body-mode|max-size|timeout|argument|cronexp|debug|"
             "enable|engine|wake-system|allow-other-hosts")
    for item in re.split(r",\s*(?=(?:%s)=)" % known, rest.strip()):
        item = item.strip()
        if not item:
            continue
        if "=" not in item:
            err(path, lineno, "bad script parameter %r" % item)
            continue
        key, value = item.split("=", 1)
        params[key.strip()] = value.strip()
    stype = params.get("type")
    if stype not in SCRIPT_TYPES:
        err(path, lineno, "unknown script type %r" % stype)
    if "script-path" not in params:
        err(path, lineno, "script missing script-path")
    if stype in ("http-request", "http-response") and "pattern" not in params:
        err(path, lineno, "http script missing pattern")
    if stype == "cron" and "cronexp" not in params:
        err(path, lineno, "cron script missing cronexp")
    for key in ("requires-body", "binary-body-mode"):
        if params.get(key) in ("0", "1"):
            warn(path, lineno, "%s=%s (official style is true/false; harmless)"
                 % (key, params[key]))


def check_panel(path, lineno, line):
    if "=" not in line:
        err(path, lineno, "Panel line wants: name = title=...,script-name=...")
        return
    _name, rest = line.split("=", 1)
    params = {}
    for item in split_top(rest.strip()):
        if "=" in item:
            key, value = item.split("=", 1)
            params[key.strip()] = value.strip()
    if "script-name" not in params:
        err(path, lineno, "Panel missing script-name")
    if params.get("style") not in (None, "info", "alert", "error", "good"):
        warn(path, lineno, "unknown Panel style %r" % params.get("style"))


def check_mitm(path, lineno, line):
    if not line.startswith("hostname"):
        err(path, lineno, "unexpected [MITM] line (only hostname is allowed in modules)")
        return
    value = line.split("=", 1)[1].strip() if "=" in line else ""
    if ":*" in value:
        err(path, lineno, "MITM hostname ':*' port is Stash style (Surge: ':0')")
    if not value.startswith(("%APPEND%", "%INSERT%")):
        warn(path, lineno, "MITM hostname without %APPEND% overrides the profile list")
    hosts = value.replace("%APPEND%", "").replace("%INSERT%", "")
    for host in hosts.split(","):
        host = host.strip()
        if host and not re.fullmatch(r"[\w.*?-]+(:\d+)?", host):
            err(path, lineno, "bad MITM hostname %r" % host)


def validate_file(path, jq_available):
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    header = {}
    arguments = {}
    section = None
    group_names = set()
    script_names = {}
    placeholders = {}  # name -> first lineno

    # first pass: proxy group names defined by the module itself
    for line in lines:
        s = line.strip()
        if s.startswith("["):
            section = s.strip("[]")
        elif section == "Proxy Group" and "=" in s and not s.startswith("#"):
            group_names.add(s.split("=", 1)[0].strip())

    section = None
    seen_section = False
    for lineno, line in enumerate(lines, 1):
        s = line.strip()
        for m in PLACEHOLDER_RE.finditer(line):
            placeholders.setdefault(m.group(1), lineno)
        if not s:
            continue
        if s.startswith("#!"):
            if seen_section:
                err(path, lineno, "#! header line after first section")
            if "=" not in s:
                err(path, lineno, "malformed #! header line")
                continue
            key, value = s[2:].split("=", 1)
            header[key.strip()] = value.strip()
            if key.strip() == "arguments":
                arguments = parse_arguments(path, lineno, value.strip())
            continue
        if s.startswith("#"):
            continue
        if "${args" in s:
            err(path, lineno, "residual Stash ${args} placeholder")
        if "http.mock" in s:
            err(path, lineno, "residual Stash http.mock")
        if s.startswith("[") and s.endswith("]"):
            section = s[1:-1].strip()
            seen_section = True
            if section not in SECTIONS and not section.startswith(("WireGuard", "Tailscale")):
                err(path, lineno, "unknown section [%s]" % section)
            continue
        if section is None:
            err(path, lineno, "content before first section")
            continue
        if section == "Rule":
            check_rule(path, lineno, s, group_names)
        elif section == "URL Rewrite":
            check_url_rewrite(path, lineno, s)
        elif section == "Header Rewrite":
            check_header_rewrite(path, lineno, s)
        elif section == "Body Rewrite":
            check_body_rewrite(path, lineno, s, arguments, jq_available)
        elif section == "Script":
            check_script(path, lineno, s)
            name = s.split("=", 1)[0].strip()
            if name in script_names:
                warn(path, lineno, "duplicate script name %r (first at line %d)"
                     % (name, script_names[name]))
            script_names.setdefault(name, lineno)
        elif section == "Panel":
            check_panel(path, lineno, s)
        elif section == "MITM":
            check_mitm(path, lineno, s)
        elif section == "Host":
            if "=" not in s:
                err(path, lineno, "[Host] line wants: domain = address")

    for key in ("name", "desc"):
        if not header.get(key):
            err(path, 1, "missing #!%s header" % key)
    for name, lineno in placeholders.items():
        if name not in arguments:
            err(path, lineno, "placeholder {{{%s}}} not declared in #!arguments" % name)
    for name in arguments:
        if name not in placeholders:
            warn(path, 1, "argument %s declared but never used" % name)


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    pattern = os.path.join(root, "modules", "*.sgmodule")
    files = sorted(glob.glob(pattern))
    if not files:
        print("validate: no modules found at %s" % pattern)
        return 1
    jq_available = subprocess.run(
        ["which", "jq"], capture_output=True).returncode == 0
    if not jq_available:
        print("validate: WARNING jq not found, jq compile checks skipped")
    for path in files:
        validate_file(os.path.relpath(path, root), jq_available)
    for msg in WARNINGS:
        print("WARN  " + msg)
    for msg in ERRORS:
        print("ERROR " + msg)
    print("validate: %d modules, %d errors, %d warnings"
          % (len(files), len(ERRORS), len(WARNINGS)))
    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

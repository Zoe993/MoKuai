#!/usr/bin/env python3
"""Strict Surge .sgmodule validator, section by section against the
official manual (manual.nssurge.com). Every check cites its manual page.

Policy: a construct the manual defines is validated exactly as defined
(enum values, field counts, order, quoting, value formats); a construct
the manual does not define is a hard error when an official equivalent
exists (convert.py must map it), and a warning when it is a harmless
community convention Surge tolerates (unknown #! metadata fields are
kept in the header per tools/http-api.html; unknown rule parameters are
silently ignored per rules/overview.html).

Historical bugs covered as special cases of the above:
  bare PROXY/GLOBAL policy; empty/unquoted-comma argument defaults;
  Body Rewrite pattern-first (Stash order); URL Rewrite `transparent`,
  `-` placeholder and reject-dict/array/200/img variants (official
  equivalent: [Map Local]); Header Rewrite Stash order; MITM `:*`;
  DST-PORT / NETWORK rule types (official: DEST-PORT / PROTOCOL);
  residual ${args} / no-track / http.mock.
"""

import glob
import ipaddress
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


# --- profile/module.html -------------------------------------------------
# A module may override only these sections. [Proxy]/[Proxy Group] cannot
# be adjusted by a module at all; [Keystore]/[Replica] are not patchable.
MODULE_SECTIONS = {
    "General", "MITM", "Ponte", "DHCP", "MTProto", "Snell Server",
    "Rule", "Script", "URL Rewrite", "Header Rewrite", "Body Rewrite",
    "Map Local", "Host", "IP Rewrite", "SSID Setting", "Panel",
}
MODULE_SECTION_PREFIXES = ("WireGuard", "Tailscale", "Ruleset")
# Metadata the manual defines: name/desc/system/arguments/arguments-desc/
# requirement (profile/module.html) and version (tools/cli.html).
# Anything else (category/author/homepage/icon/...) is community
# convention: Surge keeps unknown #! fields in the header without
# interpreting them (tools/http-api.html), so it is kept, not an error.
OFFICIAL_HEADER_KEYS = {
    "name", "desc", "system", "arguments", "arguments-desc",
    "requirement", "version",
}
SYSTEM_VALUES = {"mac", "ios", "tvos"}  # profile/module.html: #!system=mac
REQUIREMENT_VARS = {  # profile/module.html + profile/requirement.html
    "CORE_VERSION", "SYSTEM", "SYSTEM_VERSION", "DEVICE_MODEL",
    "LANGUAGE", "DEVICE_NAME",
}

# --- rules/overview.html (type index) + policies/reject.html -------------
RULE_TYPES = {
    "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD",
    "DOMAIN-SET", "IP-CIDR", "IP-CIDR6", "GEOIP", "IP-ASN",
    "USER-AGENT", "URL-REGEX", "PROCESS-NAME", "DEST-PORT", "SRC-PORT",
    "IN-PORT", "SRC-IP", "DEVICE-NAME", "MAC-ADDRESS", "PROTOCOL",
    "HOSTNAME-TYPE", "SUBNET", "CELLULAR-RADIO", "CELLULAR-CARRIER",
    "AND", "OR", "NOT", "SCRIPT", "RULE-SET", "FINAL",
}
# Built-in policies: policies/built-in.html + policies/reject.html.
BUILTIN_POLICIES = {
    "DIRECT", "REJECT", "REJECT-DROP", "REJECT-NO-DROP", "REJECT-TINYGIF",
    "CELLULAR", "CELLULAR-ONLY", "HYBRID", "NO-HYBRID",
}
REJECT_FAMILY = {"REJECT", "REJECT-DROP", "REJECT-NO-DROP", "REJECT-TINYGIF"}
# Rule parameter applicability table: rules/overview.html.
FLAG_APPLIES = {
    "no-resolve": {"IP-CIDR", "IP-CIDR6", "GEOIP", "IP-ASN",
                   "RULE-SET", "DOMAIN-SET"},
    "dns-failed": {"FINAL"},
    "extended-matching": {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD",
                          "DOMAIN-WILDCARD", "URL-REGEX",
                          "RULE-SET", "DOMAIN-SET"},
    "include-children": {"PROCESS-NAME"},
    "requires-resolve": {"SCRIPT"},
    # policies/reject.html: pre-matching supported types.
    "pre-matching": {"DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD",
                     "DOMAIN-SET", "DOMAIN-WILDCARD", "IP-CIDR", "IP-CIDR6",
                     "GEOIP", "IP-ASN", "AND", "OR", "NOT", "RULE-SET",
                     "SUBNET", "CELLULAR-RADIO", "CELLULAR-CARRIER",
                     "DEST-PORT", "SRC-PORT", "SRC-IP"},
}
KV_APPLIES = {
    "notification-text": None,        # any rule (rules/overview.html)
    "notification-interval": None,    # any rule, seconds
    "always-capture": None,           # any rule
    "update-interval": {"RULE-SET", "DOMAIN-SET"},
}
PROTOCOL_VALUES = {"TCP", "UDP", "HTTP", "HTTPS", "QUIC", "STUN",
                   "MTProto", "DOH", "DOH3", "DOQ", "DOT", "DNS"}

# --- http/url-rewrite.html ----------------------------------------------
# Official actions only: header | 302 | 307 | reject (type may be omitted,
# defaulting to header). reject-dict/array/200/img/tinygif are NOT in the
# manual; the official equivalent is [Map Local] (http/map-local.html),
# so convert.py maps them and this validator rejects them.
URL_ACTIONS = {"header", "302", "307", "reject"}
URL_REJECT_VARIANTS = {"reject-dict", "reject-array", "reject-200",
                       "reject-img", "reject-tinygif", "reject-drop"}

# --- http/header-rewrite.html -------------------------------------------
HEADER_ACTIONS = {"header-add", "header-del", "header-replace",
                  "header-replace-regex"}

# --- http/body-rewrite.html ---------------------------------------------
BODY_TYPES = {"http-request", "http-response",
              "http-request-jq", "http-response-jq"}

# --- http/map-local.html -------------------------------------------------
MAP_LOCAL_TYPES = {"file", "text", "tiny-gif", "base64"}
MAP_LOCAL_KEYS = {"data-type", "data", "status-code", "header",
                  "update-interval"}

# --- scripting/overview.html --------------------------------------------
# Seven script types; unknown type string rejects the line.
SCRIPT_TYPES = {"http-request", "http-response", "rule", "dns",
                "event", "cron", "generic"}
SCRIPT_KEYS = {
    "type", "script-path", "script-update-interval", "timeout",
    "argument", "engine", "debug", "pattern", "requires-body",
    "max-size", "binary-body-mode", "event-name", "cronexp",
    "wake-system", "enable", "allow-other-hosts", "ability",
}
EVENT_NAMES = {"network-changed", "notification",
               "engine-started", "profile-reloaded"}
ENGINE_VALUES = {"auto", "jsc", "webview"}

# --- tools/panel.html ----------------------------------------------------
PANEL_KEYS = {"title", "content", "style", "script-name",
              "update-interval", "icon", "icon-color"}
PANEL_STYLES = {"good", "info", "alert", "error"}

# --- profile/module.html: MITM fields a module may manipulate -----------
MITM_MODULE_KEYS = {"hostname", "client-source-address",
                    "skip-server-cert-verify", "tcp-connection", "h2"}

PLACEHOLDER_RE = re.compile(r"\{\{\{([^{}]+)\}\}\}")
HOSTNAME_RE = re.compile(
    r"(\*\.)?[A-Za-z0-9_]([A-Za-z0-9_-]*[A-Za-z0-9_])?"
    r"(\.[A-Za-z0-9_]([A-Za-z0-9_-]*[A-Za-z0-9_])?)*\.?")


def split_top(text, sep=","):
    """Split on sep outside quotes/parens/char-classes; backslash escapes
    the next char (so \\( and \\, do not count), and a quote only opens
    a quoted region at the start of a value (after sep, '=' or '('), so an
    apostrophe inside a USER-AGENT value cannot swallow later separators."""
    parts, buf, depth, quote, in_class = [], [], 0, None, False
    i = 0
    while i < len(text):
        ch = text[i]
        if quote:
            buf.append(ch)
            if ch == "\\" and quote == '"' and i + 1 < len(text):
                buf.append(text[i + 1]); i += 2; continue
            if ch == quote:
                quote = None
            i += 1; continue
        if ch == "\\" and i + 1 < len(text):
            buf.append(ch); buf.append(text[i + 1]); i += 2; continue
        if in_class:
            buf.append(ch)
            if ch == "]":
                in_class = False
            i += 1; continue
        if ch == "[":
            in_class = True; buf.append(ch); i += 1; continue
        if ch in "\"'":
            prev = "".join(buf).rstrip()
            if not prev or prev[-1] in (sep, "=", "(", ":"):
                quote = ch
            buf.append(ch); i += 1; continue
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == sep and depth == 0:
            parts.append("".join(buf)); buf = []; i += 1; continue
        buf.append(ch); i += 1
    parts.append("".join(buf))
    return parts


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


_ICU_ESCAPES = set("dDwWsSbBAzZfnrtv0123456789pPQExuU")


def _icu_to_python(pattern):
    """Translate ICU-only constructs so Python re can compile-check the
    pattern Surge (ICU) will actually run. Placeholders become a dummy."""
    p = PLACEHOLDER_RE.sub("X", pattern)
    # \Q...\E literal quoting
    p = re.sub(r"\\Q(.*?)\\E",
               lambda m: re.escape(m.group(1)), p, flags=re.S)
    p = re.sub(r"\\[pP]\{[^}]*\}", ".", p)
    p = p.replace("(?|", "(?:")
    p = re.sub(r"\(\?<([A-Za-z][A-Za-z0-9_]*)>", r"(?P<\1>", p)
    p = re.sub(r"\(\?'([A-Za-z][A-Za-z0-9_]*)'", r"(?P<\1>", p)
    # possessive quantifiers -> greedy (compile check only)
    p = re.sub(r"([*+?]|\{\d+,?\d*\})\+", r"\1", p)
    p = re.sub(r"\^\*", "^", p)  # ICU allows quantifying the anchor
    p = re.sub(r"\\([A-Za-z])",
               lambda m: m.group(0) if m.group(1) in _ICU_ESCAPES
               else m.group(1), p)
    return p


def _brackets_balanced(pattern):
    depth = {"(": 0, "[": 0}
    in_class = False
    i = 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "\\":
            i += 2; continue
        if in_class:
            if ch == "]":
                in_class = False
        elif ch == "[":
            in_class = True; depth["["] += 1
        elif ch == "]":
            depth["["] -= 1
        elif ch == "(":
            depth["("] += 1
        elif ch == ")":
            depth["("] -= 1
            if depth["("] < 0:
                return False
        i += 1
    return depth["("] == 0 and not in_class


def check_regex(path, lineno, pattern, what="pattern"):
    # Surge patterns are ICU regexes. Compile-check after ICU->Python
    # translation; a failure then is a real syntax error in ICU too.
    # Semantic lints catch patterns that compile but cannot match as
    # intended (audit 2026-12-09: ^*.host over-broad, \c dead rule).
    if pattern.startswith("^*"):
        warn(path, lineno,
             "%s %r starts with '^*' (quantified anchor): matches the "
             "host substring anywhere in the URL, not just the host"
             % (what, pattern[:60]))
    for m in re.finditer(r"\\([A-Za-z])", pattern):
        if m.group(1) not in _ICU_ESCAPES:
            warn(path, lineno,
                 "%s %r uses unknown escape \\%s (ICU treats it as a "
                 "control/literal char; likely a typo for %s)"
                 % (what, pattern[:60], m.group(1), m.group(1)))
            break
    if not _brackets_balanced(pattern):
        err(path, lineno, "%s regex has unbalanced brackets: %r"
            % (what, pattern[:80]))
        return
    try:
        re.compile(_icu_to_python(pattern))
    except re.error as exc:
        # [\w-.] style classes are legal ICU/JS but not Python.
        fixed = re.sub(r"\[([^\]]*?)\]",
                       lambda m: "[" + m.group(1).replace("-.", "\\-.") + "]",
                       _icu_to_python(pattern))
        try:
            re.compile(fixed)
        except re.error:
            err(path, lineno, "%s regex does not compile (ICU): %s in %r"
                % (what, exc, pattern[:80]))


def is_placeholder(value):
    return bool(PLACEHOLDER_RE.fullmatch(value.strip()))


def dummy_placeholders(value):
    """Replace {{{parameter}}} placeholders with a dummy before syntax
    checks (same approach as _icu_to_python). "0" is valid both as a
    hostname label and as a port, so embedded forms like
    *.{{{domain}}} and example.com:{{{port}}} check cleanly. The
    #!arguments default itself is not validated here."""
    return PLACEHOLDER_RE.sub("0", value)


# ------------------------------------------------------------------ header

def parse_arguments(path, lineno, value):
    """#!arguments=name:value,... (profile/module.html Parameter Tables).

    Names: letters, numbers, underscores only. A colon introduces the
    default; Surge rejects an empty unquoted default and splits unquoted
    values on commas, so empty/comma/# defaults must be quoted.
    """
    args = {}
    if not value:
        err(path, lineno, "#!arguments is empty")
        return args
    for item in split_top(value):
        item = item.strip()
        if not item:
            err(path, lineno,
                "empty item in #!arguments (unquoted comma in a default?)")
            continue
        if ":" not in item:
            # Manual: default is optional, bare name is legal -- but our
            # converter always emits a default; flag for review as warning.
            if re.fullmatch(r"[A-Za-z0-9_]+", item):
                warn(path, lineno,
                     "argument %s has no default value" % item)
                args[item] = ""
            else:
                err(path, lineno, "malformed argument declaration %r" % item)
            continue
        name, default = item.split(":", 1)
        name, default = name.strip(), default.strip()
        if not re.fullmatch(r"[A-Za-z0-9_]+", name):
            err(path, lineno,
                "argument name %r: only letters, numbers, underscores "
                "(profile/module.html)" % name)
            continue
        if name in args:
            err(path, lineno, "duplicate argument %r" % name)
        if default == "":
            err(path, lineno,
                'argument %s: has empty default (Surge rejects this; '
                'use %s:"")' % (name, name))
        elif default[0] in "\"'":
            if not (len(default) >= 2 and default[-1] == default[0]):
                err(path, lineno,
                    "argument %s default has unbalanced quote" % name)
        elif "#" in default:
            err(path, lineno, "argument %s default contains unquoted #" % name)
        args[name] = unquote(default)
    return args


def check_requirement(path, lineno, value):
    # profile/module.html Requirements + profile/requirement.html:
    # variables CORE_VERSION/SYSTEM/... with comparison/logical operators.
    for var in re.findall(r"\b[A-Z][A-Z_]{2,}\b", value):
        if var not in REQUIREMENT_VARS and var not in ("AND", "OR", "NOT",
                                                       "BEGINSWITH",
                                                       "CONTAINS",
                                                       "ENDSWITH", "LIKE",
                                                       "MATCHES"):
            err(path, lineno, "#!requirement uses unknown variable %r" % var)
    if value.count("(") != value.count(")"):
        err(path, lineno, "#!requirement has unbalanced parentheses")


# -------------------------------------------------------------------- rule

def check_rule_value(path, lineno, rtype, value):
    """Per-type VALUE formats (rules/*.html). Placeholders skip checks."""
    v = unquote(value)
    if not v:
        err(path, lineno, "%s rule has empty value" % rtype)
        return
    if is_placeholder(v) or "{{{" in v:
        return
    if rtype in ("DOMAIN", "DOMAIN-SUFFIX"):
        if not HOSTNAME_RE.fullmatch(v):
            err(path, lineno, "%s value %r is not a hostname" % (rtype, v))
    elif rtype == "DOMAIN-WILDCARD":
        if not re.fullmatch(r"[\w.*?\-]+", v):
            err(path, lineno, "DOMAIN-WILDCARD value %r is malformed" % v)
    elif rtype == "DOMAIN-KEYWORD":
        if any(c in v for c in " \t"):
            err(path, lineno, "DOMAIN-KEYWORD value %r contains space" % v)
    elif rtype in ("IP-CIDR", "IP-CIDR6"):
        try:
            net = ipaddress.ip_network(v, strict=False)
            want = 4 if rtype == "IP-CIDR" else 6
            if net.version != want:
                err(path, lineno, "%s value %r is IPv%d" % (rtype, v,
                                                            net.version))
        except ValueError:
            err(path, lineno, "%s value %r is not a CIDR range" % (rtype, v))
    elif rtype == "GEOIP":
        # rules/ip.html: two-letter code (case-insensitive) or UNKNOWN
        if not re.fullmatch(r"[A-Za-z]{2}|UNKNOWN", v):
            err(path, lineno, "GEOIP value %r is not a country code" % v)
    elif rtype == "IP-ASN":
        # rules/ip.html: bare number, AS-prefixed, or UNKNOWN
        if not re.fullmatch(r"(AS)?\d+|UNKNOWN", v, re.I):
            err(path, lineno, "IP-ASN value %r is not a number" % v)
    elif rtype in ("DEST-PORT", "SRC-PORT", "IN-PORT"):
        # rules/source-and-port.html: number, range, or >=n / <=n
        m = re.fullmatch(r"(?:>=|<=)?(\d+)(?:-(\d+))?", v)
        if not m or int(m.group(1)) > 65535 or \
                (m.group(2) and int(m.group(2)) > 65535):
            err(path, lineno, "%s value %r is not a port/range" % (rtype, v))
    elif rtype == "SRC-IP":
        try:
            ipaddress.ip_network(v, strict=False)
        except ValueError:
            err(path, lineno, "SRC-IP value %r is not an IP/CIDR" % v)
    elif rtype == "PROTOCOL":
        if v.upper() not in {x.upper() for x in PROTOCOL_VALUES}:
            err(path, lineno, "PROTOCOL value %r not in %s"
                % (v, sorted(PROTOCOL_VALUES)))
    elif rtype == "MAC-ADDRESS":
        if not re.fullmatch(r"([0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}", v):
            err(path, lineno, "MAC-ADDRESS value %r is malformed" % v)
    elif rtype == "SUBNET":
        # rules/protocol-and-network.html: TYPE:/SSID:/BSSID:/ROUTER:/
        # MCCMNC: forms, plus bare legacy values
        if ":" in v and not re.match(
                r"^(TYPE|SSID|BSSID|ROUTER|MCCMNC):", v):
            err(path, lineno,
                "SUBNET value %r wants TYPE:/SSID:/BSSID:/ROUTER: form" % v)
    elif rtype == "URL-REGEX":
        check_regex(path, lineno, v, "URL-REGEX value")
    elif rtype in ("RULE-SET", "DOMAIN-SET"):
        if not (v.startswith(("http://", "https://"))
                or re.fullmatch(r"[\w.\-/]+", v)):
            err(path, lineno, "%s value %r is not a URL/name/path"
                % (rtype, v))


def split_subrules(path, lineno, text):
    """Logical rule body: ((sub),(sub),...) -> [sub, ...] (rules/logical.html)."""
    text = text.strip()
    if not (text.startswith("((") and text.endswith("))")):
        err(path, lineno,
            "logical rule wants AND,((sub),(sub)),POLICY form")
        return None
    inner = text[1:-1]
    subs, depth, buf, quote = [], 0, [], None
    for ch in inner:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
            buf.append(ch)
        elif ch == "(":
            depth += 1
            if depth > 1:
                buf.append(ch)
        elif ch == ")":
            depth -= 1
            if depth == 0:
                subs.append("".join(buf))
                buf = []
            else:
                buf.append(ch)
        elif ch == "," and depth == 0:
            continue
        else:
            buf.append(ch)
    if depth != 0:
        err(path, lineno, "logical rule has unbalanced parentheses")
        return None
    return subs


def check_subrule(path, lineno, text, depth):
    # rules/logical.html: sub-rules carry no policy; FINAL cannot be a
    # sub-rule; nesting depth <= 10; pre-matching cannot be on a sub-rule.
    if depth > 10:
        err(path, lineno, "logical rule nesting deeper than 10")
        return
    parts = [p.strip() for p in split_top(text)]
    rtype = parts[0] if parts else ""
    if rtype in ("AND", "OR", "NOT"):
        # nested logical: AND,((...),(...)) -- rejoin the parenthesised body
        body = text.split(",", 1)[1] if "," in text else ""
        subs = split_subrules(path, lineno, body)
        if subs is None:
            return
        if rtype == "NOT" and len(subs) != 1:
            err(path, lineno, "NOT takes exactly one sub-rule")
        for sub in subs:
            check_subrule(path, lineno, sub, depth + 1)
        return
    if rtype == "FINAL":
        err(path, lineno, "FINAL cannot be a sub-rule (rules/logical.html)")
        return
    if rtype not in RULE_TYPES:
        err(path, lineno,
            "unknown sub-rule type %r (official types only; Stash "
            "DST-PORT/NETWORK map to DEST-PORT/PROTOCOL)" % rtype)
        return
    if len(parts) < 2:
        err(path, lineno, "sub-rule %s missing value" % rtype)
        return
    check_rule_value(path, lineno, rtype, parts[1])
    for opt in parts[2:]:
        if opt == "pre-matching":
            err(path, lineno,
                "pre-matching cannot be placed on a sub-rule "
                "(rules/logical.html)")
        elif opt in FLAG_APPLIES:
            if rtype not in FLAG_APPLIES[opt]:
                err(path, lineno,
                    "flag %s does not apply to %s (rules/overview.html)"
                    % (opt, rtype))
        elif "=" in opt and opt.split("=", 1)[0] in KV_APPLIES:
            pass
        else:
            err(path, lineno,
                "sub-rule %s has unexpected field %r (sub-rules carry "
                "no policy)" % (rtype, opt))


def check_rule(path, lineno, line, arguments):
    if "no-track" in line:
        err(path, lineno, "residual Stash no-track marker")
    # Inline comments //, #, ; allowed at end of a rule line
    # (rules/overview.html); our converter emits none, so a trailing
    # comment marker inside the value would be a quoting bug.
    parts = [p.strip() for p in split_top(line)]
    rtype = parts[0]
    if rtype not in RULE_TYPES:
        err(path, lineno,
            "unknown rule type %r (rules/overview.html type index; "
            "Stash DST-PORT/NETWORK map to DEST-PORT/PROTOCOL)" % rtype)
        return
    if line.count("(") != line.count(")"):
        err(path, lineno, "unbalanced parentheses in rule")
        return

    # Peel trailing parameters (flags and key=value) off the policy.
    rest = parts[1:]
    options = []
    while rest:
        last = rest[-1]
        if last in FLAG_APPLIES:
            options.append(rest.pop())
        elif "=" in last and last.split("=", 1)[0] in KV_APPLIES:
            options.append(rest.pop())
        elif "=" in last and not is_placeholder(last) \
                and re.fullmatch(r"[a-z][a-z0-9-]*=.*", last) \
                and len(rest) > (1 if rtype == "FINAL" else 2):
            # Unknown parameters are silently ignored (rules/overview.html)
            warn(path, lineno, "unknown rule parameter %r (ignored by Surge)"
                 % last.split("=", 1)[0])
            options.append(rest.pop())
        else:
            break

    if rtype == "FINAL":
        if len(rest) != 1:
            err(path, lineno, "FINAL wants: FINAL,POLICY[,dns-failed]")
            return
        policy = rest[0]
        # Module rules are inserted at the top of the profile rule list
        # (profile/module.html); a FINAL there would shadow the profile.
        err(path, lineno,
            "FINAL rule in a module shadows the profile rule list "
            "(profile/module.html: module rules insert at the top)")
    elif rtype in ("AND", "OR", "NOT"):
        if len(rest) < 2:
            err(path, lineno, "logical rule missing body/policy")
            return
        policy = rest[-1]
        body = ",".join(rest[:-1])
        subs = split_subrules(path, lineno, body)
        if subs is not None:
            if rtype == "NOT" and len(subs) != 1:
                err(path, lineno, "NOT takes exactly one sub-rule")
            if rtype in ("AND", "OR") and not subs:
                err(path, lineno, "%s has no sub-rules" % rtype)
            for sub in subs:
                check_subrule(path, lineno, sub, 1)
    else:
        if len(rest) != 2:
            err(path, lineno,
                "%s wants exactly TYPE,VALUE,POLICY[,parameters] "
                "(quote values containing commas)" % rtype)
            return
        check_rule_value(path, lineno, rtype, rest[0])
        policy = rest[1]

    # Policy: built-in, DEVICE:<name>, or a {{{parameter}}} (shared
    # modules let the user choose the policy; profile/module.html).
    # A bare custom name would be an unknown policy in most profiles.
    if policy in ("PROXY", "GLOBAL"):
        err(path, lineno,
            "bare %s policy is unknown to Surge (use a {{{policy}}} "
            "argument)" % policy)
    elif policy in BUILTIN_POLICIES or is_placeholder(policy) \
            or policy.startswith("DEVICE:"):
        pass
    else:
        err(path, lineno,
            "bare policy %r: modules must use built-ins or "
            "{{{arguments}}} (profile/module.html)" % policy)

    for opt in options:
        if "=" in opt:
            key, value = opt.split("=", 1)
            applies = KV_APPLIES.get(key)
            if applies is not None and rtype not in applies:
                err(path, lineno, "parameter %s does not apply to %s"
                    % (key, rtype))
            if key in ("notification-interval", "update-interval") \
                    and not re.fullmatch(r"-?\d+", value):
                err(path, lineno, "%s=%r is not a number of seconds"
                    % (key, value))
        else:
            if rtype not in FLAG_APPLIES[opt]:
                err(path, lineno,
                    "flag %s does not apply to %s (rules/overview.html "
                    "parameter table)" % (opt, rtype))
            if opt == "pre-matching":
                # policies/reject.html: policy must be REJECT family.
                resolved = policy
                m = PLACEHOLDER_RE.fullmatch(policy)
                if m:
                    resolved = arguments.get(m.group(1), "")
                    # e.g. block_mode:"REJECT,pre-matching" -- the flag
                    # rides inside the argument value.
                    resolved = resolved.split(",")[0]
                if resolved not in REJECT_FAMILY:
                    err(path, lineno,
                        "pre-matching requires a REJECT-family policy "
                        "(got %r)" % policy)


# ---------------------------------------------------------------- rewrites

def shlex_split(path, lineno, line):
    """Surge field tokenizer: whitespace-separated fields; a quote opens
    a quoted region only at a token start or right after '=' (jq
    expressions, Map Local data="..."/header="..."). Backslashes outside
    quotes are preserved verbatim -- shlex.split ate them (\\/ \\. \\?),
    which corrupted 72% of pattern tokens and caused 152 false regex
    warnings (audit 2026-12-09)."""
    toks, buf, quote = [], [], None
    i = 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\" and quote == '"' and i + 1 < len(line) \
                    and line[i + 1] in '"\\':
                buf.append(line[i + 1]); i += 2; continue
            if ch == quote:
                quote = None; i += 1; continue
            buf.append(ch); i += 1; continue
        if ch in " \t":
            if buf:
                toks.append("".join(buf)); buf = []
            i += 1; continue
        if ch in "\"'" and (not buf or buf[-1] == "="):
            quote = ch; i += 1; continue
        buf.append(ch); i += 1
    if quote:
        err(path, lineno, "unbalanced quotes")
        return None
    if buf:
        toks.append("".join(buf))
    return toks


def check_url_rewrite(path, lineno, line):
    # http/url-rewrite.html: pattern replacement [header|302|307|reject]
    toks = shlex_split(path, lineno, line)
    if toks is None:
        return
    if len(toks) == 2:
        toks = toks + ["header"]  # type omitted defaults to header
    if len(toks) != 3:
        err(path, lineno,
            "URL Rewrite wants: pattern replacement action (got %d fields)"
            % len(toks))
        return
    pattern, replacement, action = toks
    check_regex(path, lineno, pattern, "URL Rewrite pattern")
    if action == "transparent":
        err(path, lineno, "Stash action 'transparent' (official: 'header')")
        return
    if action in URL_REJECT_VARIANTS:
        err(path, lineno,
            "action %r is not in the official manual; map it to "
            "[Map Local] (http/map-local.html)" % action)
        return
    if action not in URL_ACTIONS:
        err(path, lineno,
            "unknown URL Rewrite action %r (official: header/302/307/reject)"
            % action)
        return
    if action == "reject":
        if replacement != "_":
            err(path, lineno,
                "reject placeholder must be '_' (got %r)" % replacement)
    else:
        if replacement in ("_", "-"):
            err(path, lineno, "action %s needs a real replacement URL"
                % action)
        elif "$" not in replacement and "{{{" not in replacement and \
                not re.match(r"^(https?|ws)://", replacement):
            err(path, lineno,
                "replacement %r is not an http/https/ws URL "
                "(http/url-rewrite.html)" % replacement)


def check_map_local(path, lineno, line):
    # http/map-local.html: pattern key=value... ; data-type file|text|
    # tiny-gif|base64 (default file); status-code 200-999 (default 200).
    toks = shlex_split(path, lineno, line)
    if toks is None:
        return
    if len(toks) < 2:
        err(path, lineno, "Map Local wants: pattern key=value...")
        return
    check_regex(path, lineno, toks[0], "Map Local pattern")
    params = {}
    for tok in toks[1:]:
        if "=" not in tok:
            err(path, lineno, "Map Local parameter %r is not key=value" % tok)
            continue
        key, value = tok.split("=", 1)
        if key in params:
            err(path, lineno, "duplicate Map Local parameter %r" % key)
        if key not in MAP_LOCAL_KEYS:
            err(path, lineno,
                "unknown Map Local parameter %r (http/map-local.html)" % key)
        params[key] = value
    dtype = params.get("data-type", "file")
    if dtype not in MAP_LOCAL_TYPES:
        err(path, lineno, "data-type %r not in %s"
            % (dtype, sorted(MAP_LOCAL_TYPES)))
    if dtype != "tiny-gif" and "data" not in params:
        err(path, lineno, "Map Local data-type=%s requires data=" % dtype)
    if "status-code" in params:
        sc = params["status-code"]
        if not sc.isdigit() or not 200 <= int(sc) <= 999:
            err(path, lineno, "status-code %r outside 200-999" % sc)
    if "update-interval" in params and \
            not re.fullmatch(r"-?\d+", params["update-interval"]):
        err(path, lineno, "update-interval %r is not seconds"
            % params["update-interval"])


def check_header_rewrite(path, lineno, line):
    # http/header-rewrite.html: [http-request|http-response] pattern
    # header-add|header-del|header-replace|header-replace-regex field [value]
    toks = shlex_split(path, lineno, line)
    if toks is None:
        return
    if toks[0] in ("http-request", "http-response"):
        toks = toks[1:]
    else:
        warn(path, lineno,
             "Header Rewrite without direction means http-request "
             "(legacy form, http/header-rewrite.html)")
    if len(toks) < 3 or toks[1] not in HEADER_ACTIONS:
        err(path, lineno,
            "Header Rewrite wants: type pattern header-* field [value] "
            "(pattern-first with request-add is Stash order)")
        return
    pattern, action, field = toks[0], toks[1], toks[2]
    check_regex(path, lineno, pattern, "Header Rewrite pattern")
    if not re.fullmatch(r"[!#$%&'*+\-.^_`|~0-9A-Za-z]+", field):
        err(path, lineno, "bad header field name %r" % field)
    want = {"header-del": 3, "header-add": 4, "header-replace": 4,
            "header-replace-regex": 5}[action]
    if len(toks) < want:
        err(path, lineno, "%s needs at least %d fields after direction"
            % (action, want))
    if action == "header-del" and len(toks) > 3:
        err(path, lineno, "header-del takes no value")
    if action == "header-replace-regex" and len(toks) >= 5:
        check_regex(path, lineno, toks[3], "header-replace-regex pattern")


def check_body_rewrite(path, lineno, line, arguments, jq_available):
    # http/body-rewrite.html: type first, then pattern.
    #   http-response-jq pattern '<jq expression>'
    #   http-response pattern regex replacement [regex replacement...]
    first = line.split(" ", 1)[0]
    if first not in BODY_TYPES:
        err(path, lineno,
            "Body Rewrite must start with http-request/http-response[-jq] "
            "(pattern-first is Stash order and silently does nothing)")
        return
    toks = shlex_split(path, lineno, line)
    if toks is None:
        return
    if len(toks) < 3:
        err(path, lineno, "Body Rewrite missing pattern/expression")
        return
    check_regex(path, lineno, toks[1], "Body Rewrite pattern")
    if first.endswith("-jq"):
        if len(toks) != 3:
            err(path, lineno,
                "jq Body Rewrite wants exactly: type pattern 'expression'")
            return
        expr = PLACEHOLDER_RE.sub(
            lambda m: arguments.get(m.group(1), "true"), toks[2])
        if jq_available and not expr.startswith("jq-path="):
            proc = subprocess.run(["jq", "-n", expr],
                                  capture_output=True, text=True, timeout=10)
            if proc.returncode == 3:  # compile error (5 = runtime on null)
                err(path, lineno, "jq expression does not compile: %s"
                    % proc.stderr.strip().splitlines()[-1][:160])
    else:
        pairs = toks[2:]
        if len(pairs) % 2 != 0:
            err(path, lineno,
                "regex Body Rewrite needs regex/replacement pairs")
        for regex in pairs[0::2]:
            check_regex(path, lineno, regex, "Body Rewrite regex")


# ------------------------------------------------------------------ script

def parse_kv_params(path, lineno, rest, known_keys, what):
    """name = key=value,key=value. Split only on commas that precede a
    known key= and are outside quotes, so a pattern/argument value
    containing ',timeout=99' or quoted commas is not mis-split
    (audit 2026-12-09). Unknown keys still surface via the generic
    key= shape when they start an item."""
    params = {}
    items, buf, quote = [], [], None
    text = rest.strip()
    i = 0
    while i < len(text):
        ch = text[i]
        if quote:
            buf.append(ch)
            if ch == "\\" and quote == '"' and i + 1 < len(text):
                buf.append(text[i + 1]); i += 2; continue
            if ch == quote:
                quote = None
            i += 1; continue
        if ch in "\"'" and buf and buf[-1] == "=":
            quote = ch; buf.append(ch); i += 1; continue
        if ch == ",":
            ahead = text[i + 1:].lstrip()
            m = re.match(r"([A-Za-z][A-Za-z0-9_-]*)=", ahead)
            if m and (m.group(1) in known_keys or not buf):
                items.append("".join(buf)); buf = []; i += 1; continue
            if m and "=" in "".join(buf):
                # unknown key after a complete item: split so the
                # unknown-parameter warning can fire
                items.append("".join(buf)); buf = []; i += 1; continue
        buf.append(ch); i += 1
    if buf:
        items.append("".join(buf))
    for item in items:
        item = item.strip()
        if not item:
            err(path, lineno, "empty %s parameter (trailing comma?)" % what)
            continue
        if "=" not in item:
            err(path, lineno, "bad %s parameter %r" % (what, item))
            continue
        key, value = item.split("=", 1)
        key, value = key.strip(), value.strip()
        if key in params:
            err(path, lineno, "duplicate %s parameter %r" % (what, key))
        params[key] = value
    return params


def check_cronexp(path, lineno, value, arguments):
    # scripting/cron.html: 5 fields, or 6 with leading seconds; quoted.
    if " " in value.strip() and not value.strip().startswith(('"', "'")):
        warn(path, lineno,
             "cronexp value is unquoted (official form is "
             'cronexp="0 8 * * *"; scripting/overview.html)')
    v = unquote(value)
    m = PLACEHOLDER_RE.fullmatch(v)
    if m:
        v = arguments.get(m.group(1), "")
    fields = v.split()
    if len(fields) not in (5, 6):
        err(path, lineno,
            "cronexp %r wants 5 or 6 fields (scripting/cron.html)" % v)
        return
    ranges = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 7)]
    if len(fields) == 6:
        ranges = [(0, 59)] + ranges
    names = {"jan", "feb", "mar", "apr", "may", "jun", "jul", "aug",
             "sep", "oct", "nov", "dec", "sun", "mon", "tue", "wed",
             "thu", "fri", "sat"}
    for field, (lo, hi) in zip(fields, ranges):
        for part in field.split(","):
            base = part.split("/")[0]
            if "/" in part and not part.split("/")[1].isdigit():
                err(path, lineno, "bad cronexp step in %r" % field)
            if base == "*":
                continue
            if base.lower() in names:
                continue
            mm = re.fullmatch(r"(\d+)(?:-(\d+))?", base)
            if not mm:
                err(path, lineno, "bad cronexp field %r" % field)
                continue
            for num in mm.groups():
                if num is not None and not lo <= int(num) <= hi:
                    err(path, lineno,
                        "cronexp value %s outside %d-%d" % (num, lo, hi))


def check_script(path, lineno, line, arguments):
    # scripting/overview.html: name = type=...,script-path=... ;
    # script-path mandatory; unknown type rejects the line.
    if "=" not in line or re.match(
            r"^(http-request|http-response|cron|generic|event|rule|dns)"
            r"\s+\S+\s+\S+=", line):
        # Legacy form "<type> <value> <parameters>" is still parseable
        # (scripting/overview.html); validate the parameters loosely.
        m = re.match(r"^(\S+)\s+(\S+)\s+(.*)$", line)
        if m and m.group(1) in SCRIPT_TYPES:
            params = parse_kv_params(path, lineno, m.group(3),
                                     SCRIPT_KEYS, "script")
            if not params.get("script-path"):
                err(path, lineno, "legacy script missing script-path")
            return m.group(1) + "-legacy", m.group(1)
        err(path, lineno, "Script line wants: name = type=...,script-path=...")
        return None
    name, rest = line.split("=", 1)
    name = name.strip()
    if not name:
        err(path, lineno, "Script line has empty name")
        return None
    params = parse_kv_params(path, lineno, rest, SCRIPT_KEYS, "script")
    for key in params:
        if key not in SCRIPT_KEYS:
            warn(path, lineno,
                 "unknown script parameter %r (not in scripting/"
                 "overview.html; kept as convention)" % key)
    stype = params.get("type", "generic")
    if "type" not in params:
        warn(path, lineno, "script %s has no type= (defaults to generic)"
             % name)
    if stype not in SCRIPT_TYPES:
        err(path, lineno,
            "unknown script type %r (official seven types only)" % stype)
    if not params.get("script-path"):
        err(path, lineno, "script %s missing script-path (mandatory)" % name)
    if stype in ("http-request", "http-response"):
        if not params.get("pattern"):
            err(path, lineno, "http script %s missing pattern" % name)
        else:
            check_regex(path, lineno, unquote(params["pattern"]),
                        "script pattern")
    elif "pattern" in params:
        warn(path, lineno, "pattern= on a %s script has no effect" % stype)
    if stype == "cron":
        if "cronexp" not in params:
            err(path, lineno, "cron script %s missing cronexp" % name)
        else:
            check_cronexp(path, lineno, params["cronexp"], arguments)
    elif "cronexp" in params:
        warn(path, lineno, "cronexp= on a %s script has no effect" % stype)
    if "event-name" in params and stype != "event":
        warn(path, lineno, "event-name= on a %s script has no effect" % stype)
    if "requires-body" in params and stype not in ("http-request",
                                                   "http-response"):
        warn(path, lineno,
             "requires-body= on a %s script has no effect" % stype)
    if stype == "event":
        if params.get("event-name") not in EVENT_NAMES:
            err(path, lineno,
                "event script %s needs event-name in %s"
                % (name, sorted(EVENT_NAMES)))
    for key in ("requires-body", "binary-body-mode", "debug", "enable",
                "wake-system", "allow-other-hosts"):
        if key in params:
            v = unquote(params[key])
            if v in ("0", "1"):
                warn(path, lineno,
                     "%s=%s (official style is true/false; harmless)"
                     % (key, v))
            elif v not in ("true", "false") and not is_placeholder(v):
                err(path, lineno, "%s=%r is not a Boolean" % (key, v))
    for key in ("timeout", "max-size", "script-update-interval"):
        if key in params:
            v = unquote(params[key])
            if not is_placeholder(v) and not re.fullmatch(r"-?\d+", v):
                err(path, lineno, "%s=%r is not a number" % (key, v))
    if "engine" in params:
        v = unquote(params["engine"])
        if v not in ENGINE_VALUES and not is_placeholder(v):
            err(path, lineno, "engine=%r not in %s"
                % (v, sorted(ENGINE_VALUES)))
    return name, stype


def check_panel(path, lineno, line, script_types):
    # tools/panel.html: name = title=...,content=...,style=info,
    # script-name=...,update-interval=60 ; style in good/info/alert/error.
    if "=" not in line:
        err(path, lineno, "Panel line wants: name = title=...,content=...")
        return
    name, rest = line.split("=", 1)
    if not name.strip():
        err(path, lineno, "Panel line has empty name")
        return
    params = parse_kv_params(path, lineno, rest, PANEL_KEYS, "panel")
    for key in params:
        if key not in PANEL_KEYS:
            err(path, lineno,
                "unknown Panel parameter %r (tools/panel.html)" % key)
    if "title" not in params:
        err(path, lineno, "Panel %s missing title=" % name.strip())
    if "content" not in params and "script-name" not in params:
        err(path, lineno,
            "Panel %s needs content= (static) or script-name= (dynamic)"
            % name.strip())
    if "style" in params and unquote(params["style"]) not in PANEL_STYLES:
        err(path, lineno, "Panel style %r not in %s"
            % (params["style"], sorted(PANEL_STYLES)))
    if "update-interval" in params and \
            not re.fullmatch(r"\d+", unquote(params["update-interval"])):
        err(path, lineno, "Panel update-interval %r is not seconds"
            % params["update-interval"])
    if "script-name" in params:
        sname = unquote(params["script-name"])
        if sname not in script_types:
            err(path, lineno,
                "Panel script-name %r has no matching [Script] entry"
                % sname)
        elif script_types[sname] != "generic":
            err(path, lineno,
                "Panel script %r must be type=generic (tools/panel.html)"
                % sname)


# --------------------------------------------------------------- MITM/Host

def check_mitm(path, lineno, line):
    # profile/module.html: a module may manipulate only hostname,
    # client-source-address, skip-server-cert-verify, tcp-connection, h2
    # in [MITM]; it cannot adjust the CA certificate.
    if "=" not in line:
        err(path, lineno, "[MITM] line wants key = value")
        return
    key, value = line.split("=", 1)
    key, value = key.strip(), value.strip()
    if key not in MITM_MODULE_KEYS:
        err(path, lineno,
            "[MITM] key %r cannot be set by a module (allowed: %s)"
            % (key, ", ".join(sorted(MITM_MODULE_KEYS))))
        return
    if key in ("skip-server-cert-verify", "tcp-connection", "h2"):
        v = value.replace("%APPEND%", "").replace("%INSERT%", "").strip()
        if v not in ("true", "false") and not is_placeholder(v):
            err(path, lineno, "[MITM] %s=%r is not a Boolean" % (key, v))
        return
    if key == "client-source-address":
        v = value.replace("%APPEND%", "").replace("%INSERT%", "").strip()
        for item in v.split(","):
            item = item.strip()
            if not item or is_placeholder(item):
                continue
            try:
                ipaddress.ip_network(item, strict=False)
            except ValueError:
                err(path, lineno,
                    "client-source-address %r is not an IP/CIDR" % item)
        return
    if key == "hostname":
        # http/mitm.html Host List: [-]host[:port], * and ? wildcards,
        # :0 = all ports, <ip-address>/<simple-hostname> special tokens.
        if not value.startswith(("%APPEND%", "%INSERT%")):
            warn(path, lineno,
                 "MITM hostname without %APPEND% overrides the profile list")
        hosts = value.replace("%APPEND%", "").replace("%INSERT%", "")
        if not hosts.strip():
            err(path, lineno, "MITM hostname list is empty")
        for host in hosts.split(","):
            host = host.strip()
            if not host:
                err(path, lineno, "empty entry in MITM hostname list")
                continue
            if ":*" in host:
                err(path, lineno,
                    "MITM hostname ':*' port is Stash style (official ':0')")
                continue
            if is_placeholder(host):
                continue
            if host.count("*") > 1 or re.search(r"\*[^.]*\*", host):
                warn(path, lineno,
                     "MITM hostname %r has multiple wildcards (host list "
                     "wildcards are single-label; likely never matches)"
                     % host)
            m = re.fullmatch(r"(-?)([\w.*?\-]+|<[\w-]+>)(?::(\d+))?",
                             dummy_placeholders(host))
            if not m:
                err(path, lineno, "bad MITM hostname %r" % host)
            elif m.group(3) and int(m.group(3)) > 65535:
                err(path, lineno, "MITM hostname %r port out of range" % host)


def check_host(path, lineno, line, script_types):
    # dns/local-dns-mapping.html: pattern = IP[,IP...] | alias |
    # server:<ip|url|system> | script:<dns-script-name>
    if "=" not in line:
        err(path, lineno, "[Host] line wants: domain = address")
        return
    pattern, value = line.split("=", 1)
    pattern, value = pattern.strip(), value.strip()
    if not re.fullmatch(r"[\w.*?\-]+", pattern):
        err(path, lineno, "bad [Host] pattern %r" % pattern)
    if not value:
        err(path, lineno, "[Host] %s has empty value" % pattern)
        return
    if value.startswith("script:"):
        sname = value[len("script:"):].strip()
        if script_types.get(sname) != "dns":
            err(path, lineno,
                "[Host] script:%s has no type=dns script (profile "
                "verification fails)" % sname)
        return
    for item in value.split(","):
        item = item.strip()
        if item.startswith("server:"):
            server = item[len("server:"):]
            if server == "system" or re.match(r"^(https?|h3|quic|tls|tcp)://",
                                              server):
                continue
            try:
                ipaddress.ip_address(server.rsplit(":", 1)[0]
                                     if server.count(":") == 1 else server)
            except ValueError:
                err(path, lineno, "bad [Host] server %r" % item)
            continue
        try:
            ipaddress.ip_address(item)
            continue
        except ValueError:
            pass
        if not HOSTNAME_RE.fullmatch(dummy_placeholders(item)):
            err(path, lineno,
                "[Host] value %r is not an IP, alias, server: or script:"
                % item)


def check_general(path, lineno, line, seen_keys):
    # profile/general.html + profile/module.html: key = value, with
    # %APPEND%/%INSERT% to extend. Key list changes often (manual points
    # to in-app syntax), so unknown keys are warnings, not errors.
    if "=" not in line:
        err(path, lineno, "[General] line wants key = value")
        return
    key = line.split("=", 1)[0].strip()
    if not re.fullmatch(r"[A-Za-z0-9-]+", key):
        err(path, lineno, "bad [General] key %r" % key)
    if key.lower() in seen_keys:
        err(path, lineno, "duplicate [General] key %r" % key)
    seen_keys.add(key.lower())
    bool_keys = {"ipv6", "allow-wifi-access",
                 "wifi-assist", "exclude-simple-hostnames",
                 "encrypted-dns-follow-outbound-mode",
                 "use-local-host-item-for-proxy"}
    if key.lower() in bool_keys:
        v = line.split("=", 1)[1].strip()
        v = v.replace("%APPEND%", "").replace("%INSERT%", "").strip()
        if v not in ("true", "false") and not is_placeholder(v):
            err(path, lineno, "[General] %s=%r is not a Boolean" % (key, v))


# -------------------------------------------------------------------- file

def validate_file(path, jq_available):
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    header = {}
    arguments = {}
    placeholders = {}
    script_types = {}
    script_name_counts = {}
    panels = []          # (lineno, line) checked after scripts are known
    hosts = []
    section = None
    seen_sections = set()
    general_keys = set()
    mitm_keys = set()

    for lineno, line in enumerate(lines, 1):
        s = line.strip()
        if not s.startswith("#!"):
            for m in PLACEHOLDER_RE.finditer(line):
                placeholders.setdefault(m.group(1), lineno)
        if re.search(r"(?<!\{)\{\{(?!\{)", line) or "%PARAMETER%" in line:
            err(path, lineno,
                "malformed placeholder (official form is {{{name}}}; "
                "profile/module.html)")
        if not s:
            continue
        if s.startswith("#!"):
            if seen_sections:
                err(path, lineno, "#! header line after first section")
            if "=" not in s:
                err(path, lineno, "malformed #! header line (want #!key=value)")
                continue
            key, value = s[2:].split("=", 1)
            key, value = key.strip(), value.strip()
            if key in header:
                err(path, lineno, "duplicate #!%s header" % key)
            header[key] = value
            if key == "arguments":
                arguments = parse_arguments(path, lineno, value)
            elif key == "system" and value.lower() not in SYSTEM_VALUES:
                err(path, lineno, "#!system=%r not in %s"
                    % (value, sorted(SYSTEM_VALUES)))
            elif key == "requirement":
                check_requirement(path, lineno, value)
            continue
        if s.startswith("#") or s.startswith(";") or s.startswith("//"):
            continue
        if "${args" in s:
            err(path, lineno, "residual Stash ${args} placeholder")
        elif re.search(r"\$\{(?!\d+\})", s):
            warn(path, lineno,
                 "residual ${...} template placeholder (official form "
                 "is {{{name}}}; profile/module.html)")
        if "{{{{" in s:
            warn(path, lineno,
                 "quadruple-brace placeholder {{{{...}}}} "
                 "(official form is {{{name}}})")
        if "http.mock" in s:
            err(path, lineno, "residual Stash http.mock")
        if s.startswith("[") and s.endswith("]"):
            section = s[1:-1].strip()
            if section in seen_sections:
                err(path, lineno, "duplicate section [%s]" % section)
            seen_sections.add(section)
            if section not in MODULE_SECTIONS and not any(
                    section == p or section.startswith(p + " ")
                    for p in MODULE_SECTION_PREFIXES):
                err(path, lineno,
                    "section [%s] cannot be overridden by a module "
                    "(profile/module.html allowed sections)" % section)
            continue
        if section is None:
            err(path, lineno, "content before first section")
            continue
        if section == "Rule":
            check_rule(path, lineno, s, arguments)
        elif section == "URL Rewrite":
            check_url_rewrite(path, lineno, s)
        elif section == "Map Local":
            check_map_local(path, lineno, s)
        elif section == "Header Rewrite":
            check_header_rewrite(path, lineno, s)
        elif section == "Body Rewrite":
            check_body_rewrite(path, lineno, s, arguments, jq_available)
        elif section == "Script":
            result = check_script(path, lineno, s, arguments)
            if result:
                name, stype = result
                script_name_counts[name] = \
                    script_name_counts.get(name, 0) + 1
                script_types.setdefault(name, stype)
        elif section == "Panel":
            panels.append((lineno, s))
        elif section == "MITM":
            key = s.split("=", 1)[0].strip()
            if key in mitm_keys:
                err(path, lineno, "duplicate [MITM] key %r" % key)
            mitm_keys.add(key)
            check_mitm(path, lineno, s)
        elif section == "Host":
            hosts.append((lineno, s))
        elif section == "General":
            check_general(path, lineno, s, general_keys)
        elif section.startswith("Ruleset"):
            # Inline rule set lines: TYPE,VALUE[,flags], no policy;
            # FINAL and pre-matching not allowed (rules/ruleset.html).
            parts = [p.strip() for p in split_top(s)]
            if parts[0] == "FINAL" or "pre-matching" in parts:
                err(path, lineno,
                    "FINAL/pre-matching not allowed in a rule set")
            elif parts[0] not in RULE_TYPES:
                err(path, lineno, "unknown rule-set type %r" % parts[0])
            elif len(parts) >= 2:
                check_rule_value(path, lineno, parts[0], parts[1])
        # Ponte/DHCP/WireGuard/Tailscale/MTProto/Snell Server/IP Rewrite/
        # SSID Setting: key=value shape only (rare in these modules).
        elif "=" not in s and section not in ("IP Rewrite", "SSID Setting"):
            err(path, lineno, "[%s] line wants key = value" % section)

    for name, count in script_name_counts.items():
        if count > 1 and script_types.get(name) in ("generic", "rule",
                                                    "dns"):
            warn(path, 1,
                 "script name %r used %d times; %s scripts are invoked "
                 "by name, duplicates are ambiguous"
                 % (name, count, script_types.get(name)))
    panel_names = {}
    for lineno, s in panels:
        pname = s.split("=", 1)[0].strip()
        if pname in panel_names:
            warn(path, lineno, "duplicate Panel name %r" % pname)
        panel_names[pname] = lineno
        check_panel(path, lineno, s, script_types)
    for lineno, s in hosts:
        check_host(path, lineno, s, script_types)

    for key in ("name", "desc"):
        if not header.get(key):
            err(path, 1, "missing #!%s header" % key)
    if "arguments-desc" in header and "arguments" not in header:
        warn(path, 1, "#!arguments-desc without #!arguments")
    for name, lineno in placeholders.items():
        if not re.fullmatch(r"[A-Za-z0-9_]+", name):
            err(path, lineno,
                "placeholder {{{%s}}}: parameter names are letters, "
                "numbers, underscores only (profile/module.html); Surge "
                "will not substitute it" % name)
        elif name not in arguments and name != "GATEWAY_ADDRESS":
            err(path, lineno,
                "placeholder {{{%s}}} not declared in #!arguments" % name)
    unused = [n for n in arguments if n not in placeholders]
    if unused:
        warn(path, 1, "%d argument(s) declared but never used: %s"
             % (len(unused), ", ".join(unused[:8])
                + ("..." if len(unused) > 8 else "")))


def main(argv):
    root = os.path.dirname(os.path.abspath(__file__))
    if argv:  # explicit files (negative tests)
        files = argv
    else:
        files = sorted(glob.glob(os.path.join(root, "modules",
                                              "*.sgmodule")))
    if not files:
        print("validate: no modules found")
        return 1
    jq_available = subprocess.run(["which", "jq"],
                                  capture_output=True).returncode == 0
    if not jq_available:
        print("validate: WARNING jq not found, jq compile checks skipped")
    for path in files:
        validate_file(path, jq_available)
    for msg in WARNINGS:
        print("WARN  " + msg)
    for msg in ERRORS:
        print("ERROR " + msg)
    print("validate: %d modules, %d errors, %d warnings"
          % (len(files), len(ERRORS), len(WARNINGS)))
    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

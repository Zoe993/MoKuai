#!/usr/bin/env python3
"""Multi-source module pull + per-kind dedupe for Zoe993/MoKuai.

Six sources (Zoe 2026-12-09: each kind keeps only the most complete,
newest one across all sources):
  1. your98k/Rule-Hub      Stash .stoverride   (convert.py)
  2. ddgksf2013.top        Qx .conf/.snippet, some .sgmodule/.plugin
  3. ree.vki.im            Surge .sgmodule (Reukix/ukix)
  4. son.zhiaon.top        Surge .sgmodule index (50 upstream repos)
  5. hub.kelee.one         Loon .lpx (PluginHub; Loon UA required)
  6. Thelongdarkorg/loon-plugins  Loon .plugin

Every candidate is converted to official Surge syntax and must pass
validate.py with 0 hard errors to be eligible. Winners are scored by
coverage (rules/rewrites/scripts) with a recency bonus and a small
conversion-loss factor per source format. dedupe.json records, per
kind, the winner, why it won, and every losing candidate, so the daily
run re-evaluates and switches automatically when a better/newer
candidate appears. Hand-maintained modules (manual-modules.json) are
never touched; existing output filenames stay stable when the winning
source changes.
"""
import concurrent.futures
import datetime
import hashlib
import json
import math
import os
import re
import sys
import threading
import time
import tempfile
import urllib.parse
import urllib.request

import convert as conv
import validate as val

UA_BROWSER = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)"
UA_LOON = "Loon/3.3.3 CFNetwork/1568.200.51 Darwin/24.1.0"
UA_SURGE = "surge"

# ------------------------------------------------------------------ fetch

def fetch(url, ua=UA_BROWSER, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    token = os.environ.get("GITHUB_TOKEN")
    if token and "api.github.com" in url:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def parse_date(text):
    if not text:
        return None
    text = str(text).strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ",
                "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d",
                "%Y.%m.%d"):
        try:
            dt = datetime.datetime.strptime(
                text.replace("Z", "+0000") if fmt.endswith("%z") else text,
                fmt)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=datetime.timezone.utc)
            return dt
        except ValueError:
            continue
    m = re.search(r"(20\d\d)[-./](\d{1,2})[-./](\d{1,2})", text)
    if m:
        return datetime.datetime(int(m.group(1)), int(m.group(2)),
                                 int(m.group(3)),
                                 tzinfo=datetime.timezone.utc)
    return None


# ------------------------------------------------------------- kind keys

STRIP_WORDS = [
    "去广告", "广告拦截", "拦截广告", "开屏广告", "去开屏", "净化",
    "解锁会员", "会员解锁", "解锁至尊会员", "解锁", "界面精简",
    "极致精简", "精简", "去水印", "广告", "会员", "增强版", "增强",
    "removeads", "adblock", "adsblock", "splashadblock", "splash",
    "premium", "vip", "pro", "plus", "enhance", "enhanced", "unlock",
    "模块", "插件", "plugin", "module", "sgmodule", "lpx",
]
ALIASES = {
    "b站": "哔哩哔哩", "bilibili": "哔哩哔哩", "哔哩哔哩": "哔哩哔哩",
    "小红书": "小红书", "rednote": "小红书", "xiaohongshu": "小红书",
    "闲鱼": "闲鱼", "goofish": "闲鱼", "xianyu": "闲鱼",
    "京东": "京东", "jingdong": "京东", "jd": "京东",
    "拼多多": "拼多多", "pinduoduo": "拼多多", "pdd": "拼多多",
    "淘宝": "淘宝", "taobao": "淘宝",
    "美团": "美团", "meituan": "美团",
    "知乎": "知乎", "zhihu": "知乎",
    "微博": "微博", "weibo": "微博",
    "抖音": "抖音", "douyin": "抖音", "tiktok": "抖音",
    "网易云音乐": "网易云音乐", "网易云": "网易云音乐",
    "neteasemusic": "网易云音乐",
    "qq音乐": "qq音乐", "qqmusic": "qq音乐",
    "酷狗": "酷狗音乐", "酷狗音乐": "酷狗音乐", "kugou": "酷狗音乐",
    "腾讯视频": "腾讯视频", "txvideo": "腾讯视频",
    "优酷": "优酷", "youku": "优酷",
    "爱奇艺": "爱奇艺", "iqiyi": "爱奇艺",
    "百度网盘": "百度网盘", "baidunetdisk": "百度网盘",
    "中国移动": "中国移动", "chinamobile": "中国移动",
    "中国联通": "中国联通", "chinaunicom": "中国联通",
    "高德地图": "高德地图", "高德": "高德地图", "amap": "高德地图",
    "123云盘": "123云盘", "123pan": "123云盘",
    "spotify": "spotify", "youtube": "youtube",
    "youtubemusic": "youtubemusic",
    "红果短剧": "红果短剧", "红果": "红果短剧", "hongguo": "红果短剧",
    "雪球": "雪球", "xueqiu": "雪球", "snowball": "雪球",
    "豆瓣": "豆瓣", "douban": "豆瓣",
    "酷安": "酷安", "coolapk": "酷安",
    "美柚": "美柚", "meetyou": "美柚", "meiyou": "美柚",
    "天天基金": "天天基金", "tiantianjijin": "天天基金",
    "微信": "微信", "wechat": "微信",
    "支付宝": "支付宝", "alipay": "支付宝",
    "夸克": "夸克浏览器", "夸克浏览器": "夸克浏览器",
    "quarkbrowser": "夸克浏览器",
    "阿里云盘": "阿里云盘", "alipan": "阿里云盘",
    "菜鸟": "菜鸟", "cainiao": "菜鸟",
    "盒马": "盒马", "freshippo": "盒马",
    "瑞幸咖啡": "瑞幸咖啡", "瑞幸": "瑞幸咖啡", "luckincoffee": "瑞幸咖啡",
    "喜马拉雅": "喜马拉雅", "himalayafm": "喜马拉雅",
    "小宇宙": "小宇宙", "cosmosfm": "小宇宙",
    "番茄小说": "番茄小说", "dragonread": "番茄小说",
    "芒果tv": "芒果tv", "mangotv": "芒果tv",
    "快手": "快手", "kwai": "快手", "kuaishou": "快手",
    "得物": "得物", "dewu": "得物",
    "转转": "转转", "zhuanzhuan": "转转",
    "小黑盒": "小黑盒", "xiaoheihe": "小黑盒",
    "虎扑": "虎扑", "hupu": "虎扑",
    "keep": "keep", "soul": "soul",
    "滴滴出行": "滴滴", "滴滴": "滴滴", "didi": "滴滴",
    "携程旅行": "携程", "携程": "携程", "ctrip": "携程",
    "飞猪": "飞猪", "taobaotravel": "飞猪",
    "12306": "铁路12306", "铁路12306": "铁路12306",
    "railway12306": "铁路12306",
    "百度地图": "百度地图", "baidumap": "百度地图",
    "百度贴吧": "百度贴吧", "baidutieba": "百度贴吧",
    "telegram": "telegram", "github": "github",
    "httpdns拦截": "httpdns", "httpdns拦截器": "httpdns",
    "httpdnsguard": "httpdns", "httpdns": "httpdns",
    "开屏广告净化": "开屏广告合集", "墨鱼去开屏": "开屏广告合集",
    "splashadguard": "开屏广告合集", "去开屏合集": "开屏广告合集",
    "广告拦截整合版": "广告拦截合集", "fuckads": "广告拦截合集",
    "adblockunified": "广告拦截合集", "myblockads": "广告拦截合集",
    "咸鱼": "闲鱼", "咸鱼广告再见": "闲鱼",
    "链接重定向合集": "链接重定向", "url重定向": "链接重定向",
    "urlredirect": "链接重定向", "redirect": "链接重定向",
}


def kind_key(name):
    s = (name or "").lower()
    s = re.sub(r"[^\w\u4e00-\u9fff]+", "", s, flags=re.UNICODE)
    s = s.replace("_", "")
    s = re.sub(r"(去广告|净化|解锁会员|会员解锁).*$", "", s) or s
    s = re.sub(r"(与|及).*$", "", s) or s
    s = re.sub(r"\d+(\.\d+)*$", "", s)
    for w in sorted(STRIP_WORDS, key=len, reverse=True):
        if s.endswith(w) and len(s) > len(w):
            s = s[:-len(w)]
        if s.startswith(w) and len(s) > len(w):
            s = s[len(w):]
    return ALIASES.get(s, s)


# --------------------------------------------------------- source catalogs

def cand(site, name, url, fmt, updated=None, author="", category="",
         desc="", hint="", ua=UA_BROWSER, factor=1.0):
    return {"site": site, "name": name, "url": url, "format": fmt,
            "updated": updated, "author": author, "category": category,
            "desc": desc, "hint": hint, "ua": ua, "factor": factor,
            "kind": kind_key(name)}


def catalog_rulehub():
    out = []
    for src in conv.discover_sources():
        out.append(cand("Rule-Hub", src["name"], src["url"], "stash",
                        hint=src["name"], factor=1.0))
    return out


def catalog_ddgksf():
    data = json.loads(fetch("https://ddgksf2013.top/data.json"))
    out = []
    for cat in data:
        if str(cat.get("catetype")) != "2":
            continue
        for item in cat.get("items", []):
            url = item.get("url", "")
            ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
            fmt = {".sgmodule": "surge", ".plugin": "loon",
                   ".conf": "qx", ".snippet": "qx"}.get(ext)
            if not fmt:
                continue  # bare .js/.json are not modules
            hint = os.path.splitext(os.path.basename(
                urllib.parse.urlparse(url).path))[0]
            out.append(cand("ddgksf2013.top", item.get("name", hint), url,
                            fmt, author=item.get("author", ""),
                            category=cat.get("category", ""),
                            desc=item.get("desc", ""), hint=hint,
                            ua=UA_SURGE, factor=0.9))
    return out


def catalog_ree():
    home = fetch("https://ree.vki.im/")
    m = re.search(r'catalog-url"\s+content="([^"]+)"', home)
    cat_url = urllib.parse.urljoin(
        "https://ree.vki.im/", m.group(1)) if m else \
        "https://ree.vki.im/data/catalog.json"
    data = json.loads(fetch(cat_url))
    out = []
    for mod in data.get("modules", []):
        url = "https://raw.githubusercontent.com/Reukix/ukix/main/" + \
            mod["relPath"]
        out.append(cand("ree.vki.im", mod.get("name", mod["filename"]),
                        url, "surge", updated=mod.get("date"),
                        category=mod.get("groupLabel", ""),
                        desc=mod.get("description", ""),
                        hint=os.path.splitext(mod["filename"])[0],
                        factor=1.0))
    return out


def catalog_zhiaon():
    data = json.loads(fetch("https://son.zhiaon.top/data/modules.json"))
    out = []
    for mod in data:
        out.append(cand("son.zhiaon.top", mod.get("name", mod["slug"]),
                        mod["rawUrl"], "surge",
                        updated=mod.get("updatedAt"),
                        author=mod.get("author", ""),
                        category=(mod.get("category") or {}).get("name", ""),
                        desc=mod.get("description", ""),
                        hint=mod["slug"], factor=1.0))
    return out


def catalog_kelee():
    data = json.loads(fetch("https://hub.kelee.one/list.json"))
    out = []
    for item in data.get("lists", []):
        url = item.get("url", "")
        if url.startswith("loon://import?plugin="):
            url = url[len("loon://import?plugin="):]
        authors = ", ".join(a.get("name", "") for a in item.get("author", []))
        hint = os.path.splitext(os.path.basename(
            urllib.parse.urlparse(url).path))[0]
        out.append(cand("hub.kelee.one", item.get("name", hint), url,
                        "loon", updated=item.get("date"), author=authors,
                        category=", ".join(item.get("tag", [])),
                        desc=item.get("desc", ""), hint=hint,
                        ua=UA_LOON, factor=0.95))
    return out


def catalog_longdark():
    api = ("https://api.github.com/repos/Thelongdarkorg/loon-plugins"
           "/git/trees/main?recursive=1")
    data = json.loads(fetch(api))
    out = []
    for item in data.get("tree", []):
        path = item.get("path", "")
        if item.get("type") == "blob" and path.endswith(".plugin"):
            hint = os.path.splitext(os.path.basename(path))[0]
            name = re.sub(r"(_splash)?_ad_block$", "", hint)
            out.append(cand(
                "Thelongdarkorg/loon-plugins", name,
                "https://raw.githubusercontent.com/Thelongdarkorg/"
                "loon-plugins/main/" + path,
                "loon", author="FFDNS", category="去广告", hint=hint,
                factor=0.95))
    return out


def catalog_yfamilys():
    html = fetch("https://yfamilys.com/shadowrocket")
    out, seen = [], set()
    for href, name in re.findall(
            r'href="(https://yfamilys\.com/module/[^"]+)"[^>]*>\s*'
            r'(?:<button[^>]*>)?([^<]+)', html):
        if href in seen:
            continue
        seen.add(href)
        ext = os.path.splitext(urllib.parse.urlparse(href).path)[1].lower()
        fmt = "shadowrocket" if ext == ".module" else "surge"
        hint = os.path.splitext(os.path.basename(
            urllib.parse.urlparse(href).path))[0]
        out.append(cand("yfamilys.com", name.strip() or hint, href, fmt,
                        category="去广告", hint=hint, factor=0.95))
    return out


def catalog_nutrepo():
    home = fetch("https://nutrepo.com/")
    chunks = sorted(set(re.findall(r"/_next/static/chunks/[^\"]+\.js",
                                   home)))
    data_js = ""
    for chunk in chunks:
        js = fetch("https://nutrepo.com" + chunk)
        if "surgeUrl:" in js:
            data_js = js
            break
    if not data_js:
        raise ValueError("nutrepo data chunk not found")
    out = []
    # records are JS objects {name:"...",description:"...",...Url:"..."}
    for rec in re.split(r"\{name:\"", data_js)[1:]:
        fields = dict(re.findall(r'(\w+):"((?:[^"\\]|\\.)*)"', rec[:3000]))
        name = rec.split('"', 1)[0]
        if "surgeUrl" not in fields:
            continue
        fmt_urls = [("surge", fields.get("surgeUrl")),
                    ("egern", fields.get("egernUrl")),
                    ("loon", fields.get("loonUrl")),
                    ("stash", fields.get("stashUrl")),
                    ("qx", fields.get("quantumultxUrl"))]
        for fmt, url in fmt_urls:
            if not url:
                continue
            hint = os.path.splitext(os.path.basename(
                urllib.parse.urlparse(url).path))[0]
            out.append(cand("nutrepo.com", name, url, fmt,
                            author=fields.get("authorName", ""),
                            desc=fields.get("description", ""),
                            hint=hint, factor=0.98))
    return out


CATALOGS = [catalog_rulehub, catalog_ddgksf, catalog_ree,
            catalog_zhiaon, catalog_kelee, catalog_longdark,
            catalog_yfamilys, catalog_nutrepo]


# ------------------------------------------------------------ converters
# Shared line-level mapping to official Surge syntax. A line that cannot
# be mapped is dropped and counted; candidates losing too much are
# ineligible (see convert_candidate).

MAP_LOCAL_BODY = {
    "reject-dict": ('text', '{}'),
    "reject-array": ('text', '[]'),
    "reject-200": ('text', ''),
    "reject-img": ('tiny-gif', None),
    "reject-tinygif": ('tiny-gif', None),
}


def map_local_line(pattern, variant):
    dtype, body = MAP_LOCAL_BODY[variant]
    if body is None:
        return "%s data-type=tiny-gif status-code=200" % pattern
    return ('%s data-type=text data="%s" status-code=200 '
            'header="Content-Type: application/json"'
            % (pattern, body.replace('"', '\\"')))


class ModuleBuilder:
    def __init__(self):
        self.sections = {}
        self.dropped = 0
        self.kept = 0

    def add(self, section, line):
        line = line.strip()
        if not line:
            return
        lst = self.sections.setdefault(section, [])
        if line not in lst:
            lst.append(line)
        self.kept += 1

    def drop(self):
        self.dropped += 1


def fix_rule(line, b, arguments):
    """Normalize one [Rule] line; returns line or None."""
    s = line.strip()
    s = re.sub(r"^DST-PORT\b", "DEST-PORT", s)
    s = re.sub(r"^NETWORK\b", "PROTOCOL", s)
    s = re.sub(r"^host-suffix\s*,\s*", "DOMAIN-SUFFIX,", s, flags=re.I)
    s = re.sub(r"^host-keyword\s*,\s*", "DOMAIN-KEYWORD,", s, flags=re.I)
    s = re.sub(r"^host\s*,\s*", "DOMAIN,", s, flags=re.I)
    s = re.sub(r"^ip-cidr6\s*,\s*", "IP-CIDR6,", s, flags=re.I)
    s = re.sub(r"^ip-cidr\s*,\s*", "IP-CIDR,", s, flags=re.I)
    s = re.sub(r"^user-agent\s*,\s*", "USER-AGENT,", s, flags=re.I)
    s = re.sub(r"^url-regex\s*,\s*", "URL-REGEX,", s, flags=re.I)
    # Qx lowercase policies
    s = re.sub(r",\s*reject\s*$", ",REJECT", s)
    s = re.sub(r",\s*direct\s*$", ",DIRECT", s)
    s = re.sub(r",\s*proxy\s*$", ",{{{policy}}}", s)
    if re.search(r",\s*(PROXY|GLOBAL)\s*(,|$)", s):
        s = re.sub(r",\s*(PROXY|GLOBAL)\s*(,|$)", r",{{{policy}}}\2", s)
        arguments.setdefault("policy", "Proxy")
    if s.startswith("FINAL"):
        return None
    if s.startswith("URL-REGEX") and ",pre-matching" in s:
        s = s.replace(",pre-matching", "")
    flags = {"no-resolve", "pre-matching", "extended-matching",
             "dns-failed", "include-children", "requires-resolve"}
    parts = s.rsplit(",", 2)
    for i in range(len(parts) - 1, 0, -1):
        pol = parts[i].strip()
        if pol in flags or pol.startswith("notification-") \
                or pol.startswith("update-interval=") \
                or pol.startswith("always-capture"):
            continue
        if pol not in ("DIRECT", "REJECT", "REJECT-DROP",
                       "REJECT-NO-DROP", "REJECT-TINYGIF", "CELLULAR") \
                and not pol.startswith("{{{"):
            parts[i] = "{{{policy}}}"
            arguments.setdefault("policy", "Proxy")
            s = ",".join(parts)
        break
    # IP-CIDR carrying an IPv6 range -> IP-CIDR6
    m = re.match(r"IP-CIDR,([^,]*:[^,]*),(.*)$", s)
    if m:
        s = "IP-CIDR6,%s,%s" % (m.group(1), m.group(2))
    return s


def add_rewrite_action(b, pattern, action, rest=""):
    """Map a Qx/Loon rewrite action onto Surge sections."""
    action = action.strip().lower()
    rest = rest.strip()
    if action in MAP_LOCAL_BODY:
        b.add("Map Local", map_local_line(pattern, action))
    elif action in ("reject", "reject-drop"):
        b.add("URL Rewrite", "%s _ reject" % pattern)
    elif action in ("302", "307", "header"):
        if rest:
            b.add("URL Rewrite", "%s %s %s" % (pattern, rest, action))
        else:
            b.drop()
    elif action in ("response-body-json-jq", "json-jq"):
        expr = rest.strip("'\"")
        b.add("Body Rewrite",
              "http-response-jq %s '%s'" % (pattern, expr.replace("'", "\\u0027")))
    elif action in ("request-body-json-jq",):
        expr = rest.strip("'\"")
        b.add("Body Rewrite",
              "http-request-jq %s '%s'" % (pattern, expr.replace("'", "\\u0027")))
    elif action in ("response-body-json-del", "json-del"):
        paths = [p.strip() for p in re.split(r"[,\s]+", rest) if p.strip()]
        if paths:
            expr = "del(%s)" % ", ".join(
                p if p.startswith(".") else "." + p for p in paths)
            b.add("Body Rewrite", "http-response-jq %s '%s'" % (pattern, expr))
        else:
            b.drop()
    elif action in ("response-body-replace-regex", "request-body-replace-regex"):
        kind = "http-response" if action.startswith("response") else "http-request"
        b.add("Body Rewrite", "%s %s %s" % (kind, pattern, rest))
    elif action in ("response-header-replace-regex",
                    "request-header-replace-regex",
                    "response-header-add", "request-header-add",
                    "response-header-del", "request-header-del",
                    "response-header-replace", "request-header-replace"):
        direction = "http-response" if action.startswith("response") \
            else "http-request"
        act = "header-" + action.split("header-", 1)[1]
        b.add("Header Rewrite", "%s %s %s %s" % (direction, pattern, act, rest))
    elif action == "mock-response-body":
        # data-type=text data="..." status-code=200 header=...
        b.add("Map Local", "%s %s" % (pattern, rest))
    elif action in ("script-response-body", "script-request-body",
                    "script-response-header", "script-request-header",
                    "script-analyze-echo-response", "echo-response"):
        if action == "echo-response":
            b.add("Map Local", map_local_line(pattern, "reject-dict"))
            return
        stype = "http-response" if "response" in action else "http-request"
        url = rest.split()[0] if rest else ""
        if url.startswith("http"):
            name = script_name(url, b)
            b.add("Script", "%s = type=%s, pattern=%s, script-path=%s, "
                            "requires-body=true" % (name, stype, pattern, url))
        else:
            b.drop()
    else:
        b.drop()


def script_name(url, b):
    base = os.path.splitext(os.path.basename(
        urllib.parse.urlparse(url).path))[0] or "script"
    base = re.sub(r"[^\w]+", "_", base)
    existing = b.sections.get("Script", [])
    name, n = base, 2
    while any(line.startswith(name + " ") or line.startswith(name + "=")
              for line in existing):
        name = "%s_%d" % (base, n)
        n += 1
    return name


LOON_DSL_RE = re.compile(
    r"^(request|response)\s+if\s+\$\{url\}\s*~=\s*/(.+?)/([a-z]*)\s+then\s+(.+)$")


def convert_loon_dsl(line, b):
    m = LOON_DSL_RE.match(line.strip())
    if not m:
        b.drop()
        return
    direction, pattern, _flags, rest = m.groups()
    pattern = pattern.replace("\\/", "/")
    # action(args) with optional `with k=v, ...`
    am = re.match(r"([\w\-]+)\s*(?:\((.*)\))?\s*(?:with\s+(.*))?$", rest)
    if not am:
        b.drop()
        return
    action, args, _with = am.group(1), (am.group(2) or "").strip(), am.group(3)
    amap = {"reject_dict": "reject-dict", "reject_array": "reject-array",
            "reject_img": "reject-img", "reject": "reject"}
    if action in amap:
        add_rewrite_action(b, pattern, amap[action])
    elif action == "script":
        url = args.strip("'\"")
        if url.startswith("http"):
            stype = "http-request" if direction == "request" else "http-response"
            name = script_name(url, b)
            b.add("Script", "%s = type=%s, pattern=%s, script-path=%s, "
                            "requires-body=true" % (name, stype, pattern, url))
        else:
            b.drop()
    elif action in ("response_body_json_del", "json_del"):
        add_rewrite_action(b, pattern, "response-body-json-del",
                           args.replace('"', ""))
    elif action in ("response_body_json_jq", "json_jq"):
        add_rewrite_action(b, pattern, "response-body-json-jq", args)
    elif action in ("redirect",):
        add_rewrite_action(b, pattern, "302", args.strip("'\""))
    else:
        b.drop()


def convert_classic_rewrite(line, b):
    """Loon/Qx classic: <pattern> <action> [rest]  (Qx has 'url' marker)."""
    s = line.strip()
    m = re.match(r"^(\S+)\s+url\s+(\S+)(?:\s+(.*))?$", s)
    if not m:
        m = re.match(r"^(\S+)\s+(\S+)(?:\s+(.*))?$", s)
    if not m:
        b.drop()
        return
    pattern, action, rest = m.group(1), m.group(2), m.group(3) or ""
    add_rewrite_action(b, pattern, action, rest)


def convert_loon_script(line, b):
    s = line.strip()
    if LOON_DSL_RE.match(s):
        convert_loon_dsl(s, b)
        return
    # cron "expr" script-path=..., tag=...
    m = re.match(r'^cron\s+"([^"]+)"\s+(.*)$', s)
    if m:
        params = parse_params(m.group(2))
        url = params.get("script-path", "")
        if url.startswith("http"):
            b.add("Script", "%s = type=cron, cronexp=%s, script-path=%s"
                            % (script_name(url, b),
                               m.group(1).replace("?", "*"), url))
        else:
            b.drop()
        return
    m = re.match(r"^(http-request|http-response|generic|network-changed|"
                 r"notification)\s+(\S+)?\s*(.*)$", s)
    if m:
        stype, pattern, rest = m.group(1), m.group(2), m.group(3)
        params = parse_params(rest if "script-path" in rest else
                              (pattern + " " + rest if pattern else rest))
        url = params.get("script-path", "")
        if not url.startswith("http"):
            b.drop()
            return
        name = script_name(url, b)
        if stype in ("http-request", "http-response"):
            b.add("Script", "%s = type=%s, pattern=%s, script-path=%s, "
                            "requires-body=true"
                            % (name, stype, pattern, url))
        elif stype == "generic":
            b.add("Script", "%s = type=generic, script-path=%s" % (name, url))
        else:
            b.add("Script", "%s = type=event, event-name=%s, script-path=%s"
                            % (name, stype, url))
        return
    b.drop()


def parse_params(text):
    params = {}
    for part in re.split(r",\s*(?=[\w\-]+=)", text or ""):
        if "=" in part:
            k, v = part.split("=", 1)
            params[k.strip()] = v.strip().strip("'\"")
    return params


def fix_script_line(line, b):
    """Normalize a Surge [Script] line; drop Loon-only params."""
    s = line.strip()
    if "=" not in s:
        b.drop()
        return
    name, rest = s.split("=", 1)
    params = parse_params(rest)
    if "type" not in params or "script-path" not in params:
        b.drop()
        return
    keep = ["type", "pattern", "cronexp", "event-name", "script-path",
            "requires-body", "binary-body-mode", "timeout", "argument",
            "engine", "debug", "max-size", "wake-system", "enable",
            "allow-other-hosts", "script-update-interval"]
    parts = []
    for k in keep:
        if k in params:
            v = params[k]
            if k in ("requires-body", "binary-body-mode", "debug",
                     "wake-system", "enable", "allow-other-hosts"):
                v = {"1": "true", "0": "false"}.get(v, v)
            if k == "cronexp":
                v = v.replace("?", "*")
            parts.append("%s=%s" % (k, v))
    b.add("Script", "%s = %s" % (name.strip(), ", ".join(parts)))


def fix_url_rewrite(line, b):
    s = line.strip()
    parts = s.split()
    if len(parts) < 3:
        b.drop()
        return
    pattern, replacement, action = parts[0], parts[1], parts[2].lower()
    if action in MAP_LOCAL_BODY:
        b.add("Map Local", map_local_line(pattern, action))
    elif action == "transparent":
        b.add("URL Rewrite", "%s %s header" % (pattern, replacement))
    elif action in ("header", "302", "307", "reject"):
        if action == "reject":
            replacement = "_"
        b.add("URL Rewrite", "%s %s %s" % (pattern, replacement, action))
    else:
        b.drop()


def fix_mitm_hosts(value):
    hosts = []
    for h in value.split(","):
        h = h.strip().replace("%APPEND%", "").replace("%INSERT%", "").strip()
        h = re.sub(r":\*$", ":0", h)
        if h and h not in hosts:
            hosts.append(h)
    return hosts


SECTION_ORDER = ["General", "Rule", "URL Rewrite", "Header Rewrite",
                 "Body Rewrite", "Map Local", "Script", "Panel",
                 "Host", "MITM"]
CATEGORY_MAP = {
    "广告拦截": "去广告", "应用净化": "去广告", "流媒体": "影音",
    "应用解锁": "会员解锁", "脚本增强": "功能增强",
    "网络工具": "网络隐私", "Apple 服务": "功能增强",
    "规则分流": "功能增强", "字幕翻译": "功能增强",
    "会员解锁": "会员解锁", "功能增强": "功能增强", "去广告": "去广告",
}


def render(header, b):
    lines = []
    for k in ("name", "desc", "category", "author", "homepage", "icon",
              "date", "version", "system", "arguments", "arguments-desc"):
        if header.get(k):
            lines.append("#!%s=%s" % (k, header[k]))
    for section in SECTION_ORDER:
        rows = b.sections.get(section)
        if rows:
            lines.append("")
            lines.append("[%s]" % section)
            lines.extend(rows)
    for section, rows in b.sections.items():
        if section not in SECTION_ORDER and rows:
            lines.append("")
            lines.append("[%s]" % section)
            lines.extend(rows)
    return "\n".join(lines) + "\n"


def normalize_module(text, c):
    """Surge .sgmodule / Loon .lpx/.plugin -> official Surge module."""
    header, arguments = {}, {}
    b = ModuleBuilder()
    section = None
    mitm_hosts = []
    for raw in text.splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("#!"):
            if "=" in s:
                k, v = s[2:].split("=", 1)
                k, v = k.strip().lower(), v.strip()
                if k == "tag":
                    header.setdefault("category", v)
                elif k == "system":
                    vals = [x.strip().lower() for x in v.split(",")]
                    vals = [x for x in vals if x in ("ios", "mac", "tvos")]
                    if vals:
                        header.setdefault(k, vals[0])
                elif k in ("name", "desc", "author", "homepage", "icon",
                           "date", "version", "category",
                           "arguments-desc"):
                    header.setdefault(k, v)
                elif k == "arguments":
                    for part in v.split(","):
                        part = part.strip()
                        if ":" in part:
                            ak, av = part.split(":", 1)
                            if re.fullmatch(r"[A-Za-z0-9_]+", ak.strip()):
                                arguments[ak.strip()] = av.strip()
                        elif part and re.fullmatch(r"[A-Za-z0-9_]+", part):
                            arguments[part] = '""'
            continue
        if s.startswith("#") or s.startswith("//") or s.startswith(";"):
            continue
        if s.startswith("[") and s.endswith("]"):
            section = s[1:-1].strip()
            low = section.lower()
            section = {"mitm": "MITM", "rule": "Rule", "rewrite": "Rewrite",
                       "script": "Script", "panel": "Panel",
                       "general": "General", "host": "Host",
                       "url rewrite": "URL Rewrite",
                       "header rewrite": "Header Rewrite",
                       "body rewrite": "Body Rewrite",
                       "map local": "Map Local",
                       "argument": "Argument"}.get(low, section)
            continue
        if section is None:
            continue
        if section == "Rule":
            fixed = fix_rule(s, b, arguments)
            if fixed:
                b.add("Rule", fixed)
            else:
                b.drop()
        elif section == "Rewrite":
            if LOON_DSL_RE.match(s):
                convert_loon_dsl(s, b)
            else:
                convert_classic_rewrite(s, b)
        elif section == "URL Rewrite":
            fix_url_rewrite(s, b)
        elif section in ("Header Rewrite", "Body Rewrite", "Map Local",
                         "Panel", "Host", "General"):
            if section == "Map Local" and "data-type" not in s:
                b.drop()
            else:
                b.add(section, s)
        elif section == "Script":
            if c["format"] == "loon":
                convert_loon_script(s, b)
            else:
                fix_script_line(s, b)
        elif section == "MITM":
            if s.lower().startswith("hostname"):
                mitm_hosts.extend(fix_mitm_hosts(s.split("=", 1)[1]))
            # other MITM keys from foreign modules are dropped: a module
            # must not carry ca material etc. (validate.py hard-errors)
        elif section == "Argument":
            # Loon [Argument] name = type,default,... -> Surge argument
            m = re.match(r"([\w]+)\s*=\s*\w+\s*,\s*([^,]+)", s)
            if m:
                arguments.setdefault(m.group(1), m.group(2).strip())
        else:
            b.drop()
    if mitm_hosts:
        b.add("MITM", "hostname = %APPEND% " + ", ".join(
            dict.fromkeys(mitm_hosts)))
    return header, arguments, b


def convert_qx(text, c):
    header, arguments = {}, {}
    b = ModuleBuilder()
    section = None
    mitm_hosts = []
    for raw in text.splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("#!"):
            if "=" in s:
                k, v = s[2:].split("=", 1)
                if k.strip().lower() in ("name", "desc", "author",
                                         "homepage", "icon", "date"):
                    header.setdefault(k.strip().lower(), v.strip())
            continue
        if s.startswith("//"):
            m = re.match(r"//\s*@(\w+)\s+(.*)", s)
            if m:
                key, val = m.group(1).lower(), m.group(2).strip()
                if key in ("scriptname", "name"):
                    header.setdefault("name", val)
                elif key == "author":
                    header.setdefault("author", val)
                elif key == "updatetime":
                    header.setdefault("date", val)
                elif key == "function":
                    header.setdefault("desc", val)
            continue
        if s.startswith("#") or s.startswith(";"):
            continue
        if s.startswith("[") and s.endswith("]"):
            section = s[1:-1].strip().lower()
            continue
        if s.lower().startswith("hostname"):
            mitm_hosts.extend(fix_mitm_hosts(s.split("=", 1)[1]))
            continue
        if re.match(r"^(host|host-suffix|host-keyword|ip-cidr|ip6-cidr|"
                    r"user-agent|url-regex)\s*,", s, re.I):
            fixed = fix_rule(s, b, arguments)
            if fixed:
                b.add("Rule", fixed)
            continue
        if section in ("filter_local", "filter_remote"):
            fixed = fix_rule(s, b, arguments)
            if fixed:
                b.add("Rule", fixed)
            else:
                b.drop()
            continue
        if section in ("task_local", "server_local", "dns"):
            b.drop()
            continue
        # default: rewrite line
        convert_classic_rewrite(s, b)
    if mitm_hosts:
        b.add("MITM", "hostname = %APPEND% " + ", ".join(
            dict.fromkeys(mitm_hosts)))
    return header, arguments, b


def finalize(header, arguments, b, c):
    header.setdefault("name", c["name"])
    if not header.get("desc"):
        header["desc"] = c.get("desc") or c["name"]
    cat = header.get("category") or c.get("category") or "去广告"
    header["category"] = CATEGORY_MAP.get(cat.split(",")[0].strip(),
                                          cat.split(",")[0].strip())
    if c.get("author") and not header.get("author"):
        header["author"] = c["author"]
    if arguments:
        parts = []
        for k, v in arguments.items():
            v = str(v).strip()
            if v == "":
                v = '""'
            elif "," in v and not (v.startswith('"') and v.endswith('"')):
                v = '"%s"' % v
            parts.append("%s:%s" % (k, v))
        header["arguments"] = ", ".join(parts)
    # supplements (e.g. PinDuoDuo Titan bypass) survive source switches
    supp = conv.SUPPLEMENTS.get(c.get("supplement_key", ""))
    if supp:
        for rule in supp.get("rules", []):
            b.add("Rule", rule)
        for ml in supp.get("map_local", []):
            b.add("Map Local", ml)
    return render(header, b)


def coverage(b):
    weights = {"Rule": 1, "URL Rewrite": 2, "Header Rewrite": 2,
               "Body Rewrite": 2, "Map Local": 2, "Script": 3,
               "Panel": 2, "Host": 1, "General": 1, "MITM": 0}
    return sum(weights.get(s, 1) * len(rows)
               for s, rows in b.sections.items())


def validate_text(text):
    with tempfile.NamedTemporaryFile("w", suffix=".sgmodule",
                                     delete=False, encoding="utf-8") as fh:
        fh.write(text)
        path = fh.name
    try:
        val.ERRORS.clear()
        val.WARNINGS.clear()
        val.validate_file(path, True)
        return list(val.ERRORS)
    finally:
        os.unlink(path)


def convert_candidate(c, text):
    """Returns (module_text, extras, coverage, dropped_ratio) or raises."""
    if "<html" in text[:500].lower():
        raise ValueError("HTML instead of module (UA gate?)")
    extras = {}
    if c["format"] == "stash":
        result, extras = conv.convert_text(text, c["name"])
        b = ModuleBuilder()
        section = None
        for line in result.splitlines():
            s = line.strip()
            if s.startswith("[") and s.endswith("]"):
                section = s[1:-1]
            elif s and not s.startswith("#") and section:
                b.sections.setdefault(section, []).append(s)
        return result, extras, coverage(b), 0.0
    if c["format"] == "qx":
        header, arguments, b = convert_qx(text, c)
    else:
        header, arguments, b = normalize_module(text, c)
    total = b.kept + b.dropped
    ratio = (b.dropped / total) if total else 1.0
    if b.kept == 0:
        raise ValueError("nothing convertible")
    return finalize(header, arguments, b, c), extras, coverage(b), ratio


def header_date(text):
    """#!date= from a module header, as ISO date or None."""
    m = re.search(r"^#!date=(.+)$", text or "", re.M)
    dt = parse_date(m.group(1)) if m else None
    return dt.date().isoformat() if dt else None


def github_commit_date(url):
    """Last commit date of a raw.githubusercontent.com file, or None.

    Real upstream time for winners whose catalog carries no date
    (Rule-Hub, Thelongdarkorg, ddgksf2013/nutrepo GitHub links)."""
    m = re.match(r"https://raw\.githubusercontent\.com/"
                 r"([^/]+)/([^/]+)/([^/]+)/(.+)$", url or "")
    if not m:
        return None
    owner, repo, branch, path = m.groups()
    api = ("https://api.github.com/repos/%s/%s/commits?path=%s&sha=%s"
           "&per_page=1" % (owner, repo,
                            urllib.parse.quote(path), branch))
    try:
        data = json.loads(fetch(api))
        dt = parse_date(data[0]["commit"]["committer"]["date"])
        return dt.date().isoformat() if dt else None
    except Exception:
        return None


def score(c, cov, ratio):
    updated = parse_date(c.get("updated"))
    bonus = 0.0
    if updated:
        age_days = (datetime.datetime.now(datetime.timezone.utc)
                    - updated).days
        bonus = 0.30 * math.exp(-max(age_days, 0) / 180.0)
    return cov * c["factor"] * (1.0 + bonus) * (1.0 - 0.5 * ratio)


# ------------------------------------------------------------------ main

CK_RE = re.compile(r"(cookie|token)\s*(获取|提取)|获取\s*(cookie|token)",
                   re.I)


def existing_outputs():
    """kind -> existing output filename (stable subscription links)."""
    mapping = {}
    try:
        index = json.load(open("modules.json", encoding="utf-8"))
    except (OSError, ValueError):
        index = []
    for item in index:
        mapping.setdefault(kind_key(item["name"]), item["file"])
        stem = os.path.splitext(item["file"])[0]
        mapping.setdefault(kind_key(stem), item["file"])
    # filenames from before the multi-source switch (145 modules) win,
    # so Zoe's existing subscription links never break
    try:
        legacy = json.load(open("legacy-outputs.json", encoding="utf-8"))
        mapping.update(legacy)
    except (OSError, ValueError):
        pass
    return mapping


def safe_filename(c, used):
    hint = re.sub(r"[^\w.\-]+", "-", c.get("hint") or "").strip("-.")
    if not hint or not re.search(r"[A-Za-z0-9]", hint):
        hint = "%s-%s" % (c["site"].split(".")[0],
                          hashlib.sha1(c["kind"].encode()).hexdigest()[:8])
    name = hint + ".sgmodule"
    n = 2
    while name.lower() in used:
        name = "%s-%d.sgmodule" % (hint, n)
        n += 1
    used.add(name.lower())
    return name


CACHE_DIR = os.environ.get("MULTISOURCE_CACHE")
# aggregators throttle bursts; cap per-host concurrency
HOST_SEMAPHORES = {"yfamilys.com": threading.Semaphore(3),
                   "son.zhiaon.top": threading.Semaphore(8),
                   "kelee.one": threading.Semaphore(8),
                   "ddgksf2013.top": threading.Semaphore(8)}


def evaluate(c):
    try:
        cache_path = None
        if CACHE_DIR:
            cache_path = os.path.join(
                CACHE_DIR, hashlib.sha1(c["url"].encode()).hexdigest())
            if os.path.exists(cache_path):
                text = open(cache_path, encoding="utf-8").read()
            else:
                text = fetch(c["url"], ua=c["ua"])
                os.makedirs(CACHE_DIR, exist_ok=True)
                with open(cache_path, "w", encoding="utf-8") as fh:
                    fh.write(text)
        else:
            text = fetch(c["url"], ua=c["ua"])
    except Exception as exc:
        return c, None, "fetch failed: %s" % exc
    try:
        result, extras, cov, ratio = convert_candidate(c, text)
    except Exception as exc:
        return c, None, "convert failed: %s" % exc
    if ratio > 0.5:
        return c, None, "dropped %.0f%% of lines in conversion" % (ratio * 100)
    c = dict(c)
    c["coverage"] = cov
    c["dropped_ratio"] = round(ratio, 3)
    c["score"] = round(score(c, cov, ratio), 2)
    return c, (result, extras, text), None


def main():
    manual = conv.load_manual()
    excluded = conv.load_excluded()
    manual_kinds = set()
    for path in manual:
        try:
            with open(path, encoding="utf-8") as fh:
                for line in fh:
                    if line.startswith("#!name="):
                        manual_kinds.add(kind_key(line[7:].strip()))
                        break
        except OSError:
            pass

    candidates, site_counts = [], {}
    for fn in CATALOGS:
        try:
            got = fn()
        except Exception as exc:
            print("CATALOG FAILED %s: %s" % (fn.__name__, exc),
                  file=sys.stderr)
            return 1  # never shrink the repo on a source outage
        site_counts[got[0]["site"] if got else fn.__name__] = len(got)
        candidates.extend(got)
        print("catalog %s: %d" % (fn.__name__, len(got)))

    # pre-filter: manual kinds, excluded, cookie-capture (covered by the
    # hand-maintained Wool-Cookies/JD/Netease capture modules)
    pool = []
    for c in candidates:
        if c["kind"] in manual_kinds or c["name"] in excluded \
                or c["kind"] in {kind_key(e) for e in excluded}:
            continue
        if CK_RE.search(c["name"] + " " + c.get("desc", "")):
            continue
        if not c["kind"]:
            continue
        pool.append(c)
    print("candidates: %d total, %d after pre-filter"
          % (len(candidates), len(pool)))

    # supplement key: PinDuoDuo supplement applies to whichever source
    # wins the 拼多多 kind
    for c in pool:
        if c["kind"] == "拼多多":
            c["supplement_key"] = "PinDuoDuo"

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
        for c, payload, error in ex.map(evaluate, pool):
            c["error"] = error
            results.setdefault(c["kind"], []).append((c, payload))

    existing = existing_outputs()
    used_names = {os.path.basename(p).lower() for p in manual}
    winners, dedupe = [], {}
    for kind in sorted(results):
        entries = results[kind]
        eligible = [(c, p) for c, p in entries if p is not None]
        if not eligible:
            dedupe[kind] = {"winner": None,
                            "candidates": [brief(c) for c, _ in entries]}
            continue
        eligible.sort(key=lambda e: e[0]["score"], reverse=True)
        win_c = result = extras = None
        for cand_c, (cand_result, cand_extras, cand_raw) in eligible:
            errors = validate_text(cand_result)
            if errors:
                cand_c["error"] = "validate: %s" % errors[0]
                continue
            win_c, result, extras = cand_c, cand_result, cand_extras
            break
        if win_c is None:
            dedupe[kind] = {"winner": None,
                            "candidates": [brief(c) for c, _ in entries]}
            continue
        filename = existing.get(kind)
        if not filename or ("modules/" + filename) in manual \
                or filename.lower() in used_names:
            filename = safe_filename(win_c, used_names)
        else:
            used_names.add(filename.lower())
        # Native-format originals for the other clients' import buttons
        # (Zoe 2026-12-09: each button must import that client's own
        # format, never the Surge file). Best eligible candidate per
        # format; Surge button uses the converted winner in modules/.
        originals = {}
        for cand_c, (_r, _e, cand_raw) in eligible:
            fmt = cand_c["format"]
            if fmt == "surge":
                continue
            if fmt not in originals or \
                    cand_c["score"] > originals[fmt][0]["score"]:
                originals[fmt] = (cand_c, cand_raw)
        win_c = dict(win_c)
        # 热度/更新时间 for the web page sorting (Zoe 2026-12-09).
        # No source publishes download/view counts, so popularity is a
        # reproducible proxy: how widely this kind is collected across
        # the eight sources (distinct sites x100 + candidate versions).
        sites_count = len({c["site"] for c, _ in entries})
        win_c["sites_count"] = sites_count
        win_c["candidates_count"] = len(entries)
        win_c["popularity"] = sites_count * 100 + len(entries)
        dt = parse_date(win_c.get("updated"))
        win_c["updated_at"] = (dt.date().isoformat() if dt
                               else header_date(result))
        win_c["originals"] = originals
        win_c["output"] = "modules/" + filename
        win_c["result"] = result
        win_c["extras"] = extras
        winners.append(win_c)
        losers = [brief(c) for c, _ in entries if c is not win_c]
        dedupe[kind] = {
            "output": win_c["output"],
            "winner": brief(win_c),
            "reason": ("coverage %d, score %.2f (recency+format adjusted); "
                       "%d candidate(s) across %d source(s)"
                       % (win_c["coverage"], win_c["score"], len(entries),
                          len({c['site'] for c, _ in entries}))),
            "losers": losers,
        }

    # Preserve previous winners whose kind produced no eligible
    # candidate this run (e.g. yfamilys throttling GitHub egress):
    # a transient fetch failure must not delete published modules.
    try:
        prev_sources = json.load(open("sources.json", encoding="utf-8"))
    except (OSError, ValueError):
        prev_sources = []
    winner_kinds = {w["kind"] for w in winners}
    used_outputs = {w["output"] for w in winners}
    preserved = 0
    for prev in prev_sources:
        if prev.get("kind") in winner_kinds \
                or prev.get("output") in used_outputs \
                or prev.get("output") in manual:
            continue
        try:
            with open(prev["output"], encoding="utf-8") as fh:
                content = fh.read()
        except OSError:
            continue
        if validate_text(content):
            continue
        winners.append({
            "name": prev["name"], "site": prev["site"],
            "url": prev["url"], "kind": prev["kind"],
            "output": prev["output"], "result": content,
            "extras": {}, "originals": {},
            "prev_formats": prev.get("formats", {}),
            "updated_at": prev.get("updated_at") or header_date(content),
            "popularity": prev.get("popularity"),
            "sites_count": prev.get("sites_count"),
            "candidates_count": prev.get("candidates_count"),
            "coverage": 0, "score": 0})
        winner_kinds.add(prev["kind"])
        used_outputs.add(prev["output"])
        preserved += 1
        dedupe[prev["kind"]] = {
            "output": prev["output"],
            "winner": {"site": prev["site"], "name": prev["name"],
                       "url": prev["url"], "preserved": True},
            "reason": "preserved: no eligible candidate this run "
                      "(transient fetch failure)", "losers": []}
    if preserved:
        print("preserved previous winners: %d" % preserved)

    # Fill updated_at from GitHub commit history where the catalog
    # gave no date; unknown stays None (never fabricated).
    need_date = [w for w in winners if not w.get("updated_at")]
    if need_date:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for w, dt in zip(need_date,
                             ex.map(lambda w: github_commit_date(w["url"]),
                                    need_date)):
                w["updated_at"] = dt
        print("updated_at known: %d/%d"
              % (sum(1 for w in winners if w.get("updated_at")),
                 len(winners)))

    if len(winners) < 100:
        print("only %d winners; refusing to shrink repo" % len(winners),
              file=sys.stderr)
        return 1

    os.makedirs("modules", exist_ok=True)
    all_extras = {}
    format_dirs = {"loon": "loon", "stash": "stash", "qx": "qx",
                   "shadowrocket": "shadowrocket", "egern": "egern"}
    format_ext = {"stash": ".stoverride", "qx": ".conf",
                  "shadowrocket": ".module", "egern": ".sgmodule"}
    keep_originals = set()
    for w in winners:
        with open(w["output"], "w", encoding="utf-8") as fh:
            fh.write(w["result"])
        all_extras.update(w["extras"])
        stem = os.path.splitext(os.path.basename(w["output"]))[0]
        w["formats"] = {"surge": conv.REPO_RAW + w["output"]}
        for fmt, url in w.get("prev_formats", {}).items():
            if fmt == "surge":
                continue
            rel = None
            for prefix in (conv.REPO_RAW,
                           "https://raw.githubusercontent.com/"
                           "Zoe993/Stash-To-Surge/main/"):
                if url.startswith(prefix):
                    rel = url[len(prefix):]
                    break
            if rel and os.path.exists(rel):
                keep_originals.add(rel)
                w["formats"][fmt] = conv.REPO_RAW + rel
        for fmt, (oc, raw) in w.get("originals", {}).items():
            directory = format_dirs.get(fmt)
            if not directory:
                continue
            if fmt == "loon":
                ext = ".lpx" if oc["url"].lower().endswith(".lpx") \
                    else ".plugin"
            else:
                ext = format_ext.get(fmt, ".txt")
            rel = "%s/%s%s" % (directory, stem, ext)
            os.makedirs(directory, exist_ok=True)
            with open(rel, "w", encoding="utf-8") as fh:
                fh.write(raw if raw.endswith("\n") else raw + "\n")
            keep_originals.add(rel)
            w["formats"][fmt] = conv.REPO_RAW + rel
    for directory in format_dirs.values():
        if os.path.isdir(directory):
            for fn in os.listdir(directory):
                if directory + "/" + fn not in keep_originals:
                    os.remove(os.path.join(directory, fn))
    for path, content in all_extras.items():
        if path in manual:
            continue
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content if content.endswith("\n") else content + "\n")
    keep = {w["output"] for w in winners} | manual
    for fn in os.listdir("modules"):
        if "modules/" + fn not in keep:
            os.remove("modules/" + fn)
            print("removed stale modules/%s" % fn)
    manual_scripts = set()
    for path in manual:
        try:
            with open(path, encoding="utf-8") as fh:
                manual_scripts.update(re.findall(r"scripts/[\w.\-]+", fh.read()))
        except OSError:
            pass
    if os.path.isdir("scripts"):
        for fn in os.listdir("scripts"):
            if "scripts/" + fn not in all_extras \
                    and "scripts/" + fn not in manual_scripts:
                os.remove("scripts/" + fn)

    sources = [{"name": w["name"], "output": w["output"], "url": w["url"],
                "site": w["site"], "kind": w["kind"],
                "updated_at": w.get("updated_at"),
                "popularity": w.get("popularity"),
                "sites_count": w.get("sites_count"),
                "candidates_count": w.get("candidates_count"),
                "formats": w.get("formats", {})}
               for w in sorted(winners, key=lambda x: x["output"].lower())]
    with open("sources.json", "w", encoding="utf-8") as fh:
        json.dump(sources, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    with open("dedupe.json", "w", encoding="utf-8") as fh:
        json.dump({"generated": datetime.datetime.now(
                        datetime.timezone.utc).isoformat(),
                   "site_candidate_counts": site_counts,
                   "kinds": dedupe}, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    if os.path.exists("README.md"):
        conv.update_readme("README.md", sources)
    conv.write_modules_index()
    by_site = {}
    for w in winners:
        by_site[w["site"]] = by_site.get(w["site"], 0) + 1
    print("winners: %d kinds; by site: %s" % (len(winners), by_site))
    print("kinds with no eligible candidate: %d"
          % sum(1 for v in dedupe.values() if not v.get("winner")))
    return 0


def brief(c):
    return {"site": c["site"], "name": c["name"], "url": c["url"],
            "format": c["format"], "updated": c.get("updated"),
            "author": c.get("author", ""),
            "coverage": c.get("coverage"), "score": c.get("score"),
            "error": c.get("error")}


if __name__ == "__main__":
    sys.exit(main())

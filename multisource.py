#!/usr/bin/env python3
"""Multi-source module pull + per-kind fusion for Zoe993/MoKuai.

Six sources (Zoe 2026-12-09: each kind keeps only the most complete,
newest one across all sources; since 2026-12-13 same-kind modules
are FUSED: skeleton = best/manual, only verified incremental lines
from other candidates merge, #!desc credits contributing sources):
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
import base64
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

# kelee migrated its script directory Resource/Script/ ->
# Resource/JavaScript/ (old path 404s in Surge, seen 2026-12-15 on
# JingDong); normalize every emitted/fused line so stale donor or
# skeleton rows cannot reintroduce the dead path.
KELEE_OLD = "kelee.one/Resource/Script/"
KELEE_NEW = "kelee.one/Resource/JavaScript/"


def normalize_kelee(text):
    return text.replace(KELEE_OLD, KELEE_NEW)


def normalize_original(fmt, raw):
    """Clean a native-format original before publishing it for the
    other clients' import buttons (checked against official syntax
    2026-12-21): strip BOM/CRLF (246/404 Shadowrocket originals
    carried a BOM before #!name), rename Stash's non-official
    http.rewrite key to http.url-rewrite (stash.wiki HTTP rewrite
    page; the unknown key is silently ignored, losing the rule),
    drop QX main-config section headers from remote-rewrite files
    (QX rejects them with Invalid Line), and drop bare junk lines
    inside Shadowrocket/Egern [Script] sections, whose rows are
    always `name = type=...`."""
    text = raw.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    if fmt == "stash" and not re.search(r"(?m)^\s+url-rewrite\s*:", text):
        text = re.sub(r"(?m)^(\s+)rewrite(\s*:)", r"\1url-rewrite\2", text)
    if fmt == "qx":
        text = re.sub(r"(?mi)^\[(rewrite_local|mitm|filter_local|"
                      r"task_local)\]\s*\n", "", text)
    if fmt in ("shadowrocket", "egern"):
        out, section = [], None
        for line in text.split("\n"):
            head = re.match(r"^\[([^\]]+)\]\s*$", line.strip())
            if head:
                section = head.group(1)
            elif section == "Script":
                stripped = line.strip()
                if stripped and not stripped.startswith("#") \
                        and "=" not in stripped:
                    continue
            out.append(line)
        text = "\n".join(out)
    return text


def normalize_carried_original(fmt, rel):
    """Normalize a carried-over original file in place.

    Preserved winners keep their previous format files untouched, so
    without this they never pass through normalize_original and any
    BOM/CRLF/junk lines they carry survive every sync. Returns True
    when the file was rewritten."""
    try:
        with open(rel, encoding="utf-8") as fh:
            raw = fh.read()
    except (OSError, UnicodeDecodeError):
        return False
    text = normalize_original(fmt, raw)
    if not text.endswith("\n"):
        text += "\n"
    if text == raw:
        return False
    with open(rel, "w", encoding="utf-8") as fh:
        fh.write(text)
    return True


def _script_key(line):
    """(pattern, script-path) identity of a Script row, or None."""
    pat = re.search(r"pattern=([^,]+)", line)
    path = re.search(r"script-path=([^,]+)", line)
    if not pat or not path:
        return None
    # unescape \/ so escaped/unescaped spellings of one pattern dedupe
    return (pat.group(1).strip().replace("\\/", "/"),
            normalize_kelee(path.group(1).strip()))

# ------------------------------------------------------------------ fetch

def fetch(url, ua=UA_BROWSER, timeout=30):
    return conv.fetch(url, ua=ua, timeout=timeout)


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
    "淘宝": "淘宝", "taobao": "淘宝", "taobaoclean": "淘宝",
    "饿了么": "饿了么", "eleme": "饿了么",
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
                        mod.get("rawUrl") or
                        f"https://son.zhiaon.top/m/{mod['slug']}.sgmodule",
                        "surge",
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


def catalog_gholts():
    # main is the built output (flat modules/*.sgmodule + scripts/);
    # build holds the TypeScript sources under modules/<name>/.
    api = ("https://api.github.com/repos/gholts/surge"
           "/git/trees/main?recursive=1")
    data = json.loads(fetch(api))
    out = []
    for item in data.get("tree", []):
        path = item.get("path", "")
        if (item.get("type") == "blob" and path.startswith("modules/")
                and path.endswith(".sgmodule")):
            hint = os.path.splitext(os.path.basename(path))[0]
            name = re.sub(r"-(adblock|clean|enhance)$", "", hint)
            out.append(cand(
                "gholts/surge", name,
                "https://raw.githubusercontent.com/gholts/surge/main/"
                + path,
                "surge", author="gholts", hint=hint, factor=0.95))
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


def catalog_bobo():
    # BOBO Module Hub (Zoe 2026-12-21): data.json indexes the
    # BOBOLAOSHIV587/Rules repo; each item carries a raw direct link
    # and its native platform. Bare .js entries are scripts, not
    # modules. Aggregator, so factor below the original sources.
    data = json.loads(fetch(
        "https://module-hub.bobolaoshi.workers.dev/data.json"))
    items = data.get("items") or []
    if not items:
        raise ValueError("bobo data.json has no items")
    out = []
    for item in items:
        fmt = item.get("platform")
        url = item.get("snippetRaw") or ""
        if fmt not in ("surge", "loon", "qx") or not url:
            continue
        if item.get("isJs") or url.lower().endswith(".js"):
            continue  # bare scripts are not modules
        authors = ", ".join(a.get("name", "")
                            for a in item.get("authors", []))
        hint = os.path.splitext(item.get("file") or
                                os.path.basename(
                                    urllib.parse.urlparse(url).path))[0]
        out.append(cand("BOBO Module Hub", item.get("name", hint), url,
                        fmt, author=authors,
                        category=item.get("category", ""),
                        desc=item.get("desc", ""), hint=hint,
                        factor=0.95))
    if not out:
        raise ValueError("bobo data.json yielded no modules")
    return out


def catalog_qsoyq():
    # qsoyq Stash override collection (Zoe 2026-12-21):
    # docs.19940731.xyz tables link raw .stoverride files in the
    # qsoyq/stash repo. The two p.19940731.xyz online-API rows are
    # skipped: unreachable when checked and their install links do
    # not match the row names. Aggregator factor like BOBO.
    html = fetch("https://docs.19940731.xyz/Stash/stoverride/")
    out, seen, category = [], set(), ""
    for m in re.finditer(
            r"<h2[^>]*>([^<]+)</h2>|<tr>\s*<td>([^<]+)</td>\s*"
            r"<td><a href=([^\s>]+)>", html):
        if m.group(1):
            category = m.group(1).strip()
            continue
        name, url = m.group(2).strip(), m.group(3).strip("\"'")
        if not url.startswith("https://raw.githubusercontent.com/") \
                or not url.endswith(".stoverride") or url in seen:
            continue
        seen.add(url)
        hint = os.path.basename(
            urllib.parse.urlparse(url).path)[:-len(".stoverride")]
        out.append(cand("qsoyq/stash", name, url, "stash",
                        author="qsoyq", category=category,
                        hint=hint, factor=0.95))
    if not out:
        raise ValueError("qsoyq page yielded no overrides")
    return out


CATALOGS = [catalog_rulehub, catalog_ddgksf, catalog_ree,
            catalog_zhiaon, catalog_kelee, catalog_longdark,
            catalog_gholts, catalog_yfamilys, catalog_nutrepo,
            catalog_bobo, catalog_qsoyq]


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



# ------------------------------------------------------------ arg naming
# Surge parameter names are [A-Za-z0-9_] only (profile/module.html).
# Upstream Loon/Surge-native modules use dotted (Host.OverseaVideo) and
# Chinese names; rename deterministically and rewrite placeholders, or
# Surge silently never substitutes them (audit 2026-12-09: 132 places).
_ARG_RENAME = {}
def arg_name(name):
    if re.fullmatch(r"[A-Za-z0-9_]+", name):
        return name
    if name in _ARG_RENAME:
        return _ARG_RENAME[name]
    new = re.sub(r"[^A-Za-z0-9_]+", "_", name).strip("_")
    if not new or new[0].isdigit():
        # Chinese/other names: stable hash suffix keeps it unique
        import hashlib as _hl
        new = "arg_" + _hl.sha1(name.encode()).hexdigest()[:8]
    _ARG_RENAME[name] = new
    return new


def rename_placeholders(text):
    return re.sub(r"\{\{\{([^{}]+)\}\}\}",
                  lambda m: "{{{%s}}}" % arg_name(m.group(1)), text)


def fix_pattern(pattern):
    """Repair patterns that compile in ICU but cannot match as intended:
    ^*.host (quantified anchor, matches substring anywhere) and unknown
    escapes like \c / \i (typos for the literal letter)."""
    if pattern.startswith("^*"):
        rest = pattern[2:]
        rest = rest.replace(".", r"\.")
        pattern = r"^https?://[^/]*\." + rest.lstrip(".")
    pattern = re.sub(r"\\([A-Za-z])",
                     lambda m: m.group(0) if m.group(1) in
                     "dDwWsSbBAzZfnrtv0123456789pPQExuU" else m.group(1),
                     pattern)
    return pattern


def fix_map_local_line(line):
    """Map Local data= with unescaped quotes/spaces breaks field
    tokenization (data="{"code": 0}"); re-encode such bodies base64."""
    m = re.match(r"^(\S+)\s+(.*)$", line)
    if not m:
        return line
    pattern, rest = m.group(1), m.group(2)
    # Loon mock options: data-type=json + data-path=<URL> are not Surge
    # Map Local syntax (http/map-local.html: file/text/tiny-gif/base64).
    _dp = re.search(r"data-path=(\S+)", rest)
    if _dp:
        rest = rest.replace(_dp.group(0), "data=" + _dp.group(1))
        rest = re.sub(r"data-type=\S+", "data-type=file", rest)
        if "data-type=" not in rest:
            rest = "data-type=file " + rest
    rest = re.sub(r"data-type=json\b", "data-type=text", rest)
    if "mock-data-is-base64=true" in rest:
        # Loon/Qx mock flag: body is base64; Surge spells it data-type
        rest = rest.replace(" mock-data-is-base64=true", "")
        rest = re.sub(r"data-type=text", "data-type=base64", rest)
        rest = re.sub(r'data="([^"]*)"', r"data=\1", rest)
        return "%s %s" % (fix_pattern(pattern), rest)
    rest = rest.replace(" mock-data-is-base64=false", "")
    dm = re.search(r"data=(.*?)(?=\s+(?:header|status-code|"
                   r"update-interval|data-type)=|$)", rest)
    if not dm:
        return "%s %s" % (fix_pattern(pattern), rest)
    raw = dm.group(1).strip()
    body = raw[1:-1] if len(raw) >= 2 and raw[0] == raw[-1] == '"' else raw
    if '"' not in body and " " not in body:
        return "%s %s" % (fix_pattern(pattern), rest)
    b64 = base64.b64encode(body.encode()).decode()
    rest = rest[:dm.start()] + "data=" + b64 + rest[dm.end():]
    rest = re.sub(r"data-type=text", "data-type=base64", rest)
    if "data-type=" not in rest:
        rest = "data-type=base64 " + rest
    return "%s %s" % (fix_pattern(pattern), rest)


def fix_rule(line, b, arguments):
    """Normalize one [Rule] line; returns line or None."""
    s = line.strip()
    if re.fullmatch(r"[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+", s):
        return "DOMAIN,%s,REJECT" % s
    s = re.sub(r"^ip6-cidr\s*,", "IP-CIDR6,", s, flags=re.I)
    s = re.sub(r"^DOMAIN,\*\.?([^,]+),", r"DOMAIN-SUFFIX,\1,", s)
    _m = re.match(r"^([A-Za-z][A-Za-z0-9-]*),", s)
    if _m and _m.group(1) != _m.group(1).upper():
        s = _m.group(1).upper() + s[_m.end(1):]
    # Stash DOMAIN-REGEX has no Surge counterpart; "." (any domain)
    # maps to DOMAIN-WILDCARD,*, other patterns to anchored URL-REGEX.
    s = re.sub(r"DOMAIN-REGEX,\.(?=[,)])", "DOMAIN-WILDCARD,*", s)
    s = re.sub(r"DOMAIN-REGEX,([^,()]+)",
               r"URL-REGEX,^https?://(?:\1)(?::\\d+)?/", s)
    s = re.sub(r"^DST-PORT\b", "DEST-PORT", s)
    s = re.sub(r"^NETWORK\b", "PROTOCOL", s)
    s = re.sub(r"^host-wildcard\s*,\s*", "DOMAIN-WILDCARD,", s, flags=re.I)
    s = re.sub(r"^host-suffix\s*,\s*", "DOMAIN-SUFFIX,", s, flags=re.I)
    s = re.sub(r"^host-keyword\s*,\s*", "DOMAIN-KEYWORD,", s, flags=re.I)
    s = re.sub(r"^host\s*,\s*", "DOMAIN,", s, flags=re.I)
    s = re.sub(r"^ip-cidr6\s*,\s*", "IP-CIDR6,", s, flags=re.I)
    s = re.sub(r"^ip-cidr\s*,\s*", "IP-CIDR,", s, flags=re.I)
    s = re.sub(r"^user-agent\s*,\s*", "USER-AGENT,", s, flags=re.I)
    s = re.sub(r"^url-regex\s*,\s*", "URL-REGEX,", s, flags=re.I)
    # trailing // comment would hide the policy token from the checks
    s = re.sub(r"\s+//\s.*$", "", s)
    # QX filter tail params have no Surge rule equivalent; strip before
    # policy detection or they get mistaken for the policy token.
    s = re.sub(r",\s*(force-cellular|multi-interface|via-interface=[^,]*)"
               r"\s*$", "", s, flags=re.I)
    # Loon REJECT-DICT/ARRAY/IMG/200 in rule position: Surge rule
    # policies have no such variants; REJECT is the intercepting
    # equivalent (never silently map to the proxy policy).
    # REJECT-TINYGIF is an official Surge policy (policies/reject.html);
    # only the Loon/QX variants without a Surge counterpart fold to REJECT.
    s = re.sub(r",\s*REJECT-(DICT|ARRAY|IMG|200)\b", ",REJECT", s)
    # Qx lowercase policies
    s = re.sub(r",\s*reject\s*$", ",REJECT", s)
    s = re.sub(r",\s*direct\s*$", ",DIRECT", s)
    s = re.sub(r",\s*proxy\s*$", ",{{{policy}}}", s)
    if re.search(r",\s*(PROXY|GLOBAL)\s*(,|$)", s):
        s = re.sub(r",\s*(PROXY|GLOBAL)\s*(,|$)", r",{{{policy}}}\2", s)
        arguments.setdefault("policy", "Proxy")
    if s.startswith("FINAL") or re.match(r"MATCH\s*,", s, re.I):
        return None
    # Loon: a rule without a policy defaults to DIRECT (nsloon.app Rule).
    _parts0 = s.split(",")
    if len(_parts0) == 2 and _parts0[0].strip().upper() in (
            "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD", "DOMAIN-WILDCARD",
            "IP-CIDR", "IP-CIDR6", "GEOIP", "USER-AGENT", "URL-REGEX"):
        s = s + ",DIRECT"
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
                       "REJECT-NO-DROP", "REJECT-TINYGIF", "CELLULAR",
                       "CELLULAR-ONLY", "HYBRID", "NO-HYBRID") \
                and not pol.startswith("{{{"):
            parts[i] = "{{{policy}}}"
            arguments.setdefault("policy", "Proxy")
            s = ",".join(parts)
        break
    # IP-CIDR carrying an IPv6 range -> IP-CIDR6
    m = re.match(r"IP-CIDR,([^,]*:[^,]*),(.*)$", s)
    if m:
        s = "IP-CIDR6,%s,%s" % (m.group(1), m.group(2))
    # IP rules before domain rules trigger DNS lookups in Surge unless
    # no-resolve is set (Surge warns about this in its event log).
    if re.match(r"IP-CIDR6?,", s) and "no-resolve" not in s:
        s = s.rstrip() + ",no-resolve"
    # Surge: a rule value containing a comma must be quoted
    # (rules/overview.html), e.g. URL-REGEX with {1,3} quantifiers.
    _qm = re.match(r"^(URL-REGEX|USER-AGENT|DOMAIN-KEYWORD),(.+)$", s)
    if _qm and "," in _qm.group(2) and not _qm.group(2).startswith('"'):
        _toks = _qm.group(2).rsplit(",", 1)
        if len(_toks) == 2 and "," in _toks[0]:
            s = '%s,"%s",%s' % (_qm.group(1),
                                 _toks[0].replace('"', '\\"'), _toks[1])
    return s


def _jq_expr(rest):
    expr = rest.strip()
    if len(expr) >= 2 and expr[0] == expr[-1] and expr[0] in "'\"`":
        expr = expr[1:-1]
    return expr.replace("'", "\\u0027")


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
    elif action in ("response-body-json-jq", "json-jq",
                    "jsonjq-response-body"):
        b.add("Body Rewrite",
              "http-response-jq %s '%s'" % (pattern, _jq_expr(rest)))
    elif action in ("request-body-json-jq", "jsonjq-request-body"):
        b.add("Body Rewrite",
              "http-request-jq %s '%s'" % (pattern, _jq_expr(rest)))
    elif action in ("response-body-json-del", "json-del"):
        paths = [p.strip() for p in re.split(r"[,\s]+", rest) if p.strip()]
        if paths:
            def _jqpath2(p):
                p = p[1:] if p.startswith(".") else p
                out = ""
                for seg in p.split("."):
                    if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", seg):
                        out += "." + seg
                    else:
                        out += '["%s"]' % seg.replace('"', '\\"')
                return out
            expr = "del(%s)" % ", ".join(_jqpath2(p) for p in paths)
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
                    "response-header-replace", "request-header-replace",
                    # Loon legacy unprefixed forms are request-side
                    "header-add", "header-del", "header-replace",
                    "header-replace-regex"):
        direction = "http-response" if action.startswith("response") \
            else "http-request"
        act = "header-" + action.split("header-", 1)[1]
        if act == "header-del" and len(rest.split()) > 1:
            for hdr in rest.split():
                b.add("Header Rewrite", "%s %s header-del %s"
                      % (direction, pattern, hdr))
        else:
            b.add("Header Rewrite", "%s %s %s %s"
                  % (direction, pattern, act, rest))
    elif action in ("response-body-json-add", "request-body-json-add",
                    "response-body-json-replace",
                    "request-body-json-replace"):
        # Loon: <path> <json-value>; Surge jq assignment (add only when
        # absent, replace only when present and not false/null).
        mm = re.match(r"^(\S+)\s+(.+)$", rest, re.S)
        if not mm:
            b.drop()
        else:
            _p = mm.group(1)[1:] if mm.group(1).startswith(".") \
                else mm.group(1)
            _path = "".join(
                "." + seg if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", seg)
                else '["%s"]' % seg.replace('"', '\\"')
                for seg in _p.split("."))
            if action.endswith("-add"):
                expr = "if %s == null then %s = %s end" % (
                    _path, _path, mm.group(2).strip())
            else:
                expr = ("if %s != false and %s != null "
                        "then %s = %s end" % (_path, _path, _path,
                                              mm.group(2).strip()))
            kind = "http-response-jq" if action.startswith("response") \
                else "http-request-jq"
            b.add("Body Rewrite", "%s %s '%s'"
                  % (kind, pattern, expr.replace("'", "\\u0027")))
    elif action == "reject-video":
        b.add("URL Rewrite", "%s _ reject" % pattern)
    elif action == "mock-response-body":
        # data-type=text data="..." status-code=200 header=...
        b.add("Map Local", fix_map_local_line("%s %s" % (pattern, rest)))
    elif action in ("response-body", "request-body"):
        # Qx: pattern response-body <regex> response-body <replacement>
        kind = "http-response" if action.startswith("response") \
            else "http-request"
        parts = re.split(r"\s+(?:response|request)-body\s+", rest,
                         maxsplit=1)
        if len(parts) == 2 and parts[0] and parts[1]:
            b.add("Body Rewrite", "%s %s %s %s"
                  % (kind, fix_pattern(pattern), parts[0], parts[1]))
        else:
            b.drop()
    elif action in ("script-response-body", "script-request-body",
                    "script-response-header", "script-request-header",
                    "script-analyze-echo-response", "echo-response",
                    "script-echo-response",
                    "request-body-script"):
        if action == "echo-response":
            # QX: echo-response <content-type> echo-response <file/URL>
            _em = re.search(r"echo-response\s+(\S+)", rest)
            _target = _em.group(1) if _em else ""
            if _target.startswith("http"):
                b.add("Map Local", "%s data-type=file data=%s "
                      "status-code=200" % (pattern, _target))
            elif _target:
                b.drop()  # local file cannot be hosted from here
            else:
                b.add("Map Local", map_local_line(pattern, "reject-dict"))
            return
        # echo-response scripts generate the response: they run on the
        # request side in Surge. QX script-request-* is request-side too
        # (the action does not start with "request").
        if "echo" in action or "request" in action:
            stype = "http-request"
        else:
            stype = "http-response"
        url = rest.split()[0] if rest else ""
        if url.startswith("http"):
            name = script_name(url, b)
            # QX: only script-analyze-echo-response waits for the body;
            # script-echo-response does not.
            body = "" if ("header" in action
                          or action == "script-echo-response") \
                else ", requires-body=true"
            b.add("Script", "%s = type=%s, pattern=%s, script-path=%s%s"
                  % (name, stype, fix_pattern(pattern), url, body))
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


def _dsl_args_list(args):
    """Parse a Loon DSL argument list: mixed strings/numbers/bools."""
    args = args.strip()
    if args.startswith("["):
        try:
            import json as _json
            return _json.loads(args)
        except Exception:
            pass
    parts, buf, depth, quote = [], "", 0, None
    for ch in args:
        if quote:
            buf += ch
            if ch == quote:
                quote = None
            continue
        if ch in "\"'`":
            quote = ch; buf += ch; continue
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(buf.strip()); buf = ""; continue
        buf += ch
    if buf.strip():
        parts.append(buf.strip())
    out = []
    for part in parts:
        if len(part) >= 2 and part[0] == part[-1] and part[0] in "\"'`":
            out.append(part[1:-1])
        elif part:
            out.append(part)
    return out


def convert_loon_dsl(line, b, arguments=None):
    m = LOON_DSL_RE.match(line.strip())
    if not m:
        b.drop()
        return
    direction, pattern, _flags, rest = m.groups()
    pattern = fix_pattern(pattern.replace("\\/", "/"))
    # Loon DSL allows multiple actions joined by | (rewrite_v2 Actions)
    _acts, _buf, _depth, _q = [], "", 0, None
    for _ch in rest:
        if _q:
            _buf += _ch
            if _ch == _q:
                _q = None
            continue
        if _ch in "\"'`":
            _q = _ch
        elif _ch in "([{":
            _depth += 1
        elif _ch in ")]}":
            _depth -= 1
        elif _ch == "|" and _depth == 0:
            _acts.append(_buf.strip()); _buf = ""; continue
        _buf += _ch
    if _buf.strip():
        _acts.append(_buf.strip())
    if len(_acts) > 1:
        for _a in _acts:
            convert_loon_dsl(
                "%s if ${url} ~= /%s/ then %s" % (direction, pattern, _a),
                b, arguments)
        return
    am = re.match(r"([\w\-\.]+)\s*(?:\((.*)\))?\s*(?:with\s+(.*))?$",
                  rest, re.S)
    if not am:
        b.drop()
        return
    action, args, with_clause = am.group(1), (am.group(2) or "").strip(), \
        am.group(3) or ""
    amap = {"reject_dict": "reject-dict", "reject_array": "reject-array",
            "reject_img": "reject-img", "reject": "reject"}
    # dotted kelee actions (audit 2026-12-09: 192 lines were dropped)
    if action in ("response.json.delete", "request.json.delete",
                  "response_body_json_del", "json_del"):
        paths = _dsl_args_list(args)
        if not paths:
            b.drop(); return
        def _jqpath(p):
            p = p[1:] if p.startswith(".") else p
            out = ""
            for seg in p.split("."):
                if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", seg):
                    out += "." + seg
                else:
                    out += '["%s"]' % seg.replace('"', '\\"')
            return out
        expr = "del(%s)" % ", ".join(_jqpath(p) for p in paths)
        kind = "http-response-jq" if direction == "response" \
            else "http-request-jq"
        b.add("Body Rewrite", "%s %s '%s'" % (kind, pattern, expr))
    elif action in ("response.json.jq", "request.json.jq",
                    "response_body_json_jq", "json_jq"):
        expr = args.strip()
        if len(expr) >= 2 and expr[0] == expr[-1] and expr[0] in "\"'`":
            expr = expr[1:-1]
        expr = expr.replace('\\"', '"').replace("'", "\\u0027")
        if not expr.strip():
            b.drop(); return
        kind = "http-response-jq" if direction == "response" \
            else "http-request-jq"
        b.add("Body Rewrite", "%s %s '%s'" % (kind, pattern, expr))
    elif action in ("response.json.replace", "request.json.replace"):
        mm = re.match(r'^"([^"]+)"\s*,\s*(.+)$', args, re.S)
        if not mm:
            b.drop(); return
        path = mm.group(1)
        _p = path[1:] if path.startswith(".") else path
        path = "".join(
            "." + seg if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", seg)
            else '["%s"]' % seg.replace('"', '\\"')
            for seg in _p.split("."))
        expr = "%s = %s" % (path, mm.group(2).strip())
        kind = "http-response-jq" if direction == "response" \
            else "http-request-jq"
        b.add("Body Rewrite", "%s %s '%s'"
              % (kind, pattern, expr.replace("'", "\\u0027")))
    elif action in ("response.header.set", "request.header.set",
                    "response.header.add", "request.header.add",
                    "response.header.del", "request.header.del",
                    "response.header.replace", "request.header.replace"):
        # Loon DSL header actions -> Surge [Header Rewrite]
        _vals = _dsl_args_list(args)
        _dir = "http-response" if direction == "response" else "http-request"
        _op = action.rsplit(".", 1)[1]
        if _op == "del" and _vals:
            for _h in _vals:
                b.add("Header Rewrite", "%s %s header-del %s"
                      % (_dir, pattern, _h))
        elif _op in ("set", "add", "replace") and len(_vals) >= 2:
            _act = "header-add" if _op == "add" else "header-replace"
            b.add("Header Rewrite", "%s %s %s %s %s"
                  % (_dir, pattern, _act, _vals[0], _vals[1]))
        else:
            b.drop()
    elif action in ("response.json.add", "request.json.add"):
        mm = re.match(r'^"([^"]+)"\s*,\s*(.+)$', args, re.S)
        if not mm:
            b.drop(); return
        _p = mm.group(1)[1:] if mm.group(1).startswith(".") else mm.group(1)
        _path = "".join(
            "." + seg if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", seg)
            else '["%s"]' % seg.replace('"', '\\"')
            for seg in _p.split("."))
        expr = "if %s == null then %s = %s end" % (
            _path, _path, mm.group(2).strip())
        kind = "http-response-jq" if direction == "response" \
            else "http-request-jq"
        b.add("Body Rewrite", "%s %s '%s'"
              % (kind, pattern, expr.replace("'", "\\u0027")))
    elif action in ("reject", "reject_dict", "reject_array", "reject_img",
                    "reject_video") and args.strip():
        # Loon DSL reject(status[, body]) / reject_dict(status) etc:
        # keep the status code via Map Local instead of plain reject.
        _vals = _dsl_args_list(args)
        _status = _vals[0] if _vals and str(_vals[0]).isdigit() else "200"
        if action == "reject" and len(_vals) > 1:
            _body = str(_vals[1])
            _b64 = base64.b64encode(_body.encode()).decode()
            b.add("Map Local", "%s data-type=base64 data=%s status-code=%s"
                  % (pattern, _b64, _status))
        elif action in ("reject_dict", "reject_array"):
            _body = "{}" if action == "reject_dict" else "[]"
            b.add("Map Local", '%s data-type=text data="%s" status-code=%s '
                  'header="Content-Type: application/json"'
                  % (pattern, _body, _status))
        elif action == "reject_img":
            b.add("Map Local", "%s data-type=tiny-gif status-code=%s"
                  % (pattern, _status))
        else:
            b.add("Map Local", '%s data-type=text data="" status-code=%s'
                  % (pattern, _status))
    elif action in ("response.body.mock", "request.body.mock",
                    "mock_file", "map",
                    "response.body.mock_file", "request.body.mock_file"):
        # Official: mock(content-type, body[, status[, is-base64]]);
        # kelee legacy: mock(body). mock_file(url[, status]).
        _vals = _dsl_args_list(args)
        if "mock_file" in action or action == "map":
            _url = str(_vals[0]) if _vals else ""
            _status = str(_vals[1]) if len(_vals) > 1 \
                and str(_vals[1]).isdigit() else "200"
            if _url.startswith("http"):
                b.add("Map Local", "%s data-type=file data=%s "
                      "status-code=%s" % (pattern, _url, _status))
            else:
                b.drop()
            return
        if len(_vals) >= 2 and re.fullmatch(
                r"[\w.+-]+/[\w.+-]+", str(_vals[0])):
            _ctype, _body = str(_vals[0]), str(_vals[1])
            _status = str(_vals[2]) if len(_vals) > 2 \
                and str(_vals[2]).isdigit() else "200"
            _is_b64 = len(_vals) > 3 and str(_vals[3]).lower() == "true"
            if _is_b64:
                b.add("Map Local", "%s data-type=base64 data=%s "
                      "status-code=%s" % (pattern, _body, _status))
            elif _body in ("{}", "[]", "") and _status == "200":
                add_rewrite_action(b, pattern,
                                   "reject-dict" if _body == "{}" else
                                   "reject-array" if _body == "[]" else
                                   "reject-200")
            else:
                _b64 = base64.b64encode(_body.encode()).decode()
                b.add("Map Local", "%s data-type=base64 data=%s "
                      'status-code=%s header="Content-Type: %s"'
                      % (pattern, _b64, _status, _ctype))
            return
        body = args.strip().strip("\"'")
        if body in ("{}", "[]", ""):
            add_rewrite_action(b, pattern,
                               "reject-dict" if body == "{}" else
                               "reject-array" if body == "[]" else
                               "reject-200")
        elif body.startswith("http"):
            b.add("Map Local", "%s data-type=file data=%s "
                  "status-code=200" % (pattern, body))
        else:
            b64 = base64.b64encode(body.encode()).decode()
            b.add("Map Local", "%s data-type=base64 data=%s "
                  "status-code=200" % (pattern, b64))
    elif action in ("response.body.replace", "request.body.replace"):
        mm = re.match(r'^"([^"]*)"\s*,\s*"([^"]*)"$', args, re.S)
        if not mm:
            b.drop(); return
        kind = "http-response" if direction == "response" else "http-request"
        b.add("Body Rewrite", "%s %s %s %s"
              % (kind, pattern, mm.group(1), mm.group(2)))
    elif action in amap:
        add_rewrite_action(b, pattern, amap[action])
    elif action == "script":
        # script("url") / script("url", {${A}, ${B}}) with enable=${x},
        # timeout=N, binary_body_mode=true, requires_body=true
        um = re.match(r'^"([^"]+)"\s*(?:,\s*\{(.*)\})?\s*$', args, re.S)
        if not um or not um.group(1).startswith("http"):
            b.drop(); return
        url = um.group(1)
        stype = "http-request" if direction == "request" else "http-response"
        parts = ["type=%s" % stype, "pattern=%s" % pattern,
                 "script-path=%s" % url]
        with_params = {}
        for kv in re.split(r",\s*(?=[\w\-]+\s*=)", with_clause):
            if "=" in kv:
                k, v = kv.split("=", 1)
                with_params[k.strip()] = v.strip()
        if with_params.get("requires_body", "true") != "false":
            parts.append("requires-body=true")
        if with_params.get("binary_body_mode") == "true":
            parts.append("binary-body-mode=true")
        if with_params.get("timeout"):
            parts.append("timeout=%s" % with_params["timeout"])
        enable = with_params.get("enable", "")
        em = re.fullmatch(r"\$\{([\w.]+)\}", enable)
        if em:
            parts.append("enable={{{%s}}}" % arg_name(em.group(1)))
        elif enable in ("true", "false"):
            parts.append("enable=%s" % enable)
        arg_names = re.findall(r"\$\{([\w.]+)\}", um.group(2) or "")
        if arg_names:
            parts.append("argument=" + "&".join(
                "%s={{{%s}}}" % (arg_name(a), arg_name(a))
                for a in arg_names))
        b.add("Script", "%s = %s" % (script_name(url, b), ", ".join(parts)))
    elif action in ("redirect",):
        # Official: redirect(status-code, url)
        _vals = _dsl_args_list(args)
        if len(_vals) >= 2 and str(_vals[0]) in ("301", "302", "307", "308"):
            _code = str(_vals[0])
            if _code not in ("302", "307"):
                _code = "302"  # Surge URL Rewrite supports 302/307 only
            add_rewrite_action(b, pattern, _code, str(_vals[1]))
        elif _vals:
            add_rewrite_action(b, pattern, "302", str(_vals[0]))
        else:
            b.drop()
    elif action in ("url.replace", "url_replace"):
        _vals = _dsl_args_list(args)
        if _vals:
            add_rewrite_action(b, pattern, "header", str(_vals[0]))
        else:
            b.drop()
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


def convert_loon_script(line, b, arguments=None):
    s = line.strip()
    # cron ${TaskCron} then script("url") / generic then script("url")
    m = re.match(r'^(cron|generic|network-changed)'
                 r'(?:\s+\$\{([\w.]+)\}|\s+"([^"]+)")?\s+then\s+'
                 r'script\("([^"]+)"(?:\s*,\s*(\{(.*)\}|"([^"]*)"))?\)'
                 r"(?:\s+with\s+(.*))?$", s)
    if m:
        kind, cron_arg, cron_expr, url = m.group(1), m.group(2), \
            m.group(3), m.group(4)
        argset, arg_str, with_clause = m.group(6), m.group(7), m.group(8)
        if not url.startswith("http"):
            b.drop(); return
        parts = []
        if kind == "cron":
            parts.append("type=cron")
            if cron_arg:
                parts.append('cronexp="{{{%s}}}"' % arg_name(cron_arg))
            elif cron_expr:
                parts.append('cronexp="%s"' % cron_expr.replace("?", "*"))
            else:
                parts.append('cronexp="0 0 * * *"')
        elif kind == "network-changed":
            parts.append("type=event")
            parts.append("event-name=network-changed")
        else:
            parts.append("type=generic")
        parts.append("script-path=%s" % url)
        arg_names = re.findall(r"\$\{([\w.]+)\}", argset or "")
        if arg_names:
            parts.append("argument=" + "&".join(
                "%s={{{%s}}}" % (arg_name(a), arg_name(a))
                for a in arg_names))
        elif arg_str:
            parts.append('argument="%s"' % arg_str.replace('"', "'"))
        for kv in re.split(r",\s*(?=[\w\-]+\s*=)", with_clause or ""):
            if "=" in kv:
                k, v = kv.split("=", 1)
                k, v = k.strip(), v.strip()
                em = re.fullmatch(r"\$\{([\w.]+)\}", v)
                if k == "enable" and em:
                    parts.append("enable={{{%s}}}" % arg_name(em.group(1)))
                elif k == "timeout" and v.isdigit():
                    parts.append("timeout=%s" % v)
        b.add("Script", "%s = %s" % (script_name(url, b), ", ".join(parts)))
        return
    if LOON_DSL_RE.match(s):
        convert_loon_dsl(s, b, arguments)
        return
    m = re.match(r'^cron\s+"([^"]+)"\s+(.*)$', s)
    if m:
        params = parse_params(m.group(2))
        url = params.get("script-path", "")
        if url.startswith("http"):
            parts = ["type=cron",
                     'cronexp="%s"' % m.group(1).replace("?", "*"),
                     "script-path=%s" % url]
            if params.get("argument"):
                parts.append("argument=%s" % params["argument"])
            if params.get("timeout"):
                parts.append("timeout=%s" % params["timeout"])
            b.add("Script", "%s = %s" % (script_name(url, b),
                                         ", ".join(parts)))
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
            parts = ["type=%s" % stype,
                     "pattern=%s" % fix_pattern(pattern),
                     "script-path=%s" % url]
            if params.get("requires-body", "true") != "false":
                parts.append("requires-body=true")
            for k in ("argument", "timeout", "enable", "binary-body-mode",
                      "max-size", "engine"):
                if params.get(k):
                    _v = params[k]
                    if k in ("enable", "binary-body-mode"):
                        _v = {"1": "true", "0": "false"}.get(_v, _v)
                    if k == "argument":
                        # Loon [{CountryCode},{LogLevel}] placeholders:
                        # Surge needs name={{{name}}} pairs.
                        _names = re.findall(r"\{([\w.]+)\}", _v)
                        if _names and "{{{" not in _v:
                            _v = "&".join(
                                "%s={{{%s}}}" % (arg_name(a), arg_name(a))
                                for a in _names)
                            for _a in _names:
                                if arguments is not None:
                                    arguments.setdefault(arg_name(_a), '""')
                    parts.append("%s=%s" % (k, _v))
            b.add("Script", "%s = %s" % (name, ", ".join(parts)))
        elif stype == "generic":
            parts = ["type=generic", "script-path=%s" % url]
            if params.get("argument"):
                parts.append("argument=%s" % params["argument"])
            b.add("Script", "%s = %s" % (name, ", ".join(parts)))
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
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
                v = v[1:-1]
            params[k.strip()] = v
    return params


def fix_script_line(line, b):
    """Normalize a Surge [Script] line; drop Loon-only params."""
    s = line.strip()
    if "=" not in s:
        b.drop()
        return
    name, rest = s.split("=", 1)
    rest = re.sub(r"\brequire-body=", "requires-body=", rest)
    _paths = re.findall(r"script-path=([^,]+)", rest)
    if len(_paths) > 1 and "pattern=" not in rest \
            and not _paths[0].strip().startswith(("http://", "https://")):
        rest = rest.replace("script-path=" + _paths[0],
                            "pattern=" + _paths[0].strip(), 1)
    params = parse_params(rest)
    if "type" not in params or "script-path" not in params:
        b.drop()
        return
    if "${" in params["script-path"]:
        b.drop()  # residual template placeholder, never resolves in Surge
        return
    keep = ["type", "pattern", "cronexp", "event-name", "script-path",
            "requires-body", "binary-body-mode", "timeout", "argument",
            "engine", "debug", "max-size", "wake-system", "enable",
            "allow-other-hosts", "script-update-interval", "ability"]
    parts = []
    for k in keep:
        if k in params:
            v = params[k]
            if k in ("requires-body", "binary-body-mode", "debug",
                     "wake-system", "enable", "allow-other-hosts"):
                v = {"1": "true", "0": "false"}.get(v, v)
            if k == "cronexp":
                v = v.replace("?", "*")
            if k == "pattern":
                v = fix_pattern(v)
            if k == "cronexp" and not v.startswith('"'):
                v = '"%s"' % v  # official form is quoted (contains spaces)
            if k == "argument" and (" " in v or "," in v) \
                    and not v.startswith(('"', "'")):
                v = '"%s"' % v.replace('"', "'")
            parts.append("%s=%s" % (k, v))
    b.add("Script", "%s = %s" % (name.strip(), ", ".join(parts)))


def fix_url_rewrite(line, b):
    s = line.strip()
    parts = s.split()
    if len(parts) < 3:
        b.drop()
        return
    pattern = fix_pattern(parts[0])
    replacement = parts[1].replace("\\/", "/")
    action = parts[2].lower()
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
        # upstream glue bug: cupid.51job*.comhostname
        h = re.sub(r"(\.(?:com|cn|net|org))hostname$", r"\1", h)
        if any(c in h for c in "()|"):
            _m = re.search(r"([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)", h)
            h = _m.group(1) if _m else ""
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
              "date", "version", "system", "requirement", "arguments",
              "arguments-desc"):
        if header.get(k):
            lines.append("#!%s=%s" % (k, str(header[k])
                                      .replace("\r\n", "\\n")
                                      .replace("\n", "\\n")))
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
                elif k in ("openurl", "open_url"):
                    header.setdefault("homepage", v)
                elif k == "system":
                    vals = [x.strip().lower() for x in v.split(",")]
                    vals = ["ios" if x == "ipados" else x for x in vals]
                    vals = [x for x in vals if x in ("ios", "mac", "tvos")]
                    # official #!system is single-value; truncating a
                    # multi-value list would disable the module elsewhere
                    if len(set(vals)) == 1:
                        header.setdefault(k, vals[0])
                elif k in ("name", "desc", "author", "homepage", "icon",
                           "date", "version", "category",
                           "arguments-desc", "requirement"):
                    header.setdefault(k, rename_placeholders(v))
                elif k == "arguments":
                    # quote-aware split: defaults like "CHN,HKG,TWN"
                    # must not fragment; dotted/Chinese names renamed
                    for part in val.split_top(v):
                        part = part.strip()
                        if ":" in part:
                            ak, av = part.split(":", 1)
                            if ak.strip():
                                arguments[arg_name(ak.strip())] = av.strip()
                        elif part:
                            arguments[arg_name(part)] = '""' 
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
        s = rename_placeholders(s)
        if section == "Rule":
            fixed = fix_rule(s, b, arguments)
            if fixed:
                b.add("Rule", fixed)
            else:
                b.drop()
        elif section == "Rewrite":
            if LOON_DSL_RE.match(s):
                convert_loon_dsl(s, b, arguments)
            else:
                convert_classic_rewrite(s, b)
        elif section == "URL Rewrite":
            fix_url_rewrite(s, b)
        elif section in ("Header Rewrite", "Body Rewrite", "Map Local",
                         "Panel", "Host", "General"):
            if section == "Map Local" and "data-type" not in s:
                b.drop()
            elif section == "Map Local":
                b.add(section, fix_map_local_line(s))
            elif section == "Header Rewrite":
                # legacy form without direction -> explicit http-request;
                # pattern repair for ^*.host / unknown escapes
                toks = s.split(None, 1)
                if toks and toks[0] not in ("http-request",
                                            "http-response"):
                    s = "http-request " + fix_pattern(toks[0]) + \
                        (" " + toks[1] if len(toks) > 1 else "")
                else:
                    parts = s.split(None, 2)
                    if len(parts) == 3:
                        s = "%s %s %s" % (parts[0],
                                          fix_pattern(parts[1]), parts[2])
                b.add(section, s)
            elif section == "Body Rewrite":
                parts = s.split(None, 2)
                if len(parts) == 3:
                    s = "%s %s %s" % (parts[0], fix_pattern(parts[1]),
                                      parts[2])
                b.add(section, s)
            elif section == "General":
                if re.match(r"^(dns-server|doh-server|doq-server|"
                            r"doh3-server|ipv6-vif|bypass-tun)\s*=", s):
                    b.drop()  # would override the user's DNS/network setup
                    continue
                # Loon real-ip is Surge always-real-ip
                s = re.sub(r"^real-ip\s*=", "always-real-ip =", s)
                # skip-proxy/tun-excluded-routes without %APPEND% would
                # override the user's profile list
                gm = re.match(r"^(skip-proxy|tun-excluded-routes|"
                              r"always-real-ip|force-http-engine-hosts)"
                              r"\s*=\s*(.*)$", s)
                if gm and "%APPEND%" not in gm.group(2) \
                        and "%INSERT%" not in gm.group(2):
                    s = "%s = %%APPEND%% %s" % (gm.group(1), gm.group(2))
                b.add(section, s)
            else:
                b.add(section, s)
        elif section == "Script":
            if c["format"] == "loon":
                convert_loon_script(s, b, arguments)
            else:
                fix_script_line(s, b)
        elif section == "MITM":
            if s.lower().startswith("hostname"):
                mitm_hosts.extend(fix_mitm_hosts(s.split("=", 1)[1]))
            # other MITM keys from foreign modules are dropped: a module
            # must not carry ca material etc. (validate.py hard-errors)
        elif section == "Argument":
            # Loon [Argument] name = type,default,... -> Surge argument
            m = re.match(r"([\w.]+)\s*=\s*(.+)$", s)
            if m:
                _parts = val.split_top(m.group(2))
                if len(_parts) < 2:
                    default = '""'  # name=input with no default
                else:
                    default = _parts[1].strip()
            if m:
                if "?" in default and re.fullmatch(
                        r"[\d*,/\-?A-Za-z]+(?: [\d*,/\-?A-Za-z]+){4,5}",
                        default.strip("\"'")):
                    default = default.replace("?", "*")
                arguments.setdefault(arg_name(m.group(1)), default)
        else:
            b.drop()
    if mitm_hosts:
        b.add("MITM", "hostname = %APPEND% " + ", ".join(
            dict.fromkeys(mitm_hosts)))
    if arguments:
        for _sec in list(b.sections):
            _rows = []
            for _line in b.sections[_sec]:
                for _orig, _new in list(_ARG_RENAME.items()):
                    _line = _line.replace("${%s}" % _orig,
                                          "{{{%s}}}" % _new)
                    _line = re.sub(r"(?<!\{)\{%s\}(?!\})"
                                   % re.escape(_orig),
                                   "{{{%s}}}" % _new, _line)
                for _name in arguments:
                    _line = _line.replace("${%s}" % _name,
                                          "{{{%s}}}" % _name)
                    _line = re.sub(r"(?<!\{)\{%s\}(?!\})"
                                   % re.escape(_name),
                                   "{{{%s}}}" % _name, _line)
                _rows.append(_line)
            b.sections[_sec] = _rows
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
                _k = k.strip().lower()
                if _k in ("openurl", "open_url"):
                    header.setdefault("homepage", v.strip())
                elif _k in ("name", "desc", "author",
                            "homepage", "icon", "date", "category",
                            "version"):
                    header.setdefault(_k, v.strip())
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
        if section in ("filter_local",):
            fixed = fix_rule(s, b, arguments)
            if fixed:
                b.add("Rule", fixed)
            else:
                b.drop()
            continue
        if section in ("filter_remote", "rewrite_remote", "server_local",
                       "dns", "server_remote", "task_remote"):
            b.drop()  # remote subscription URLs are not rules/rewrites
            continue
        if section == "task_local":
            # QX: <cron> <script-url> [tag=..] / event-* <script-url>
            _tm = re.match(
                r'^([\d*,/\-\s]+?)\s+(https?://\S+)(?:\s+.*)?$', s)
            _em = re.match(r'^(event-network|event-interaction)\s+'
                           r'(https?://\S+)', s)
            if _tm and len(_tm.group(1).split()) in (5, 6):
                b.add("Script", '%s = type=cron, cronexp="%s", '
                      "script-path=%s" % (script_name(_tm.group(2), b),
                                          _tm.group(1).strip(),
                                          _tm.group(2)))
            elif _em:
                b.add("Script", "%s = type=event, event-name=%s, "
                      "script-path=%s" % (
                          script_name(_em.group(2), b),
                          "network-changed" if _em.group(1)
                          == "event-network" else "notification",
                          _em.group(2)))
            else:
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
    # supplements (e.g. PinDuoDuo Titan bypass) survive source switches
    supp = conv.SUPPLEMENTS.get(c.get("supplement_key", ""))
    if supp:
        for rule in supp.get("rules", []):
            b.add("Rule", rule)
        for ml in supp.get("map_local", []):
            b.add("Map Local", ml)
    # --- argument wiring (audit 2026-12-09: 204 dead switches)
    body_text = "\n".join(
        line for rows in b.sections.values() for line in rows)
    used = set(re.findall(r"\{\{\{([^{}]+)\}\}\}", body_text))
    for _name in sorted(used):
        if _name not in arguments \
                and re.fullmatch(r"[A-Za-z0-9_]+", _name):
            # upstream used {{{name}}} without declaring it; declare
            # empty default so Surge substitutes (script falls back
            # to its own defaults) instead of leaving it literal
            arguments[_name] = '""'
    unused = [k for k in arguments if k not in used]
    scripts = b.sections.get("Script", [])
    enables = [k for k in unused if k.endswith("_enable")
               or k == "enable"]
    if scripts and len(enables) == 1 and len(unused) == 1:
        # single dead enable switch: wire it to every script
        key = enables[0]
        b.sections["Script"] = [
            line if ",enable=" in line or " enable=" in line
            else line + ",enable={{{%s}}}" % key
            for line in scripts]
        unused = []
    elif scripts and unused and c["format"] in ("loon", "qx"):
        # Loon/Qx scripts read $argument automatically upstream; in
        # Surge they need an explicit argument= to receive values.
        synth = "&".join("%s={{{%s}}}" % (k, k) for k in unused)
        wired = []
        for line in scripts:
            if "argument=" not in line:
                line = line + ",argument=" + synth
            wired.append(line)
        b.sections["Script"] = wired
        unused = []
    # remaining unused declarations are dead UI knobs: drop them
    for k in unused:
        arguments.pop(k, None)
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
    else:
        header.pop("arguments", None)
        header.pop("arguments-desc", None)
    # normalize stale kelee script paths everywhere, then drop
    # Script rows duplicating an earlier pattern+script-path
    for sec in list(b.sections):
        b.sections[sec] = [normalize_kelee(ln)
                           for ln in b.sections[sec]]
    if b.sections.get("Script"):
        keys, kept = set(), []
        for line in b.sections["Script"]:
            key = _script_key(line)
            if key and key in keys:
                continue
            if key:
                keys.add(key)
            kept.append(line)
        b.sections["Script"] = kept
        scripts = kept
    # duplicate script names: suffix later occurrences (Panel/Host
    # references keep pointing at the first, as before)
    if scripts:
        seen, deduped = {}, []
        for line in b.sections["Script"]:
            if "=" in line:
                nm, rest = line.split("=", 1)
                nm = nm.strip()
                seen[nm] = seen.get(nm, 0) + 1
                if seen[nm] > 1:
                    line = "%s_%d =%s" % (nm, seen[nm], rest)
            deduped.append(line)
        b.sections["Script"] = deduped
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


def convert_egern(text, c):
    """Egern native YAML module -> Surge module (egernapp.com docs).

    Only reached when the candidate body is YAML; nutrepo egernUrl
    entries pointing at Surge .sgmodule files keep the text path.
    Script API differs (ctx.env), so env is synthesized into
    argument= and the desc notes scripts may need adaptation.
    """
    try:
        import yaml
        data = yaml.safe_load(text)
    except ImportError:
        data = conv.parse_yaml(text)
    if not isinstance(data, dict) or not any(
            k in data for k in ("rules", "url_rewrites", "scriptings",
                                "mitm", "map_locals", "header_rewrites",
                                "body_rewrites")):
        raise ValueError("not an Egern YAML module")
    header, arguments, b = {}, {}, ModuleBuilder()
    header["name"] = str(data.get("name") or c["name"])
    if data.get("description") or data.get("desc"):
        header["desc"] = str(data.get("description") or data.get("desc"))
    for _k, _hk in (("author", "author"), ("homepage", "homepage"),
                    ("icon", "icon"), ("open_url", "homepage")):
        if data.get(_k):
            header.setdefault(_hk, str(data[_k]))
    _compat = data.get("compat_arguments") or {}
    if isinstance(_compat, dict):
        for _k, _v in _compat.items():
            arguments[arg_name(str(_k))] = (
                _v if isinstance(_v, str) else str(_v))
    _rule_map = {"domain": "DOMAIN", "domain_suffix": "DOMAIN-SUFFIX",
                 "domain_keyword": "DOMAIN-KEYWORD",
                 "domain_wildcard": "DOMAIN-WILDCARD",
                 "domain_regex": "URL-REGEX", "geoip": "GEOIP",
                 "ip_cidr": "IP-CIDR", "ip_cidr6": "IP-CIDR6",
                 "url_regex": "URL-REGEX", "asn": "IP-ASN",
                 "dest_port": "DEST-PORT", "protocol": "PROTOCOL",
                 "rule_set": "RULE-SET"}
    for _item in data.get("rules") or []:
        if not isinstance(_item, dict):
            continue
        for _k, _v in _item.items():
            if _k == "default":
                continue  # catch-all: module FINAL would shadow profile
            if _k not in _rule_map or not isinstance(_v, dict):
                if _k not in ("and", "or", "not"):
                    b.drop()
                continue
            _match = _v.get("match")
            _pol = str(_v.get("policy") or "DIRECT")
            if _match is None:
                b.drop(); continue
            _line = "%s,%s,%s" % (_rule_map[_k], _match, _pol)
            if _v.get("no_resolve"):
                _line += ",no-resolve"
            _fixed = fix_rule(_line, b, arguments)
            if _fixed:
                b.add("Rule", _fixed)
            else:
                b.drop()
    for _item in data.get("url_rewrites") or []:
        if not isinstance(_item, dict) or _item.get("disabled"):
            continue
        _match = str(_item.get("match") or "")
        _loc = str(_item.get("location") or "")
        _code = _item.get("status_code")
        if not _match:
            b.drop(); continue
        _rej = re.match(r"http://(reject(?:-\w+)?)/?$", _loc)
        if _rej:
            add_rewrite_action(b, _match, _rej.group(1))
        elif _loc:
            _act = str(_code) if str(_code) in ("302", "307") else "header"
            b.add("URL Rewrite", "%s %s %s" % (_match, _loc, _act))
        else:
            b.drop()
    for _item in data.get("header_rewrites") or []:
        if not isinstance(_item, dict):
            continue
        for _op in ("add", "replace", "delete"):
            _v = _item.get(_op)
            if not isinstance(_v, dict) or _v.get("disabled"):
                continue
            _dir = "http-response" if str(_v.get("type")) == "response" \
                else "http-request"
            if _op == "delete":
                b.add("Header Rewrite", "%s %s header-del %s"
                      % (_dir, _v.get("match"), _v.get("name")))
            else:
                # Egern add = replace-if-present, closer to header-replace
                _act = "header-replace" if _op == "add" else "header-replace"
                b.add("Header Rewrite", "%s %s %s %s %s"
                      % (_dir, _v.get("match"), _act, _v.get("name"),
                         _v.get("value", "")))
    for _item in data.get("body_rewrites") or []:
        if not isinstance(_item, dict):
            continue
        for _k, _kind in (("request_regex", "http-request"),
                          ("response_regex", "http-response"),
                          ("request_jq", "http-request-jq"),
                          ("response_jq", "http-response-jq")):
            _v = _item.get(_k)
            if not isinstance(_v, dict) or _v.get("disabled"):
                continue
            if _kind.endswith("-jq"):
                _expr = str(_v.get("filter") or "").replace(
                    "'", "\\u0027")
                b.add("Body Rewrite", "%s %s '%s'"
                      % (_kind, _v.get("match"), _expr))
            else:
                b.add("Body Rewrite", "%s %s %s %s"
                      % (_kind, _v.get("match"), _v.get("find"),
                         _v.get("replace", "")))
    for _item in data.get("map_locals") or []:
        if not isinstance(_item, dict) or _item.get("disabled"):
            continue
        _body = str(_item.get("body") or "")
        _status = _item.get("status_code") or 200
        if any(ch.isspace() or ch in '"\\' for ch in _body):
            _line = "%s data-type=base64 data=%s status-code=%s" % (
                _item.get("match"),
                base64.b64encode(_body.encode()).decode(), _status)
        else:
            _line = '%s data-type=text data="%s" status-code=%s' % (
                _item.get("match"), _body, _status)
        _hdrs = _item.get("headers") or {}
        if isinstance(_hdrs, dict) and _hdrs:
            _ht = "\n".join("%s: %s" % (k, v) for k, v in _hdrs.items())
            _line += ' header="%s"' % base64.b64encode(
                _ht.encode()).decode()
        b.add("Map Local", _line)
    for _item in data.get("scriptings") or []:
        if not isinstance(_item, dict) or _item.get("disabled"):
            continue
        _url = str(_item.get("script_url") or "")
        if not _url.startswith("http"):
            b.drop(); continue
        _name = re.sub(r"[^\w]+", "_", str(_item.get("name") or "script"))
        _parts = []
        _matched = False
        for _k in ("http_request", "http_response", "schedule",
                   "generic", "network"):
            _v = _item.get(_k)
            if not isinstance(_v, dict):
                continue
            _matched = True
            if _k in ("http_request", "http_response"):
                _parts.append("type=%s" % _k.replace("_", "-"))
                if _v.get("match"):
                    _parts.append("pattern=%s" % _v["match"])
                if _v.get("body_required"):
                    _parts.append("requires-body=true")
                if _v.get("binary_body"):
                    _parts.append("binary-body-mode=true")
                if _v.get("max_size"):
                    _parts.append("max-size=%s" % _v["max_size"])
            elif _k == "schedule":
                _parts.append("type=cron")
                _parts.append('cronexp="%s"'
                              % str(_v.get("cron") or "0 0 * * *"))
            elif _k == "network":
                _parts.append("type=event")
                _parts.append("event-name=network-changed")
            else:
                _parts.append("type=generic")
            if _v.get("timeout"):
                _parts.append("timeout=%s" % _v["timeout"])
            _env = _v.get("env") or _item.get("env") or {}
            if isinstance(_env, dict) and _env:
                _parts.append("argument=" + "&".join(
                    "%s=%s" % (k, v) for k, v in _env.items()))
            break
        if not _matched:
            b.drop(); continue
        _parts.append("script-path=%s" % _url)
        if _item.get("update_interval"):
            _parts.append("script-update-interval=%s"
                          % _item["update_interval"])
        b.add("Script", "%s = %s" % (_name, ", ".join(_parts)))
    _mitm = data.get("mitm") or {}
    _hosts = []
    if isinstance(_mitm, dict):
        _h = _mitm.get("hostnames") or _mitm.get("hostname") or []
        if isinstance(_h, dict):
            _hosts = list(_h.get("includes") or []) + [
                "-" + str(x) for x in (_h.get("excludes") or [])]
        elif isinstance(_h, list):
            _hosts = [str(x) for x in _h]
    if _hosts:
        b.add("MITM", "hostname = %APPEND% " + ", ".join(
            fix_mitm_hosts(", ".join(_hosts))))
    if b.sections.get("Script"):
        header["desc"] = (header.get("desc") or header["name"]) + \
            "（由 Egern 模块转换，脚本 API 不同可能需适配）"
    return header, arguments, b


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
    elif c["format"] == "egern" and re.search(
            r"^(rules|url_rewrites|scriptings|mitm|map_locals):",
            text, re.M):
        header, arguments, b = convert_egern(text, c)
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


# ------------------------------------------------------------- fusion
# Zoe 2026-12-13: every module fuses ALL same-kind candidates, but only
# verified incremental lines are merged ("优化: 不要好的坏的都写进去"):
# each donor line must pass validate.py syntax checks, must not duplicate
# or be covered by a wider existing rule, and must not conflict with the
# skeleton (highest score, or the hand-maintained module). Stale donors
# (>2y, skeleton newer) contribute [Rule] lines only -- old scripts and
# rewrites are the ones that break apps. #!desc credits only sources
# whose lines actually merged.

FUSION_SECTIONS = ["Rule", "URL Rewrite", "Header Rewrite",
                   "Body Rewrite", "Map Local", "Script", "Panel",
                   "Host", "General", "MITM"]


def parse_module_text(text):
    header, sections, section = {}, {}, None
    for raw in text.splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("#!") and "=" in s and section is None:
            k, v = s[2:].split("=", 1)
            header.setdefault(k.strip().lower(), v.strip())
            continue
        if s.startswith(("#", ";", "//")):
            continue
        if s.startswith("[") and s.endswith("]"):
            section = s[1:-1].strip()
            sections.setdefault(section, [])
            continue
        if section:
            sections[section].append(s)
    return header, sections


def _header_arguments(header):
    args = {}
    for part in val.split_top(header.get("arguments", "")):
        part = part.strip()
        if ":" in part:
            k, v = part.split(":", 1)
            if k.strip():
                args[k.strip()] = v.strip()
    return args


def _line_valid(section, line, arguments, script_types):
    val.ERRORS.clear()
    val.WARNINGS.clear()
    p = "<fusion>"
    try:
        if section == "Rule":
            val.check_rule(p, 1, line, arguments)
        elif section == "URL Rewrite":
            val.check_url_rewrite(p, 1, line)
        elif section == "Map Local":
            val.check_map_local(p, 1, line)
        elif section == "Header Rewrite":
            val.check_header_rewrite(p, 1, line)
        elif section == "Body Rewrite":
            val.check_body_rewrite(p, 1, line, arguments, True)
        elif section == "Script":
            val.check_script(p, 1, line, arguments)
            m = re.search(r"script-path=([^,\s]+)", line)
            if m and not m.group(1).strip("\"'").startswith("https://"):
                return False  # only https scripts merge
        elif section == "Panel":
            val.check_panel(p, 1, line, script_types)
        elif section == "Host":
            val.check_host(p, 1, line, script_types)
        elif section == "General":
            val.check_general(p, 1, line, set())
        elif section == "MITM":
            val.check_mitm(p, 1, line)
        else:
            return False
    except Exception:
        return False
    return not val.ERRORS


def _rule_key_policy(line):
    parts = [x.strip() for x in val.split_top(line)]
    if len(parts) < 3:
        return None
    flags = {"no-resolve", "pre-matching", "extended-matching",
             "dns-failed", "include-children", "requires-resolve"}
    rest = [x for x in parts[1:]
            if x not in flags and "=" not in x.split("{{{")[0][:0]]
    # policy = last non-flag, non-kv token
    cand = parts[1:]
    while cand and (cand[-1] in flags
                    or re.fullmatch(r"[a-z][a-z0-9-]*=.*", cand[-1])
                    and not cand[-1].startswith("{{{")):
        cand.pop()
    if len(cand) < 2:
        return None
    return parts[0], ",".join(cand[:-1]).lower(), cand[-1]


def _domain_covers(big_type, big_val, small_type, small_val):
    """True if rule (big) matches everything (small) matches (domain
    family only; other types need exact equality, handled by caller)."""
    if big_type == "DOMAIN-SUFFIX" and small_type in (
            "DOMAIN", "DOMAIN-SUFFIX"):
        return small_val == big_val or small_val.endswith("." + big_val)
    if big_type == "DOMAIN-KEYWORD" and small_type in (
            "DOMAIN", "DOMAIN-SUFFIX", "DOMAIN-KEYWORD"):
        return big_val in small_val
    return False


class _FusionState:
    def __init__(self, sections):
        self.sections = {s: [normalize_kelee(ln) for ln in rows]
                         for s, rows in sections.items()}
        # skeleton may itself carry both spellings of one script
        # (old+new kelee path); keep the first per pattern+script-path
        if self.sections.get("Script"):
            keys, kept = set(), []
            for ln in self.sections["Script"]:
                key = _script_key(ln)
                if key and key in keys:
                    continue
                if key:
                    keys.add(key)
                kept.append(ln)
            self.sections["Script"] = kept
        self.seen = {(s, ln) for s, rows in self.sections.items()
                     for ln in rows}
        self.rules = []          # (type, value, policy)
        for ln in self.sections.get("Rule", []):
            kp = _rule_key_policy(ln)
            if kp:
                self.rules.append(kp)
        self.patterns = {}       # section -> {pattern: line}
        for sec in ("URL Rewrite", "Map Local", "Header Rewrite",
                    "Body Rewrite"):
            self.patterns[sec] = {}
            for ln in self.sections.get(sec, []):
                self.patterns[sec].setdefault(self._pattern(sec, ln), ln)
        self.script_names = set()
        self.script_types = {}
        self.script_keys = {_script_key(ln) for ln in
                            self.sections.get("Script", [])}
        self.script_keys.discard(None)
        for ln in self.sections.get("Script", []):
            if "=" in ln:
                nm = ln.split("=", 1)[0].strip()
                self.script_names.add(nm)
                m = re.search(r"type=([\w-]+)", ln)
                self.script_types[nm] = m.group(1) if m else "generic"
        self.keyed = {}          # Panel/Host/General/MITM key -> line
        for sec in ("Panel", "Host", "General", "MITM"):
            for ln in self.sections.get(sec, []):
                if "=" in ln:
                    self.keyed[(sec, ln.split("=", 1)[0].strip().lower())] = ln
        self.mitm_hosts = []
        for ln in self.sections.get("MITM", []):
            if ln.lower().startswith("hostname") and "=" in ln:
                self.mitm_hosts.extend(fix_mitm_hosts(ln.split("=", 1)[1]))

    @staticmethod
    def _pattern(sec, line):
        toks = line.split()
        if sec in ("Header Rewrite", "Body Rewrite") and toks and \
                toks[0] in ("http-request", "http-response",
                            "http-request-jq", "http-response-jq"):
            return " ".join(toks[:2])
        return toks[0] if toks else line

    def try_add(self, section, line):
        """Returns 'merged' | 'duplicate' | 'conflict'."""
        line = normalize_kelee(line)
        if (section, line) in self.seen:
            return "duplicate"
        if section == "Rule":
            kp = _rule_key_policy(line)
            if not kp:
                return "conflict"
            rtype, value, policy = kp
            for et, ev, ep in self.rules:
                if et == rtype and ev == value:
                    return "duplicate" if ep == policy else "conflict"
                if _domain_covers(et, ev, rtype, value):
                    return "duplicate" if ep == policy else "conflict"
                if _domain_covers(rtype, value, et, ev) and ep != policy:
                    # wider donor rule after a narrower skeleton rule:
                    # skeleton wins for its slice, donor would silently
                    # change the rest -- treat as conflict, do not merge
                    return "conflict"
            self.rules.append(kp)
        elif section in self.patterns:
            pat = self._pattern(section, line)
            if pat in self.patterns[section]:
                return "conflict"
            self.patterns[section][pat] = line
        elif section == "Script":
            nm = line.split("=", 1)[0].strip() if "=" in line else ""
            if not nm or nm in self.script_names:
                return "conflict"
            key = _script_key(line)
            if key and key in self.script_keys:
                return "duplicate"
            if key:
                self.script_keys.add(key)
            self.script_names.add(nm)
            m = re.search(r"type=([\w-]+)", line)
            self.script_types[nm] = m.group(1) if m else "generic"
        elif section == "MITM":
            if line.lower().startswith("hostname") and "=" in line:
                new = [h for h in fix_mitm_hosts(line.split("=", 1)[1])
                       if h not in self.mitm_hosts
                       and not any(h == e or h.endswith("." + e[2:])
                                   for e in self.mitm_hosts
                                   if e.startswith("*."))
                       ]
                if not new:
                    return "duplicate"
                self.mitm_hosts.extend(new)
                rows = [r for r in self.sections.get("MITM", [])
                        if not r.lower().startswith("hostname")]
                rows.append("hostname = %APPEND% "
                            + ", ".join(dict.fromkeys(self.mitm_hosts)))
                self.sections["MITM"] = rows
                self.seen = {(s, ln) for s, rs in self.sections.items()
                             for ln in rs}
                return "merged"
            key = (section, line.split("=", 1)[0].strip().lower())
            if key in self.keyed:
                return "conflict"
            self.keyed[key] = line
        elif section in ("Panel", "Host", "General"):
            if "=" not in line:
                return "conflict"
            key = (section, line.split("=", 1)[0].strip().lower())
            if key in self.keyed:
                return "conflict"
            self.keyed[key] = line
        else:
            return "conflict"
        self.sections.setdefault(section, []).append(line)
        self.seen.add((section, line))
        return "merged"


def _source_label(c):
    author = (c.get("author") or "").strip()
    return "%s（%s）" % (c["site"], author) if author else c["site"]


# Manual modules where donor [MITM]/[Map Local] must never fuse in
# (certificate-pinned main API domains). Currently empty: HongGuo
# moved to NO_FUSION verbatim publishing 2026-12-16.
NO_MITM_FUSION = set()

# Manual modules published verbatim as the upstream original (Zoe
# 2026-12-16: HongGuo = native Surge module by 许舟 via son.zhiaon.top,
# most complete version, no fusion/conversion/editing). Daily sync
# must never fuse donor lines into these files.
NO_FUSION = {"modules/HongGuoDuanJu.sgmodule",
             "modules/huangdou.sgmodule",
             "modules/haijiao.sgmodule"}

# Semi-sync (Zoe 2026-12-16: 同步的时候跟随他这个半半同步): NO_FUSION
# modules listed here follow ONE upstream original verbatim -- daily
# sync pulls the upstream file and, if it changed and validates,
# replaces the local copy byte-for-byte. No fusion, no conversion,
# no editing. Fetch/validation failure keeps the existing file.
UPSTREAM_FOLLOW = {
    "modules/HongGuoDuanJu.sgmodule":
        "https://son.zhiaon.top/m/hongguo.sgmodule",
    # Zoe 2026-12-22: 黄豆只用 huangdouduanju.pages.dev 新源，
    # 删 BOBO 版，其他来源黄豆不融回（manual kind 只作 donor，
    # NO_FUSION 不融合）。
    "modules/huangdou.sgmodule":
        "https://huangdouduanju.pages.dev/modules/huangdou.sgmodule",
    # Zoe 2026-12-22: 海角只用 haijiaovip.pages.dev 新源，删旧海角。
    "modules/haijiao.sgmodule":
        "https://haijiaovip.pages.dev/modules/haijiao.sgmodule",
    # Zoe 2026-12-22: Siri 大模型加进融合，骨架跟随作者上游
    # SirilLM/siri-llm（v1.7.0），同类 donor 只融验证增量。
    "modules/siri-llm.sgmodule":
        "https://raw.githubusercontent.com/SirilLM/siri-llm/main/"
        "Siri.LLM.sgmodule",
}

# UPSTREAM_FOLLOW modules that still FUSE same-kind donors into the
# followed skeleton (unlike NO_FUSION verbatim semi-sync): daily sync
# pulls the author upstream as skeleton, then merges only verified,
# non-conflicting incremental lines from other candidates and credits
# actual contributors in #!desc.
FOLLOW_FUSE = {"modules/siri-llm.sgmodule"}
FOLLOW_FUSE_LABEL = {
    "modules/siri-llm.sgmodule": "SirilLM/siri-llm（baby）",
}

# Native-format originals of NO_FUSION manual modules, followed
# verbatim from the same single upstream (Zoe 2026-12-22 黄豆）.
# rel path -> (format, upstream url). Published through
# normalize_original (QX section headers stripped) and exempted
# from the format-directory cleanup; fetch failure keeps the
# existing file.
FORMAT_FOLLOW = {
    "qx/huangdou.conf":
        ("qx", "https://huangdouduanju.pages.dev/huangdou.snippet"),
    "loon/huangdou.lpx":
        ("loon", "https://huangdouduanju.pages.dev/modules/huangdou.lpx"),
    "qx/haijiao.conf":
        ("qx", "https://haijiaovip.pages.dev/haijiao.snippet"),
    "loon/haijiao.lpx":
        ("loon", "https://haijiaovip.pages.dev/modules/haijiao.lpx"),
    # Siri 大模型各格式作者原版（Zoe 2026-12-22 融合接入）
    "qx/siri-llm.conf":
        ("qx", "https://raw.githubusercontent.com/SirilLM/siri-llm/"
               "main/Siri.LLM.quanx.conf"),
    "loon/siri-llm.lpx":
        ("loon", "https://raw.githubusercontent.com/SirilLM/siri-llm/"
                 "main/Siri.LLM.lpx"),
    "stash/siri-llm.stoverride":
        ("stash", "https://raw.githubusercontent.com/SirilLM/siri-llm/"
                  "main/Siri.LLM.stoverride"),
    "shadowrocket/siri-llm.module":
        ("shadowrocket",
         "https://raw.githubusercontent.com/SirilLM/siri-llm/main/"
         "Siri.LLM.shadowrocket.sgmodule"),
}


def follow_format_originals(keep_originals, fetch_fn=None):
    """Refresh FORMAT_FOLLOW files; register them in keep_originals
    so the format-directory cleanup never deletes them."""
    fetch_fn = fetch_fn or fetch
    for rel, (fmt, url) in FORMAT_FOLLOW.items():
        try:
            raw = fetch_fn(url)
            if "<html" in raw[:500].lower():
                raise ValueError("not a module file")
            if fmt == "qx":
                # QX remote rewrite: bare rule lines + hostname line,
                # no #!name header (official format)
                ok = bool(re.search(r"(?m)^hostname\s*=", raw))
            elif fmt == "stash":
                ok = bool(re.search(r"(?m)^name\s*:", raw))
            else:
                ok = bool(re.search(r"(?m)^#!name\s*=", raw))
            if not ok:
                raise ValueError("not a module file")
            text = normalize_original(fmt, raw)
            if not text.endswith("\n"):
                text += "\n"
            os.makedirs(os.path.dirname(rel), exist_ok=True)
            with open(rel, "w", encoding="utf-8") as fh:
                fh.write(text)
            print("format follow %s <- %s: updated" % (rel, url))
        except Exception as exc:
            print("WARNING format follow %s failed (%s); keeping "
                  "existing file" % (rel, exc), file=sys.stderr)
        if os.path.exists(rel):
            keep_originals.add(rel)


# Surge parameter names are letters/numbers/underscores only
# (profile/module.html); a verbatim upstream using Chinese names
# (黄豆 2026-12-22: 日志级别/解析站Token/解析站地址) is never
# substituted by Surge and fails the workflow validate step, which
# has no exemption. Rename such arguments consistently -- the
# #!arguments declaration, the #!arguments-desc key (keeping the
# original label in the description) and every {{{name}}}
# placeholder -- preferring the key the script itself reads.
ARGUMENT_NAME_ALIASES = {"日志级别": "logLevel",
                         "解析站Token": "parseToken",
                         "解析站地址": "parseBase"}


def normalize_argument_names(text):
    """Rename non-ASCII #!arguments names to Surge-legal ones."""
    m = re.search(r"(?m)^#!arguments\s*=(.*)$", text)
    if not m:
        return text
    names = []
    for part in val.split_top(m.group(1)):
        if ":" in part:
            names.append(part.split(":", 1)[0].strip())
    taken = {n for n in names
             if re.fullmatch(r"[A-Za-z0-9_]+", n)}
    mapping = {}
    for i, name in enumerate(names, 1):
        if re.fullmatch(r"[A-Za-z0-9_]+", name):
            continue
        cand = ARGUMENT_NAME_ALIASES.get(name) or \
            re.sub(r"[^A-Za-z0-9_]", "", name)
        if not cand or cand[0].isdigit():
            cand = "arg_%d" % i
        base, n = cand, 2
        while cand in taken:
            cand = "%s_%d" % (base, n)
            n += 1
        taken.add(cand)
        mapping[name] = cand
    if not mapping:
        return text
    for old, new in mapping.items():
        text = text.replace("{{{%s}}}" % old, "{{{%s}}}" % new)
    lines = []
    for line in text.split("\n"):
        hm = re.match(r"^(#!arguments(-desc)?\s*=)(.*)$", line)
        if hm:
            body = hm.group(3)
            for old, new in mapping.items():
                if hm.group(2):
                    body = re.sub(
                        r"(^|[,;；]\s*)" + re.escape(old) + r"\s*:\s*",
                        r"\g<1>" + new + ": " + old + "：", body)
                else:
                    body = re.sub(
                        r"(^|[,;；]\s*)" + re.escape(old) + r"(\s*:)",
                        r"\g<1>" + new + r"\g<2>", body)
            line = hm.group(1) + body
        lines.append(line)
    return "\n".join(lines)


def follow_upstream(path, url, fetch_fn=None):
    """Pull one upstream original for verbatim semi-sync.

    Returns (status, text): ("unchanged", None) when upstream matches
    the current file, ("updated", text) when upstream changed and is
    a valid sgmodule, ("kept", None) on fetch/validation failure
    (existing file must be left untouched)."""
    fetch_fn = fetch_fn or fetch
    try:
        text = fetch_fn(url)
    except Exception as exc:
        print("WARNING upstream follow %s: fetch failed (%s); "
              "keeping existing file" % (path, exc), file=sys.stderr)
        return "kept", None
    if not re.search(r"^#!name\s*=.+", text, re.M) \
            or "<html" in text[:500].lower():
        print("WARNING upstream follow %s: upstream is not a "
              "sgmodule; keeping existing file" % path,
              file=sys.stderr)
        return "kept", None
    # Verbatim upstream may use non-ASCII argument names (黄豆
    # 2026-12-22); rename them to Surge-legal names instead of
    # exempting the validator complaints here, because the
    # workflow validate step has no exemption and one such file
    # blocks the whole daily publish (run #43, 2026-12-22).
    text = normalize_argument_names(text)
    errors = validate_text(text)
    if errors:
        print("WARNING upstream follow %s: upstream failed "
              "validation (%s); keeping existing file"
              % (path, errors[0]), file=sys.stderr)
        return "kept", None
    try:
        with open(path, encoding="utf-8") as fh:
            current = fh.read()
    except OSError:
        current = None
    if current == text:
        return "unchanged", None
    return "updated", text


def fuse_modules(skeleton_text, skeleton_label, donors,
                 banned_sections=(), credit_skeleton=False):
    """donors: [(candidate_dict, converted_text)] best-first.
    Returns (text, stats) where stats counts merged/invalid/duplicate/
    conflict lines and lists sources that actually contributed.
    banned_sections: donor sections never merged (see NO_MITM_FUSION)."""
    header, sections = parse_module_text(skeleton_text)
    arguments = _header_arguments(header)
    state = _FusionState(sections)
    stats = {"merged": 0, "invalid": 0, "duplicate": 0, "conflict": 0,
             "stale_skipped": 0, "sources": [skeleton_label],
             "per_source": {}, "extras": {}}
    skeleton_date = parse_date(header.get("date"))
    for donor in donors:
        cand_c, text = donor[0], donor[1]
        donor_extras = donor[2] if len(donor) > 2 else {}
        d_header, d_sections = parse_module_text(text)
        d_args = _header_arguments(d_header)
        # donor arguments the skeleton lacks: adopt defaults so merged
        # {{{arg}}} lines substitute; existing names keep skeleton value
        merged_args = dict(arguments)
        for k, v in d_args.items():
            merged_args.setdefault(k, v)
        donor_date = parse_date(cand_c.get("updated")) \
            or parse_date(d_header.get("date"))
        stale = bool(donor_date and skeleton_date
                     and (skeleton_date - donor_date).days > 730)
        label = _source_label(cand_c)
        got = 0
        for section in FUSION_SECTIONS:
            if section in banned_sections:
                continue
            for line in d_sections.get(section, []):
                if stale and section != "Rule":
                    stats["stale_skipped"] += 1
                    continue
                if not _line_valid(section, line, merged_args,
                                   state.script_types):
                    stats["invalid"] += 1
                    continue
                outcome = state.try_add(section, line)
                stats[outcome] += 1
                if outcome == "merged":
                    got += 1
                    if section == "Script":
                        # carry donor local script files the merged
                        # line references, or the module would point
                        # at a missing scripts/ file
                        for path in local_script_dependencies(line):
                            if path in donor_extras:
                                stats["extras"].setdefault(
                                    path, donor_extras[path])
        if got:
            arguments = merged_args
            if label not in stats["sources"]:
                stats["sources"].append(label)
            stats["per_source"][label] = got
    # write back arguments (only ones actually used, plus skeleton's)
    body = "\n".join(ln for rows in state.sections.values() for ln in rows)
    used = set(re.findall(r"\{\{\{([^{}]+)\}\}\}", body))
    final_args = {k: v for k, v in arguments.items() if k in used}
    if final_args:
        parts = []
        for k, v in final_args.items():
            v = str(v).strip() or '""'
            if "," in v and not (v.startswith('"') and v.endswith('"')):
                v = '"%s"' % v
            parts.append("%s:%s" % (k, v))
        header["arguments"] = ", ".join(parts)
    else:
        header.pop("arguments", None)
        header.pop("arguments-desc", None)
    # desc credit: strip any previous fusion credit (idempotent reruns)
    old_credit = re.search(r"融合来源：([^。]*)。?\s*$",
                           header.get("desc", ""))
    desc = re.sub(r"\s*融合来源：[^。]*。?\s*$", "",
                  header.get("desc", "")).strip()
    if len(stats["sources"]) == 1 and old_credit:
        # rerun over an already-fused file: nothing new merged, but the
        # earlier contributors' credit must not disappear
        stats["sources"] = [s for s in old_credit.group(1).split("、")
                            if s]
    if len(stats["sources"]) > 1 or credit_skeleton:
        credit = "融合来源：" + "、".join(stats["sources"]) + "。"
        desc = (desc + " " + credit).strip() if desc else credit
    if desc:
        header["desc"] = desc
    b = ModuleBuilder()
    b.sections = {s: rows for s, rows in state.sections.items() if rows}
    return render(header, b), stats


# ------------------------------------------------------------------ main

CK_RE = re.compile(r"(cookie|token)\s*(获取|提取)|获取\s*(cookie|token)",
                   re.I)


def filtered_module(name, kind, desc, excluded, excluded_kinds):
    """Apply the same exclusion policy to catalog and restored modules."""
    return (name in excluded or kind in excluded_kinds
            or kind_key(name) in excluded_kinds
            or bool(CK_RE.search(name + " " + desc)))


def local_script_dependencies(text):
    """Find script-path references served by this repo (including its old name)."""
    prefixes = (conv.REPO_RAW,
                "https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/")
    paths = set()
    for value in re.findall(
            r'''\bscript-path\s*=\s*("[^"]*"|'[^']*'|[^,\s]+)''', text):
        value = value.strip("\"'")
        for prefix in prefixes:
            if value.startswith(prefix):
                value = value[len(prefix):]
                break
        else:
            if urllib.parse.urlsplit(value).scheme or value.startswith("//"):
                continue
        path = urllib.parse.unquote(urllib.parse.urlsplit(value).path)
        if path.startswith("scripts/"):
            # Never let a malformed reference escape the dependency directory.
            if any(part in ("", ".", "..") for part in path.split("/")):
                raise ValueError("invalid local script reference: %s" % value)
            paths.add(path)
    return paths


def final_script_dependencies(winners, manual, extras, overrides=None):
    """Check the final module set before writing or removing any outputs."""
    modules = {w["output"]: w["result"] for w in winners}
    for path in manual:
        if overrides and path in overrides:
            modules[path] = overrides[path]
            continue
        with open(path, encoding="utf-8") as fh:
            modules[path] = fh.read()
    dependencies = set()
    for module, text in modules.items():
        for path in local_script_dependencies(text):
            if path not in extras and not os.path.isfile(path):
                raise ValueError("%s references missing local script: %s"
                                 % (module, path))
            dependencies.add(path)
    return dependencies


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
    if cov == 0:
        return c, None, "no functional content after conversion (MITM-only)"
    c = dict(c)
    c["coverage"] = cov
    c["dropped_ratio"] = round(ratio, 3)
    c["score"] = round(score(c, cov, ratio), 2)
    return c, (result, extras, text), None


def main():
    manual = conv.load_manual()
    excluded = conv.load_excluded()
    excluded_kinds = {kind_key(e) for e in excluded}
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

    # pre-filter: excluded, cookie-capture (covered by the
    # hand-maintained Wool-Cookies/JD/Netease capture modules).
    # Manual kinds stay in the pool as fusion donors only; they never
    # become winners (the hand-maintained file is the skeleton).
    pool = []
    for c in candidates:
        if filtered_module(
                c["name"], c["kind"], c.get("desc", ""),
                excluded, excluded_kinds):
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
        if kind in manual_kinds:
            continue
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
        # Fuse every other eligible same-kind candidate into the
        # skeleton; only verified incremental lines merge.
        donors = [(c, p[0], p[1]) for c, p in eligible if c is not win_c]
        fused, fstats = fuse_modules(result, _source_label(win_c), donors)
        if validate_text(fused):
            fused, fstats = result, {"merged": 0, "invalid": 0,
                "duplicate": 0, "conflict": 0, "stale_skipped": 0,
                "sources": [_source_label(win_c)], "per_source": {},
                "extras": {}}
        result = fused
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
        win_c["fused_sources"] = fstats["sources"]
        win_c["fusion"] = {k: fstats[k] for k in
                           ("merged", "invalid", "duplicate", "conflict",
                            "stale_skipped", "per_source")}
        win_c["result"] = result
        extras = dict(extras)
        extras.update(fstats.get("extras", {}))
        win_c["extras"] = extras
        winners.append(win_c)
        losers = [brief(c) for c, _ in entries if c is not win_c]
        dedupe[kind] = {
            "output": win_c["output"],
            "winner": brief(win_c),
            "reason": ("skeleton coverage %d, score %.2f; fused +%d "
                       "verified line(s) from %s; dropped invalid=%d "
                       "duplicate=%d conflict=%d stale=%d; %d candidate(s) "
                       "across %d source(s)"
                       % (win_c["coverage"], win_c["score"],
                          fstats["merged"], "、".join(fstats["sources"]),
                          fstats["invalid"], fstats["duplicate"],
                          fstats["conflict"], fstats["stale_skipped"],
                          len(entries),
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
                or prev.get("output") in manual \
                or prev.get("kind") in manual_kinds \
                or filtered_module(prev["name"], prev["kind"],
                                   prev.get("desc", ""),
                                   excluded, excluded_kinds):
            continue
        try:
            with open(prev["output"], encoding="utf-8") as fh:
                content = fh.read()
        except OSError:
            continue
        metadata = " ".join(re.findall(r"^#!(?:name|desc)=(.*)$",
                                       content, re.M))
        if CK_RE.search(metadata) or validate_text(content):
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

    # Fuse same-kind upstream candidates into hand-maintained modules:
    # manual file is the skeleton and is never overwritten by upstream
    # content; only verified, non-conflicting incremental lines merge.
    manual_fused = {}
    manual_extras = {}
    manual_by_kind = {}
    for path in manual:
        try:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        except OSError:
            continue
        m = re.search(r"^#!name=(.+)$", text, re.M)
        if m:
            manual_by_kind.setdefault(kind_key(m.group(1).strip()),
                                      (path, text))
    for kind, (path, text) in manual_by_kind.items():
        if path in UPSTREAM_FOLLOW and path not in FOLLOW_FUSE:
            # Semi-sync: follow the single upstream original verbatim.
            url = UPSTREAM_FOLLOW[path]
            status, followed = follow_upstream(path, url)
            if status == "updated":
                manual_fused[path] = followed
            print("manual upstream follow %s <- %s: %s"
                  % (path, url, status))
            dedupe[kind] = {
                "output": path,
                "winner": {"site": "上游跟随", "name": kind,
                           "url": url, "manual": True},
                "reason": ("verbatim semi-sync from upstream (%s); "
                           "no fusion/conversion" % status),
                "losers": [brief(c)
                           for c, _ in results.get(kind, [])]}
            continue
        if path in FOLLOW_FUSE:
            # Follow author upstream as skeleton, then fuse donors.
            url = UPSTREAM_FOLLOW[path]
            status, followed = follow_upstream(path, url)
            skeleton = followed if status == "updated" else text
            label = FOLLOW_FUSE_LABEL.get(path, "上游跟随")
            entries = results.get(kind, [])
            donors = sorted([(c, p[0], p[1]) for c, p in entries
                             if p is not None],
                            key=lambda e: e[0]["score"], reverse=True)
            fused, fstats = fuse_modules(skeleton, label, donors,
                                         credit_skeleton=True)
            if validate_text(fused):
                print("WARNING follow-fuse %s invalid; keeping "
                      "existing file" % path, file=sys.stderr)
                continue
            manual_fused[path] = fused
            manual_extras.update(fstats.get("extras", {}))
            dedupe[kind] = {
                "output": path,
                "winner": {"site": label, "name": kind, "url": url,
                           "manual": True},
                "reason": ("upstream-follow skeleton (%s) fused +%d "
                           "verified line(s) from %s; dropped "
                           "invalid=%d duplicate=%d conflict=%d "
                           "stale=%d" % (status, fstats["merged"],
                                         "、".join(fstats["sources"]),
                                         fstats["invalid"],
                                         fstats["duplicate"],
                                         fstats["conflict"],
                                         fstats["stale_skipped"])),
                "losers": [brief(c) for c, _ in entries]}
            print("manual follow-fuse %s: %s +%d lines from %s"
                  % (path, status, fstats["merged"],
                     "、".join(fstats["sources"])))
            continue
        if path in NO_FUSION:
            print("manual verbatim (no fusion) %s" % path)
            continue
        entries = results.get(kind, [])
        donors = sorted([(c, p[0], p[1]) for c, p in entries
                         if p is not None],
                        key=lambda e: e[0]["score"], reverse=True)
        if not donors:
            continue
        banned = ({"MITM", "Map Local"} if path in NO_MITM_FUSION
                  else ())
        fused, fstats = fuse_modules(text, "手工", donors,
                                     banned_sections=banned)
        if validate_text(fused):
            continue
        manual_fused[path] = fused
        manual_extras.update(fstats.get("extras", {}))
        dedupe[kind] = {
            "output": path,
            "winner": {"site": "手工", "name": kind, "manual": True},
            "reason": ("manual skeleton; fused +%d verified line(s) from "
                       "%s; dropped invalid=%d duplicate=%d conflict=%d "
                       "stale=%d" % (fstats["merged"],
                                     "、".join(fstats["sources"]),
                                     fstats["invalid"], fstats["duplicate"],
                                     fstats["conflict"],
                                     fstats["stale_skipped"])),
            "losers": [brief(c) for c, _ in entries]}
        print("manual fused %s: +%d lines from %s"
              % (path, fstats["merged"], fstats["sources"]))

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

    all_extras = dict(manual_extras)
    for w in winners:
        all_extras.update(w["extras"])
    try:
        script_dependencies = final_script_dependencies(
            winners, manual, all_extras, manual_fused)
    except (OSError, ValueError) as exc:
        print("script dependency check failed: %s" % exc, file=sys.stderr)
        return 1

    os.makedirs("modules", exist_ok=True)
    # Snapshot current module contents so stats.json can report how many
    # modules this sync actually added/changed (web page "今日更新 N 个",
    # Zoe 2026-12-10). updated_at is the upstream date, not the sync date.
    prev_hashes = {}
    for fn in os.listdir("modules"):
        if fn.endswith(".sgmodule"):
            with open(os.path.join("modules", fn), "rb") as fh:
                prev_hashes[fn] = hashlib.sha256(fh.read()).hexdigest()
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
                # Carried-over originals (preserved winners) never pass
                # through the fresh-originals write below, so normalize
                # them in place too; otherwise BOM/CRLF/junk lines in
                # untouched files survive every sync (130/394
                # Shadowrocket files still carried a BOM after the
                # 2026-12-21 sync for exactly this reason).
                normalize_carried_original(fmt, rel)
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
            raw = normalize_original(fmt, raw)
            with open(rel, "w", encoding="utf-8") as fh:
                fh.write(raw if raw.endswith("\n") else raw + "\n")
            keep_originals.add(rel)
            w["formats"][fmt] = conv.REPO_RAW + rel
    follow_format_originals(keep_originals)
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
    for path, fused in manual_fused.items():
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(fused)
    keep = {w["output"] for w in winners} | manual
    for fn in os.listdir("modules"):
        if "modules/" + fn not in keep:
            os.remove("modules/" + fn)
            print("removed stale modules/%s" % fn)
    if os.path.isdir("scripts"):
        for directory, _, filenames in os.walk("scripts", topdown=False):
            for fn in filenames:
                path = os.path.join(directory, fn)
                if path not in all_extras and path not in script_dependencies:
                    os.remove(path)

    sources = [{"name": w["name"], "output": w["output"], "url": w["url"],
                "site": w["site"], "kind": w["kind"],
                "updated_at": w.get("updated_at"),
                "popularity": w.get("popularity"),
                "sites_count": w.get("sites_count"),
                "candidates_count": w.get("candidates_count"),
                "fused_sources": w.get("fused_sources"),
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
    changed = 0
    added = 0
    total = 0
    for fn in os.listdir("modules"):
        if not fn.endswith(".sgmodule"):
            continue
        total += 1
        with open(os.path.join("modules", fn), "rb") as fh:
            if prev_hashes.get(fn) != hashlib.sha256(fh.read()).hexdigest():
                changed += 1
                if fn not in prev_hashes:
                    added += 1
    beijing = datetime.timezone(datetime.timedelta(hours=8))
    with open("stats.json", "w", encoding="utf-8") as fh:
        json.dump({"date": datetime.datetime.now(beijing).date().isoformat(),
                   "added": added, "updated": changed - added,
                   "total": total},
                  fh, ensure_ascii=False)
        fh.write("\n")
    try:
        refresh_tiktok_rules()
        print("rules/TikTok.list refreshed from upstream fusion")
    except Exception as exc:  # keep current file, never break the sync
        print("TikTok rule refresh failed, keeping current: %s" % exc,
              file=sys.stderr)
    print("stats: %d added, %d updated this sync, %d total"
          % (added, changed - added, total))
    by_site = {}
    for w in winners:
        by_site[w["site"]] = by_site.get(w["site"], 0) + 1
    print("winners: %d kinds; by site: %s" % (len(winners), by_site))
    print("kinds with no eligible candidate: %d"
          % sum(1 for v in dedupe.values() if not v.get("winner")))
    return 0


# ------------------------------------------------------- TikTok rule fusion
# Zoe's Surge profile points at rules/TikTok.list, a hand fusion of two
# upstream lists (2026-12-21). Refresh it every sync so upstream updates
# follow automatically; on any fetch/parse failure keep the current file.
TIKTOK_RULE_SOURCES = [
    ("Reukix/ukix Rule/TikTok.list",
     "https://raw.githubusercontent.com/Reukix/ukix/main/Rule/TikTok.list"),
    ("Rabbit-Spec/Surge Rules/TikTok.list",
     "https://raw.githubusercontent.com/Rabbit-Spec/Surge/Master/"
     "Rules/TikTok.list"),
]
_RULE_LINE = re.compile(
    r"^(DOMAIN|DOMAIN-SUFFIX|DOMAIN-KEYWORD|DOMAIN-WILDCARD|IP-CIDR|"
    r"IP-CIDR6|IP-ASN|GEOIP|USER-AGENT|URL-REGEX|PROCESS-NAME|"
    r"DEST-PORT|SRC-PORT|SRC-IP|PROTOCOL|SUBNET),\S")


def parse_rule_lines(text):
    """Rule lines only: drop comments/blanks/HTML, add no-resolve to IPs."""
    lines = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            continue
        if not _RULE_LINE.match(line):
            continue
        if line.split(",", 1)[0] in ("IP-CIDR", "IP-CIDR6") \
                and "no-resolve" not in line:
            line += ",no-resolve"
        lines.append(line)
    return lines


def merge_tiktok_rules(texts, date):
    """Fuse upstream TikTok lists: dedupe, sort, header with sources."""
    counts, seen, merged = [], set(), []
    for text in texts:
        lines = parse_rule_lines(text)
        counts.append(len(lines))
        for line in lines:
            if line not in seen:
                seen.add(line)
                merged.append(line)
    if not merged or any(c == 0 for c in counts):
        raise ValueError("empty TikTok upstream: %s" % counts)
    merged.sort()
    src = " + ".join("%s (%d条)" % (name, c)
                     for (name, _), c in zip(TIKTOK_RULE_SOURCES, counts))
    header = ["# NAME: TikTok 融合规则",
              "# 融合来源: " + src,
              "# UPDATED: " + date,
              "# TOTAL: %d" % len(merged)]
    return "\n".join(header + merged) + "\n"


def refresh_tiktok_rules(fetch_fn=None, path="rules/TikTok.list"):
    """Fetch both upstreams and rewrite path; keep current on failure."""
    fetch_fn = fetch_fn or fetch
    texts = [fetch_fn(url) for _, url in TIKTOK_RULE_SOURCES]
    beijing = datetime.timezone(datetime.timedelta(hours=8))
    date = datetime.datetime.now(beijing).date().isoformat()
    content = merge_tiktok_rules(texts, date)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    return content



def brief(c):
    return {"site": c["site"], "name": c["name"], "url": c["url"],
            "format": c["format"], "updated": c.get("updated"),
            "author": c.get("author", ""),
            "coverage": c.get("coverage"), "score": c.get("score"),
            "error": c.get("error")}


if __name__ == "__main__":
    sys.exit(main())

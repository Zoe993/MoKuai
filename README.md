# Stash-To-Surge

把 Stash 覆写（.stoverride）自动转换成 Surge 模块（.sgmodule），每天拉取上游更新重新转换，有变化才提交。

上游来源：[your98k/Rule-Hub](https://github.com/your98k/Rule-Hub) 的 `Stash/` 目录。

## 远程订阅（Surge 模块链接）

在 Surge 里添加模块时填下面的链接即可，之后上游更新会自动同步到这里：

- **广告拦截整合版 AdBlock.Unified**
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AdBlock.Unified.sgmodule`
- **拼多多 去广告 PinDuoDuo**
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PinDuoDuo.sgmodule`

## CK 获取模块（手工维护）

以下模块不是上游转换的，由手工放入 `modules/`，并列在 `manual-modules.json` 里受保护：自动转换 workflow 不会覆盖或删除它们。

- **京东Cookie获取 JD-Cookie-Capture**
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JD-Cookie-Capture.sgmodule`
- **网易云Cookie获取 Netease-Cookie**
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Netease-Cookie.sgmodule`
- **获取cookie&token合集 Wool-Cookies**（源自 fmz200/wool_scripts）
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Wool-Cookies.sgmodule`

## 自动更新机制

- GitHub Actions 每天 03:17 UTC（北京时间 11:17）运行，也可手动触发（workflow_dispatch）。
- 按 `sources.json` 逐个拉取上游 .stoverride，用 `convert.py` 转换成 `modules/` 下的 .sgmodule。
- 转换结果有变化才 commit，没变化直接结束。

## 新增一个源

1. 在 `sources.json` 里加一条：`name`（模块名）、`url`（上游 .stoverride 的 raw 链接）、`output`（`modules/<名字>.sgmodule`）。
2. 提交后手动触发一次 workflow（或等次日定时），新模块就会生成。
3. 订阅链接即 `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/<名字>.sgmodule`。

## 转换说明

`convert.py` 为纯 Python 标准库实现（自带 YAML 子集解析器），覆盖：

- 模块头（name/desc/author/homepage/icon/category）与参数（`#!arguments` + `{{{占位}}}` + `#!arguments-desc`）
- 规则（DOMAIN / DOMAIN-SUFFIX / DOMAIN-KEYWORD / IP-CIDR / AND / OR、pre-matching；Stash 专有 no-track 标记移除并在模块头部注释）
- `http.mitm` → `[MITM] hostname = %APPEND% ...`
- `http.mock` → URL Rewrite 的 reject-dict / reject-array
- `http.body-rewrite` → `[Body Rewrite]`（http-response-jq 等）
- `http.url-rewrite` / `http.header-rewrite` → 对应段落
- `http.script` / `cron.script` + `script-providers` 远程脚本 → `[Script]`（内嵌 payload 脚本无法内嵌进 Surge 模块，会跳过并在模块头部注释说明）
- 无 Surge 等价的结构会跳过并在模块头部注释说明，不会静默丢弃

# Stash-To-Surge

把 [your98k/Rule-Hub](https://github.com/your98k/Rule-Hub) `Stash/` 目录下的全部 Stash 覆写（.stoverride）自动转换成 Surge 模块（.sgmodule）。每天定时拉取上游：自动发现新增模块、重新转换全部模块，有变化才提交，不需要手工维护清单。`exclude.json` 里的模块（如 Stash 专有 DNS 策略 DNSLeakGuard 系列，Surge 无等价功能）自动发现时跳过，不纳入。

## 远程订阅（Surge 模块链接）

在 Surge 里添加模块时填对应链接即可，之后上游更新会自动同步到这里：

<!-- MODULES:BEGIN -->
- **1.1.1.1配置管理** (`1.1.1.1配置管理`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/1.1.1.1.sgmodule`
- **青海移动@prod** (`青海移动@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/10086-2.sgmodule`
- **青海移动@${env}** (`青海移动@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/10086-tpl.sgmodule`
- **铁路 12306 · 广告过滤** (`铁路 12306 · 广告过滤`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/12306-adblock-lite.sgmodule`
- **123云盘 去广告** (`123Pan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/123Pan.sgmodule`
- **17173（网络游戏门户网站）** (`17173（网络游戏门户网站）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/17173game.sgmodule`
- **178游戏网** (`178游戏网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/178game.sgmodule`
- **1808.online** (`1808.online`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/1808.sgmodule`
- **18183游戏网** (`18183游戏网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/18183game.sgmodule`
- **1905电影网** (`1905电影网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/1905movienetwork.sgmodule`
- **1blocker** (`1blocker`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/1blocker.sgmodule`
- **21经济网** (`21经济网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/21economicnet.sgmodule`
- **2345天气王** (`2345天气王`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/2345weatherking.sgmodule`
- **2345网址导航** (`2345网址导航`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/2345webnavigation.sgmodule`
- **两步路户外助手去广告** (`两步路户外助手去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/2bulu_remove_ads.sgmodule`
- **302 Rewrite** (`302 Rewrite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/302.sgmodule`
- **360儿童卫士** (`360儿童卫士`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/360childguard.sgmodule`
- **360摄像机去广告** (`360摄像机去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/360SmartCamera_remove_ads.sgmodule`
- **365日历** (`365日历`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/365calendar.sgmodule`
- **36kr** (`36kr`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/36kr.sgmodule`
- **36氪去广告** (`36氪去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/36Kr_remove_ads.sgmodule`
- **39健康网** (`39健康网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/39health.sgmodule`
- **4 in 1** (`Four in One`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/4in1.sgmodule`
- **51信用卡管家** (`51信用卡管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/51creditcardmanager.sgmodule`
- **51CTO学堂** (`51CTO学堂`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/51cto.sgmodule`
- **前程无忧 51Job** (`前程无忧 51Job`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/51job.sgmodule`
- **前程无忧去广告** (`前程无忧去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/51Job_remove_ads.sgmodule`
- **555电影** (`555电影`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/555ad.sgmodule`
- **555影视** (`555影视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/555yingshi.sgmodule`
- **58汽车** (`58汽车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/58auto.sgmodule`
- **58同城** (`58同城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/58tongcheng.sgmodule`
- **含羞草去广告 & 视频解锁** (`含羞草去广告 & 视频解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/6lpu5.sgmodule`
- **7动** (`7动`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/7dong.sgmodule`
- **健康160去广告** (`健康160去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/91160_remove_ads.sgmodule`
- **91暗网** (`91暗网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/91anwang.sgmodule`
- **网上国网账单** (`网上国网账单`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/95598.sgmodule`
- **九游** (`九游`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/9game.sgmodule`
- **农业银行** (`农业银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/abc.sgmodule`
- **阿布睡前故事** (`阿布睡前故事`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/absqgs.sgmodule`
- **accuweather解锁** (`accuweather解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/accu.sgmodule`
- **AcFun** (`AcFun`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/acfun.sgmodule`
- **Ad** (`Ad`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ad.sgmodule`
- **快手联盟,优量汇,穿山甲「广告联盟」** (`快手联盟,优量汇,穿山甲「广告联盟」`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adalliance.sgmodule`
- **AdBlock** (`AdBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adblock-2.sgmodule`
- **广告屏蔽lite** (`广告屏蔽lite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adblock-lite.sgmodule`
- **广告屏蔽** (`广告屏蔽`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adblock.sgmodule`
- **广告拦截整合版** (`AdBlock.Unified`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AdBlock.Unified.sgmodule`
- **毒奶特供(2026年12月01日更新)** (`毒奶特供(2026年12月01日更新)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Adblock4limbo-2.sgmodule`
- **毒奶特供(2026年12月01日更新)** (`百度搜索`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Adblock4limbo.sgmodule`
- **AdGuard DNS** (`AdGuard DNS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adguard-dns.sgmodule`
- **AdGuard Safari 扩展解锁** (`AdGuard Safari 扩展解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adguard-safari-unlock.sgmodule`
- **APP启动页去广告lite** (`去广告轻量版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adlite.sgmodule`
- **Adobe** (`Adobe`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adobe.sgmodule`
- **Adobe Flash China Special Edition** (`Adobe Flash China Special Edition`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adobeflash.sgmodule`
- **阿里网盘签到测试** (`阿里网盘签到测试`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adrivecheckin-test.sgmodule`
- **阿里网盘签到** (`阿里网盘签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adrivecheckin.sgmodule`
- **阿里网盘crack 测试 @zqzess** (`阿里网盘crack 测试 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/adrivecrack-test.sgmodule`
- **Advertising MITM** (`Advertising MITM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/advertising-mitm.sgmodule`
- **Block Advertising Plus** (`Block Advertising Plus`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/advertisingplus.sgmodule`
- **广告联盟** (`广告联盟`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/affiliatemarketing.sgmodule`
- **AGC** (`AGC`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/agc.sgmodule`
- **Agenda** (`Agenda`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/agenda.sgmodule`
- **AI换脸秀** (`AI换脸秀`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ai.sgmodule`
- **AI 自动选节点** (`ai_auto_node`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ai_auto_node.sgmodule`
- **友邦** (`友邦`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aia.sgmodule`
- **AI绘画** (`AI绘画`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aihh.sgmodule`
- **爱回收** (`爱回收`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aihuishou-2.sgmodule`
- **爱回收 去广告** (`AiHuiShou`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AiHuiShou.sgmodule`
- **爱美剧** (`爱美剧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aimeiju.sgmodule`
- **爱拍** (`爱拍`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aipai.sgmodule`
- **爱牵挂care** (`爱牵挂care`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aiqiangua.sgmodule`
- **爱企查** (`爱企查`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aiqicha.sgmodule`
- **中国国际航空** (`中国国际航空`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/airchina.sgmodule`
- **爱思助手** (`爱思助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aisiassistant.sgmodule`
- **Al设计师** (`Al设计师`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aisjs.sgmodule`
- **爱桐乡** (`爱桐乡`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aitongxiang.sgmodule`
- **AI头像馆** (`AI头像馆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aitxg.sgmodule`
- **爱阅书香** (`爱阅书香`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aiyueshuxiang.sgmodule`
- **Akamai** (`Akamai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/akamai.sgmodule`
- **alarmy** (`alarmy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/alarmy.sgmodule`
- **海雀去广告** (`海雀去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AlcidaeVideo_remove_ads.sgmodule`
- **Ali-DoH** (`Ali-DoH`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ali-doh.sgmodule`
- **Ali-DNS over QUIC** (`Ali-DNS over QUIC`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ali-doq.sgmodule`
- **阿里巴巴** (`阿里巴巴`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/alibaba.sgmodule`
- **阿里云** (`阿里云`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/alibabacloud.sgmodule`
- **阿里云盘去广告** (`阿里云盘去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Alipan.sgmodule`
- **阿里云盘签到** (`阿里云盘签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aliyunpancheckin.sgmodule`
- **🚫AD ByeBye 1.x** (`🚫AD ByeBye 1.x`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/all-in-one.sgmodule`
- **All about AI** (`All about AI`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/allai.sgmodule`
- **懂球帝** (`懂球帝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/allfootball.sgmodule`
- **aloha** (`aloha`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aloha.sgmodule`
- **高德地图推广过滤（测试版）** (`高德地图推广过滤（测试版）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/amap-adblock-2.sgmodule`
- **高德地图净化[墨鱼版]** (`高德地图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Amap.sgmodule`
- **Amazon** (`Amazon`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/amazon.sgmodule`
- **安徽掌上10000** (`安徽掌上10000`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/anhuizhangshang10000.sgmodule`
- **AnyRouter** (`AnyRouter`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/anyrouter.sgmodule`
- **AOL（美国在线）** (`AOL（美国在线）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aol.sgmodule`
- **澳觅** (`澳觅`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aomi.sgmodule`
- **Background Eraser** (`Background Eraser`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aosoft.sgmodule`
- **API余额总览** (`API余额总览`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/api-balance-overview.sgmodule`
- **国内App去广告综合包_增强版** (`国内App去广告综合包_增强版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/app.sgmodule`
- ** Apple 分流** (` Apple 分流`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-list.sgmodule`
- ** Redirect Apple Maps to 🇺🇳I18N** (` Redirect Apple Maps to 🇺🇳I18N`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-maps-beta.sgmodule`
- ** Redirect Apple Maps to 🇨🇳CN** (` Redirect Apple Maps to 🇨🇳CN`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-maps-cn.sgmodule`
- ** Redirect Apple Maps to 🇺🇸US** (` Redirect Apple Maps to 🇺🇸US`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-maps.sgmodule`
- **Apple News** (`Apple News`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-news-2.sgmodule`
- ** Unlock Apple News 🇺🇸US** (` Unlock Apple News 🇺🇸US`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-news-for-uppercase-proxy.sgmodule`
- **Apple 推送代理** (`Apple 推送代理`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-push-proxy.sgmodule`
- ** Enable Apple TV app** (` Enable Apple TV app`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple-tv-en.sgmodule`
- **Apple** (`Apple`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/apple.sgmodule`
- **苹果直连 v8（仅 App Store / Apple Music / 图书 / 云上贵州直连 + 广告秒断）** (`苹果直连 v8（仅 App Store / Apple Music / 图书 / 云上贵州直连 + 广告秒断）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/appledirect.sgmodule`
- **AppleOS Monitor** (`AppleOSMonitor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppleOSMonitor.sgmodule`
- **Apple天气增强** (`Apple天气增强`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppleWeatherEnhancer.sgmodule`
- **appraven** (`appraven`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppRaven.sgmodule`
- **AppRaven 邀请助手** (`AppRaven 邀请助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/appravetask.sgmodule`
- **AppStore限免APP** (`AppStore限免APP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/appsdoor.sgmodule`
- **AppSo** (`AppSo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/appso.sgmodule`
- **App Store降价提醒** (`App Store降价提醒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/appstore-price-alert.sgmodule`
- **AppStore Monitor** (`AppStoreMonitor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppStoreMonitor.sgmodule`
- **APTV** (`APTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/aptv.sgmodule`
- **阿基米德 去广告** (`ArchimedesFM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ArchimedesFM.sgmodule`
- **傲软PDF编辑** (`傲软PDF编辑`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/arpdfbj.sgmodule`
- **傲软投屏** (`傲软投屏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/artp.sgmodule`
- **Art Widget** (`Art Widget`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/artwidget.sgmodule`
- **阿水ai签到** (`阿水ai签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/asai-surge.sgmodule`
- **亚信科技** (`亚信科技`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/asiainfotechnology.sgmodule`
- **爱提词** (`爱题词`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/atc.sgmodule`
- **凹凸啦查妆** (`凹凸啦查妆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/atlcz.sgmodule`
- **亚朵开屏** (`亚朵开屏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/atoursplash.sgmodule`
- **audiomack** (`audiomack`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/audiomack.sgmodule`
- **断线重连与定时巡检** (`断线重连与定时巡检`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/auto-reconnect.sgmodule`
- **自动加入TestFlight** (`自动加入TestFlight`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Auto_Join_TF.sgmodule`
- **汽车之家去广告** (`汽车之家去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AutoHome_remove_ads.sgmodule`
- **安心天气** (`安心天气`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/axtq.sgmodule`
- **排班日历去广告** (`排班日历去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AxWorkSchedule_remove_ads.sgmodule`
- **爱证件** (`爱证件`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/azj.sgmodule`
- **b612相机** (`b612相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/b612.sgmodule`
- **宝宝树** (`宝宝树`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/babytree.sgmodule`
- **宝宝树孕育去广告** (`宝宝树孕育去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BabyTree_remove_ads.sgmodule`
- **百词斩** (`百词斩`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baicizhan.sgmodule`
- **Baidu 首页** (`Baidu 首页`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baidu-index.sgmodule`
- **百度搜索防跳转AppStore** (`百度搜索防跳转AppStore`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baidu-no-redirect.sgmodule`
- **百度贴吧签到** (`百度贴吧签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baidu-tieba-checkin.sgmodule`
- **百度** (`百度`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baidu.sgmodule`
- **百度系 @zqzess** (`百度系 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiduadblock.sgmodule`
- **百度云加速** (`百度云加速`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiducloud-2.sgmodule`
- **百度云倍速** (`百度云倍速`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiducloud.sgmodule`
- **百度输入法** (`百度输入法`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiduinputmethod.sgmodule`
- **百度地图** (`百度地图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduMap.sgmodule`
- **百度网盘** (`百度网盘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduNetDisk.sgmodule`
- **一刻相册去广告** (`一刻相册去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduPhoto_remove_ads.sgmodule`
- **百度网页去广告** (`百度网页去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduSearchWebpage_remove_ads.sgmodule`
- **百度贴吧去广告** (`BaiduTieba`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduTieba.sgmodule`
- **百度翻译** (`百度翻译`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baidutranslation.sgmodule`
- **百度文库 去广告** (`BaiduWenku`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduWenku.sgmodule`
- **百度文库去广告** (`百度文库去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduWenku_remove_ads.sgmodule`
- **百度网盘直链@${env}** (`百度网盘直链@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiduwp-tpl.sgmodule`
- **百度网盘直链@prod** (`百度网盘直链@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiduwp.sgmodule`
- **白描** (`白描`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baimiao.sgmodule`
- **百信银行** (`百信银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baixinbank.sgmodule`
- **百姓网** (`百姓网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baixing.sgmodule`
- **百意** (`百意`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baiyi.sgmodule`
- **香蕉是一种水果** (`香蕉是一种水果`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bananaisafruit.sgmodule`
- **银行类 去广告** (`Bank`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Bank.sgmodule`
- **北京银行** (`北京银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bankofbeijing.sgmodule`
- **中国银行** (`中国银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bankofchina.sgmodule`
- **江苏银行** (`江苏银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bankofjiangsu.sgmodule`
- **吉林银行** (`吉林银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bankofjilin.sgmodule`
- **半月谈** (`半月谈`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/banyuetan.sgmodule`
- **暴风影音** (`暴风影音`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baofengplayer.sgmodule`
- **爆米花** (`爆米花`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/baomihua.sgmodule`
- **bazaart** (`bazaart`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bazaart.sgmodule`
- **Billboard Hot100** (`Billboard Hot100`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bb100.sgmodule`
- **bbaabbyy** (`bbaabbyy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bbaabbyy.sgmodule`
- **BBC** (`BBC`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bbc.sgmodule`
- **布丁锁屏** (`布丁锁屏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bdsp.sgmodule`
- **bedtime fan** (`bedtime fan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bedtime-fan.sgmodule`
- **Beelinguapp** (`Beelinguapp`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/beelinguapp.sgmodule`
- **北京首汽** (`北京首汽`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/beijingshouqi.sgmodule`
- **贝壳找房** (`贝壳找房`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/beikezhaofang.sgmodule`
- **本来生活** (`本来生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/benlaishenghuo.sgmodule`
- **贝太厨房** (`贝太厨房`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bettykitchen.sgmodule`
- **BingAI for Safari** (`BingAI for Safari`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bfs.sgmodule`
- **表格大师** (`表格大师`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bgds.sgmodule`
- **BILI自动地区** (`BILI自动地区`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bili-region.sgmodule`
- **bilibili HD** (`bilibili HD`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bili.sgmodule`
- **bilibili NoAD** (`bilibili NoAD`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/biliad.sgmodule`
- **Bilibili 我的页面去广告** (`Bilibili 我的页面去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-3.sgmodule`
- **哔哩哔哩增强模组** (`哔哩哔哩增强模组`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-7.sgmodule`
- **📺 BiliBili: 🛡️ ADBlock (Rewrite)** (`📺 BiliBili: 🛡️ ADBlock (Rewrite)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-adblock-workers.sgmodule`
- **Bilibili Feed Cleanup** (`Bilibili Feed Cleanup`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-feed-cleanup.sgmodule`
- **Bilibili Helper** (`Bilibili Helper`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-helper.sgmodule`
- **哔哩哔哩增强模组lite版** (`哔哩哔哩增强模组lite版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-lite.sgmodule`
- **Bilibili签到** (`Bilibili签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-login.sgmodule`
- **哔哩哔哩 · PCDN 节点屏蔽** (`哔哩哔哩 · PCDN 节点屏蔽`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili-pcdn-block.sgmodule`
- **📺 BiliBili: 🛡️ ADBlock** (`📺 BiliBili: 🛡️ ADBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Bilibili.ADBlock.sgmodule`
- **📺 BiliBili: 🌐 Global · 原生参数版** (`BiliBili.Global.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BiliBili.Global.Native.sgmodule`
- **📺 BiliBili: 🌐 Global** (`📺 BiliBili: 🌐 Global`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BiliBili.Global.sgmodule`
- **📺 BiliBili: 👘 Modified** (`📺 BiliBili: 👘 Modified`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BiliBili.Modified.sgmodule`
- **📺 BiliBili: 🔀 Redirect** (`📺 BiliBili: 🔀 Redirect`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BiliBili.Redirect.sgmodule`
- **bilibili去广告8.13(>=iOS15)** (`起点App去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibili.sgmodule`
- **哔哩哔哩繁体CC字幕转中文简体[墨鱼版]** (`B站字幕`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Bilibili_CC.sgmodule`
- **哔哩哔哩广告净化[残缺版]** (`哔哩哔哩Lite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BiliBiliAdsLite.sgmodule`
- **哔哩哔哩漫画** (`哔哩哔哩漫画`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bilibilicomics.sgmodule`
- **🪐 Biliverse: ⚙️ Enhanced · 原生参数版** (`Biliverse.Enhanced.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Biliverse.Enhanced.Native.sgmodule`
- **📺 BiliBili: 🔀 Redirect · 原生参数版** (`Biliverse.Redirect.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Biliverse.Redirect.Native.sgmodule`
- **幣安價格面板** (`幣安價格面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/binance-price.sgmodule`
- **币安** (`币安`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/binance.sgmodule`
- **Bing** (`Bing`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bing-2-2.sgmodule`
- **必应@prod** (`必应@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bing-2.sgmodule`
- **Bing CN to Google** (`Bing CN to Google`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bing-cn-to-google.sgmodule`
- **必应@${env}** (`必应@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bing-tpl.sgmodule`
- **笔趣阁** (`笔趣阁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/biquge.sgmodule`
- **币世界** (`币世界`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bishijie.sgmodule`
- **比特球云盘去广告** (`比特球云盘去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BitqiuPan_remove_ads.sgmodule`
- **比心去广告** (`比心去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Bixin_remove_ads.sgmodule`
- **拦截httpdns** (`拦截httpdns`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/black-http-dns.sgmodule`
- **BlackSSL** (`BlackSSL`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/blackssl.sgmodule`
- **Block QUIC Protocol** (`Block QUIC Protocol`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/block-quic.sgmodule`
- **广告拦截&净化合集** (`广告拦截&净化合集`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/blockads.sgmodule`
- **广告平台拦截器** (`广告平台拦截器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BlockAdvertisers.sgmodule`
- **Blued** (`Blued`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/blued-2.sgmodule`
- **blued增强脚本--Eric，转载请注明出处** (`blued增强脚本--Eric，转载请注明出处`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/blued.sgmodule`
- **Blizzard Override** (`Blizzard Override`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/blz.sgmodule`
- **变美相机** (`变美相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bmxj.sgmodule`
- **Bob 系统翻译** (`Bob 系统翻译`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bobtranslate.sgmodule`
- **中国银行 缤纷生活** (`中国银行 缤纷生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/boc-binfenshenghuo.sgmodule`
- **中银跨境GO** (`中银跨境GO`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/boc-crossbordergo.sgmodule`
- **波点音乐 去广告** (`BodianMusic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BodianMusic.sgmodule`
- **波点音乐去广告** (`波点音乐去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BodianMusic_remove_ads.sgmodule`
- **薄荷健康** (`薄荷健康`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bohehealth.sgmodule`
- **菠萝包轻小说** (`菠萝包轻小说`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/boluobaolightnovel.sgmodule`
- **新书速递** (`新书速递`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/book.sgmodule`
- **Bookmarks for E-commerce CN** (`Bookmarks for E-commerce CN`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bookmarks-ecommerce-cn.sgmodule`
- **Bookmarks for IP** (`Bookmarks for IP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bookmarks-ip.sgmodule`
- **BOOM** (`BOOM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/boom.sgmodule`
- **BoxJs** (`BoxJs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/boxjs-2.sgmodule`
- **Braze** (`Braze`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/braze.sgmodule`
- **bshare** (`bshare`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bshare.sgmodule`
- **博商小麦** (`博商小麦`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bsxm.sgmodule`
- **首旅如家** (`首旅如家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/btghomeinns.sgmodule`
- **比亚迪王朝** (`比亚迪王朝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/byddynasty.sgmodule`
- **不折叠输入法** (`不折叠输入法`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/bzdsrf.sgmodule`
- **C. Anatomy** (`C. Anatomy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/c-anatomy.sgmodule`
- **CAD快速看图** (`CAD快速看图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cadreader.sgmodule`
- **财经杂志** (`财经杂志`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/caijingzazhi.sgmodule`
- **财联社** (`财联社`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cailianshe.sgmodule`
- **菜鸟** (`菜鸟`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CaiNiao.sgmodule`
- **菜鸟裹裹** (`菜鸟裹裹`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cainiaoguoguo.sgmodule`
- **财新文章解锁** (`财新文章解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/caixin-3.sgmodule`
- **财新网** (`财新网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/caixin-4.sgmodule`
- **财新 去广告** (`CaiXin`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CaiXin.sgmodule`
- **财新去广告** (`财新去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CaixinMedia_remove_ads.sgmodule`
- **彩云天气VIP解锁** (`彩云天气VIP解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/caiyun-weather.sgmodule`
- **彩云天气净化[墨鱼版]** (`彩云天气`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CaiYunAds.sgmodule`
- **彩云天气Notification🥳** (`彩云天气Notification🥳`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/caiyunweather-2.sgmodule`
- **计算器HD** (`计算器HD`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/calculator.sgmodule`
- **Calm解锁** (`Calm解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/calm.sgmodule`
- **Camera360** (`Camera360`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/camera360.sgmodule`
- **扫描全能王 解锁至尊会员** (`CamScanner.VIP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CamScanner.sgmodule`
- **扫描全能王** (`扫描全能王`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CamScanner.VIP.sgmodule`
- **曹操专车** (`曹操专车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/caocaozhuanche.sgmodule`
- **Carrot解锁订阅** (`Carrot解锁订阅`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/carrot.sgmodule`
- **央视影音 (CBox)** (`央视影音 (CBox)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cbox.sgmodule`
- **建行生活签到** (`建行生活签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ccblife-2.sgmodule`
- **建行生活** (`建行生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ccblife.sgmodule`
- **CC直播去广告** (`CC直播去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CCLive_remove_ads.sgmodule`
- **央视网** (`央视网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cctv.sgmodule`
- **央视频** (`央视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cctvvideo.sgmodule`
- **充电助手** (`充电助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cdzs.sgmodule`
- **光大银行 阳光惠生活** (`光大银行 阳光惠生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ceb-sunshinehuilife.sgmodule`
- **光大银行** (`光大银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ceb.sgmodule`
- **测测去广告** (`测测去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Cece_remove_ads.sgmodule`
- **CEO周课** (`CEO周课`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ceo.sgmodule`
- **CF IP 优选工具** (`CF IP 优选工具`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cf-ip-optimizer.sgmodule`
- **长城炼金术** (`长城炼金术`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/changchenglianjinshu.sgmodule`
- **超格教育 去广告** (`ChaoGeJiaoYu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChaoGeJiaoYu.sgmodule`
- **超级课程表** (`超级课程表`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chaojikechengbiao.sgmodule`
- **潮玩宇宙** (`潮玩宇宙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chaowanyuzhou.sgmodule`
- **超星学习通去广告** (`ChaoXingStudy.AdBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChaoXingStudy.AdBlock.sgmodule`
- **学习通去广告** (`学习通去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChaoXingStudy_remove_ads.sgmodule`
- **超星学习通** (`超星学习通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chaoxingxuexitong.sgmodule`
- **看家王去广告** (`看家王去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChatCam_remove_ads.sgmodule`
- **ChatGPT Desktop** (`ChatGPT Desktop`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chatgpt-3.sgmodule`
- **FutaDNS 檢查面板** (`FutaDNS 檢查面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/check-futadns.sgmodule`
- **车来了** (`车来了`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chelaile-2.sgmodule`
- **车来了 去广告** (`CheLaiLe`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CheLaiLe.sgmodule`
- **成分喵去广告** (`成分喵去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChengFenMiao_remove_ads.sgmodule`
- **奇瑞汽车** (`奇瑞汽车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cheryauto.sgmodule`
- **chic** (`chic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chic.sgmodule`
- **中国广电** (`中国广电`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinabroadcastingnetwork.sgmodule`
- **中国广电 去广告** (`ChinaBroadnet`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChinaBroadnet.sgmodule`
- **中信银行** (`中信银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinaciticbank.sgmodule`
- **中华网** (`中华网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinacom.sgmodule`
- **中国日报** (`中国日报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinadaily.sgmodule`
- **广发银行** (`广发银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinaguangfabank.sgmodule`
- **中国人寿** (`中国人寿`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinalifeinsurance.sgmodule`
- **招商银行** (`招商银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinamerchantsbank.sgmodule`
- **招商证券** (`招商证券`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinamerchantssecurities.sgmodule`
- **民生银行** (`民生银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinaminshengbank.sgmodule`
- **中国移动 去广告** (`ChinaMobile`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChinaMobile.sgmodule`
- **中国移动云盘** (`中国移动云盘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinamobileclouddrive.sgmodule`
- **南方航空** (`南方航空`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinasouthernairlines.sgmodule`
- **中国电信** (`中国电信`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinatelecom.sgmodule`
- **联通** (`chinaunicom`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChinaUnicom.sgmodule`
- **中国天气网小程序** (`中国天气网小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chinaweathernetwork.sgmodule`
- **Chipper 取得入金地址** (`Chipper 取得入金地址`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chipper-usdt.sgmodule`
- **创客贴设计** (`创客贴设计`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/chuangketiedesign.sgmodule`
- **触站去广告** (`触站去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Chuzhan_remove_ads.sgmodule`
- **刺猬猫阅读** (`刺猬猫阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ciweimaoyuedu.sgmodule`
- **超级简历** (`超级简历`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cjjl.sgmodule`
- **C&J Marketing** (`C&J Marketing`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cjmarketing.sgmodule`
- **克拉壁纸** (`克拉壁纸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/clarity.sgmodule`
- **Clica** (`Clica`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/clica.sgmodule`
- **clicli** (`clicli`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/clicli.sgmodule`
- **筋斗云@${env}** (`筋斗云@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cloud-tpl.sgmodule`
- **筋斗云@prod** (`筋斗云@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cloud.sgmodule`
- **CMS 资源站 去广告** (`CMS_Adblock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CMS_Adblock.sgmodule`
- **巨潮资讯** (`巨潮资讯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cninfo.sgmodule`
- **中国知网** (`中国知网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cnki.sgmodule`
- **CNN** (`CNN`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cnn.sgmodule`
- **collart** (`collart`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/collart.sgmodule`
- **彩云天气Pro** (`ColorfulCloudsWeatherPro`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ColorfulCloudsWeatherPro.sgmodule`
- **colorwidgets** (`colorwidgets`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/colorwidgets.sgmodule`
- **TUN Only** (`TUN Only`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/compatibility-mode.sgmodule`
- **Cookie & Task** (`CookieTask`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CookieTask.sgmodule`
- **酷安** (`coolapk`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CoolApk.AdBlock.sgmodule`
- **会声会影** (`会声会影`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/corelvideostudio.sgmodule`
- **小宇宙** (`小宇宙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CosmosFM.sgmodule`
- **COVID-19面板 @zqzess** (`COVID-19面板 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/covid19.sgmodule`
- **香哈菜谱大全** (`香哈菜谱大全`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cp.sgmodule`
- **车票票** (`车票票`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cpp.sgmodule`
- **Craft** (`Craft`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/craft.sgmodule`
- **天天跳绳去广告** (`天天跳绳去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CrazyRope_remove_ads.sgmodule`
- **crunchyroll** (`crunchyroll`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/crunchyroll.sgmodule`
- **汇率·加密货币** (`汇率·加密货币`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/crypto.sgmodule`
- **CSDN** (`CSDN`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/csdn.sgmodule`
- **南网在线去广告** (`南网在线去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CSG_remove_ads.sgmodule`
- **才士题库** (`才士题库`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cstk.sgmodule`
- **长图拼接** (`长图拼接`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ctpj.sgmodule`
- **携程旅行去广告** (`Ctrip.fmz200`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Ctrip.fmz200.sgmodule`
- **携程** (`携程`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ctrip.sgmodule`
- **Cubox** (`Cubox`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cubox.sgmodule`
- **Currency** (`Currency`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/currency.sgmodule`
- **长相思** (`长相思`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/cxs.sgmodule`
- **查妆妆** (`查妆妆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/czz.sgmodule`
- **达达骑士版** (`达达骑士版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dadariderversion.sgmodule`
- **大蓝鲸** (`大蓝鲸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dalanjing.sgmodule`
- **大麦** (`大麦`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/damai-2.sgmodule`
- **大麦 去广告** (`DaMai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DaMai.sgmodule`
- **蛋啵** (`蛋啵`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/danbo.sgmodule`
- **当当网** (`当当网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dangdang.sgmodule`
- **当当阅读** (`当当阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dangdangreading.sgmodule`
- **当燃** (`当燃`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dangran.sgmodule`
- **到梦空间** (`到梦空间`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/daomengkongjian.sgmodule`
- **darkroom** (`darkroom`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/darkroom.sgmodule`
- **大师兄** (`大师兄`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dashixiong.sgmodule`
- **大师兄净化[墨鱼版]** (`大师兄影视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DaShiXiongAds.sgmodule`
- **大姨妈月经期助手去广告** (`大姨妈月经期助手去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Dayima_remove_ads.sgmodule`
- **Day One** (`Day One`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dayone.sgmodule`
- **倒数日** (`倒数日`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/daysmatter.sgmodule`
- **大智慧** (`大智慧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dazhihui.sgmodule`
- **懂车帝** (`懂车帝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dcar.sgmodule`
- **电池管家** (`电池管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dcgj.sgmodule`
- **多彩相册** (`多彩相册`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dcxc.sgmodule`
- **叮叮水印相机** (`叮叮水印相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ddsyxj.sgmodule`
- **DeepFaker换脸** (`DeepFaker换脸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/deepfaker.sgmodule`
- **开发示例@${env}** (`开发示例@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/demo-tpl.sgmodule`
- **开发示例@prod** (`开发示例@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/demo.sgmodule`
- **得物去广告** (`得物去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DeWu.sgmodule`
- **倒放挑战** (`倒放挑战`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dftz.sgmodule`
- **电工计算器** (`电工计算器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dgjsj.sgmodule`
- **电E宝** (`电E宝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dianebao.sgmodule`
- **电视家** (`电视家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dianshijia.sgmodule`
- **电影猎手** (`电影猎手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dianyinglieshou.sgmodule`
- **叮嗒出行** (`叮嗒出行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dida.sgmodule`
- **嘀嗒出行** (`嘀嗒出行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/didachuxing.sgmodule`
- **滴答出行去广告** (`滴答出行去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DidaPincheTaxi_remove_ads.sgmodule`
- **滴滴出行 · 广告过滤** (`滴滴出行 · 广告过滤`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/didi-adblock-lite.sgmodule`
- **滴滴出行 去广告** (`DiDi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DiDi.sgmodule`
- **滴滴青桔** (`滴滴青桔`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/didibike.sgmodule`
- **滴滴代驾** (`滴滴代驾`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dididaijia.sgmodule`
- **低端影视** (`低端影视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/diduanyingshi.sgmodule`
- **数字心动去广告** (`数字心动去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DigitalHeartbeat_remove_ads.sgmodule`
- **盯盯拍** (`盯盯拍`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dingdingpai.sgmodule`
- **叮咚买菜** (`叮咚买菜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dingdongmaicai-2.sgmodule`
- **叮咚买菜 去广告** (`DingDongMaiCai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DingDongMaiCai.sgmodule`
- **钉钉** (`钉钉`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dingtalk.sgmodule`
- **丁香医生** (`丁香医生`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dingxiangdoctor.sgmodule`
- **丁香园** (`丁香园`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dingxiangyuan.sgmodule`
- **外链中转页 · 自动直跳** (`外链中转页 · 自动直跳`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/direct-link.sgmodule`
- **DisneyPlus** (`DisneyPlus`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/disney-2-2.sgmodule`
- **Disney Override** (`Disney Override`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/disney-2.sgmodule`
- **🍟 Fries: Disney+ β** (`🍟 Fries: Disney+ β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/disney-beta.sgmodule`
- **🍟 Fries: Disney+** (`🍟 Fries: Disney+`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/disney.sgmodule`
- **DJ多多去广告** (`DjDuoDuo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DjDuoDuo.sgmodule`
- **DJ多多去广告** (`DJ多多去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DjDuoDuo_remove_ads.sgmodule`
- **大疆商城** (`大疆商城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/djistore.sgmodule`
- **iDaily净化[墨鱼版]** (`DLabel`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DLabelAds.sgmodule`
- **DLabel云标签** (`DLabel云标签`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dlabelcloudtag.sgmodule`
- **dlm** (`dlm`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dlm.sgmodule`
- **达美乐匹萨** (`达美乐匹萨`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dml.sgmodule`
- **🍟 Fries: 🌐 DNS enhanced (Optimized)** (`🍟 Fries: 🌐 DNS enhanced (Optimized)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dns-3.sgmodule`
- **DNS Fake All IP** (`DNS Fake All IP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dns-fake-all-ip.sgmodule`
- **Fake IP for gstatic** (`Fake IP for gstatic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dns-fake-ip-gstatic.sgmodule`
- **DNS Fake No IP** (`DNS Fake No IP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dns-fake-no-ip.sgmodule`
- **Ali-DoQ** (`Ali-DoQ`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dns-quic.sgmodule`
- **DNSPod-DoH** (`DNSPod-DoH`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dnspod-doh.sgmodule`
- **DNS 清理缓存** (`DNS 清理缓存`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dnsrefresh.sgmodule`
- **WPS稻壳会员** (`WPS稻壳会员`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/doc.sgmodule`
- **Documents** (`Documents`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/documents.sgmodule`
- **Dofm** (`Dofm`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dofm.sgmodule`
- **DOH** (`DOH`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/doh.sgmodule`
- **Surge域名规则采集器** (`Surge域名规则采集器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/domaincollector.sgmodule`
- **东方财富** (`东方财富`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dongfangcaifu.sgmodule`
- **动画疯** (`动画疯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/donghuafeng.sgmodule`
- **动卡空间** (`动卡空间`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dongkakongjian.sgmodule`
- **豆瓣影视** (`豆瓣影视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/douban-2.sgmodule`
- **豆瓣移动网页版去广告+快捷观影[墨鱼版]** (`豆瓣网页`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Douban-3.sgmodule`
- **豆瓣开屏广告过滤** (`豆瓣开屏广告过滤`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/douban-splash-adblock.sgmodule`
- **豆瓣** (`豆瓣`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DouBan.sgmodule`
- **豆瓣阅读去广告** (`豆瓣阅读去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DoubanRead_remove_ads.sgmodule`
- **豆瓣电影移动版网页优化** (`豆瓣电影移动版网页优化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/doubanwebsite.sgmodule`
- **抖音 去广告** (`Douyin_HK`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Douyin_HK.sgmodule`
- **斗鱼直播** (`斗鱼直播`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/douyulive.sgmodule`
- **Drafts** (`Drafts`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/drafts.sgmodule`
- **番茄小说去广告** (`番茄小说去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DragonRead.sgmodule`
- **DREAME去广告** (`DREAME去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DREAME_remove_ads.sgmodule`
- **Dr.Peng** (`Dr.Peng`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/drpeng.sgmodule`
- **读书笔记** (`读书笔记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dsbj.sgmodule`
- **大神水印** (`大神水印`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dssy.sgmodule`
- **倒数鸭** (`倒数鸭`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dsy.sgmodule`
- **双出口 IP 面板** (`双出口 IP 面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dual-ip.sgmodule`
- **🍿️ DualSubs: ▶️ YouTube** (`DualSubs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-2.sgmodule`
- **🍿️ DualSubs: TV & Fitness 兼容模式 β** (`🍿️ DualSubs: TV & Fitness 兼容模式 β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-apple-beta.sgmodule`
- **🍿️ DualSubs: TV & Fitness 兼容模式** (`🍿️ DualSubs: TV & Fitness 兼容模式`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-apple.sgmodule`
- **🍿️ DualSubs: 🇳 Netflix** (`🍿️ DualSubs: 🇳 Netflix`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-netflix-test.sgmodule`
- **🍿️ DualSubs: 🎵 Spotify Transcripts β** (`🍿️ DualSubs: 🎵 Spotify Transcripts β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-spotify-transcripts-beta.sgmodule`
- **🍿️ DualSubs: 🎵 Spotify Transcripts** (`🍿️ DualSubs: 🎵 Spotify Transcripts`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-spotify-transcripts.sgmodule`
- **🍿️ DualSubs: 🎦 Universal 🔓** (`🍿️ DualSubs: 🎦 Universal 🔓`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-universal-mitm.sgmodule`
- **🍿️ DualSubs: ▶️ YouTube** (`🍿️ DualSubs: ▶️ YouTube`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs-youtube.sgmodule`
- **🍿️ DualSubs: 🎦 Streaming Media** (`🍿️ DualSubs: 🎦 Streaming Media`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dualsubs.sgmodule`
- **🍿️ DualSubs: 🎵 Spotify** (`🍿️ DualSubs: 🎵 Spotify`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DualSubs.Spotify.sgmodule`
- **🍿️ DualSubs: ▶️ YouTube** (`DualSubs for YouTube`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DualSubs.YouTube.sgmodule`
- **堆糖去广告** (`堆糖去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DuiTang_remove_ads.sgmodule`
- **多多视频** (`多多视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/duoduovideo.sgmodule`
- **朵朵校友圈** (`朵朵校友圈`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/duoduoxiuyuanquan.sgmodule`
- **多邻国解锁会员** (`Duolingo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Duolingo.sgmodule`
- **多漫** (`多漫`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/duoman.sgmodule`
- **DVD相机** (`DVD相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dvd.sgmodule`
- **丁香医考** (`丁香医考`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dxyk.sgmodule`
- **第一弹** (`第一弹`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dyd.sgmodule`
- **电音阁DJ解锁** (`电音阁DJ解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dygdj.sgmodule`
- **电子请柬制作** (`电子请柬制作`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/dzqj.sgmodule`
- **地震速报（中国地震台网）** (`地震速报（中国地震台网）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/earthquake-alert.sgmodule`
- **东方网** (`东方网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/eastday.sgmodule`
- **东财** (`eastmoney`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/eastmoney_splash_ad_block.sgmodule`
- **e充电去广告** (`e充电去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/EasyCharge_remove_ads.sgmodule`
- **ECOVACS HOME去广告** (`ECOVACS HOME去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/EcovacsHome_remove_ads.sgmodule`
- **e代驾** (`e代驾`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/edaijia.sgmodule`
- **EFEKT美易** (`EFEKT美易`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/efekt.sgmodule`
- **儿哥点点** (`儿哥点点`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/egdd.sgmodule`
- **Ego Reader** (`Ego Reader`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ego.sgmodule`
- **饿了么** (`饿了么`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/eleme.sgmodule`
- **ellabook** (`ellabook`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ellabook.sgmodule`
- **艺龙** (`艺龙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/elong.sgmodule`
- **艺龙旅行网** (`艺龙旅行网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/elongtravel.sgmodule`
- **Emby增强[墨鱼整理版]** (`Emby`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/EmbyPlugin.sgmodule`
- **emmo** (`emmo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/emmo.sgmodule`
- **Emote** (`Emote`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/emote.sgmodule`
- **Endel** (`Endel`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/endel.sgmodule`
- **Google 搜索自动翻页** (`Google 搜索自动翻页`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/endlessgoogle.sgmodule`
- **追更提醒** (`追更提醒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/episode-watch.sgmodule`
- **印象笔记** (`印象笔记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/evernote.sgmodule`
- **汇率显示面板** (`汇率显示面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/exchange-rates.sgmodule`
- **ASurge: Exclude CIDR** (`ASurge: Exclude CIDR`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/exclude-cidr.sgmodule`
- **萤石** (`萤石`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ezviz-2.sgmodule`
- **萤石云视频 去广告** (`Ezviz`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Ezviz.sgmodule`
- **fabulous** (`fabulous`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fabulous.sgmodule`
- **Facebook SDK 阻擋** (`Facebook SDK 阻擋`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/facebook-block-sdk.sgmodule`
- **Facebook** (`Facebook`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/facebook.sgmodule`
- **Faintv** (`Faintv`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/faintv.sgmodule`
- **IOS伪装影视APP净化[墨鱼版]** (`影视去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FakeiOSAds.sgmodule`
- **全家便利店** (`全家便利店`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/familymart.sgmodule`
- **樊登读书** (`樊登读书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fandengreading.sgmodule`
- **饭橘减肥** (`饭橘减肥`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fanju.sgmodule`
- **返利网** (`返利网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fanliwang.sgmodule`
- **帆书 去广告** (`FanShu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FanShu.sgmodule`
- **Fantastical** (`Fantastical`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fantastical.sgmodule`
- **一汽大众** (`一汽大众`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fawvw.sgmodule`
- **发现精彩** (`发现精彩`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/faxianjingcai.sgmodule`
- **丰巢去广告** (`丰巢去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FC_Box_remove_ads.sgmodule`
- **飞客茶馆** (`飞客茶馆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/feikechaguan.sgmodule`
- **飞猫管家** (`飞猫管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/feimaoguanjia.sgmodule`
- **分贝仪** (`分贝仪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fenbeiyi.sgmodule`
- **粉笔 去广告** (`FenBi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FenBi.sgmodule`
- **粉笔去广告** (`粉笔去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FenBi_remove_ads.sgmodule`
- **凤凰秀** (`凤凰秀`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fenghuangxiu.sgmodule`
- **分期乐** (`分期乐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fenqile.sgmodule`
- **摩天轮去广告** (`摩天轮去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FerrisWheel_remove_ads.sgmodule`
- **遠傳心生活自動簽到** (`遠傳心生活自動簽到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fet-checkin.sgmodule`
- **遠傳心生活取得 token** (`遠傳心生活取得 token`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fet-get-token.sgmodule`
- **Fi11 VIP 解锁** (`Fi11 VIP 解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fi11.sgmodule`
- **Fileball** (`Fileball`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fileball.sgmodule`
- **Fileball网盘挂载** (`Fileball网盘挂载`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Fileball_mount.sgmodule`
- **Filmix破解** (`Filmix破解`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/filmix-2.sgmodule`
- **Filmix 会员解锁** (`Filmix`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Filmix.sgmodule`
- **FilmNoir解锁内购** (`FilmNoir.Unlock.v2`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FilmNoir.Unlock.v2.sgmodule`
- **fimo** (`fimo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fimo.sgmodule`
- **华尔街见闻去广告** (`华尔街见闻去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FinanceNews_remove_ads.sgmodule`
- **app防火墙** (`app防火墙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/firewall.sgmodule`
- **疯狂背单词** (`疯狂背单词`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fkbdc.sgmodule`
- **浮现 Floaty 解锁 Pro** (`Floaty`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Floaty.sgmodule`
- **Flomo** (`Flomo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/flomo.sgmodule`
- **Flowkey钢琴** (`Flowkey钢琴`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/flowkey.sgmodule`
- **飞客去广告** (`飞客去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FlyerTea_remove_ads.sgmodule`
- **FitnessView** (`FitnessView`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fnv.sgmodule`
- **Follow每日签到** (`Follow每日签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FollowRSS_checkin.sgmodule`
- **FoMz** (`FoMz`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fomz.sgmodule`
- **Foodie去广告** (`Foodie去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Foodie_remove_ads.sgmodule`
- **Forward 订阅转发** (`Forward`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Forward.sgmodule`
- **盒马** (`盒马`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Freshippo.sgmodule`
- **🍟 Fries: 🔓 MitM** (`🍟 Fries: 🔓 MitM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fries-mitm.sgmodule`
- **🍟 Fries: ♪ TikTok β** (`🍟 Fries: ♪ TikTok β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fries-tiktok-beta.sgmodule`
- **🍟 Fries: ♪ TikTok** (`🍟 Fries: ♪ TikTok`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fries-tiktok.sgmodule`
- **🍟 Fries: 💬 WeChat β** (`🍟 Fries: 💬 WeChat β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fries-wechat-beta.sgmodule`
- **🍟 Fries: 💬 WeChat** (`🍟 Fries: 💬 WeChat`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fries-wechat.sgmodule`
- **FuckADS** (`FuckADS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FuckADS.sgmodule`
- **Functionstatus** (`Functionstatus`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/functionstatus.sgmodule`
- **风行网** (`风行网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/funshion.sgmodule`
- **FutaDNS (futa.gg)** (`FutaDNS (futa.gg)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/futadns.sgmodule`
- **富途牛牛** (`富途牛牛`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/futuniuniu.sgmodule`
- **福享太平** (`福享太平`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fuxiangtaiping.sgmodule`
- **复游会微信小程序** (`复游会微信小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fuyouhui.sgmodule`
- **飞鱼计划** (`飞鱼计划`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fyjh.sgmodule`
- **翻译全能王** (`翻译全能王`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/fyqnw.sgmodule`
- **广汽本田** (`广汽本田`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gachonda.sgmodule`
- **广汽传祺** (`广汽传祺`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gactrumpchi.sgmodule`
- **Game Console SNAT** (`Game Console SNAT`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gamemode.sgmodule`
- **游民星空** (`游民星空`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gamersky.sgmodule`
- **游戏时光** (`游戏时光`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gametime.sgmodule`
- **赶集网** (`赶集网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ganji.sgmodule`
- **稿定设计去广告** (`稿定设计去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GaoDing_remove_ads.sgmodule`
- **高铁管家** (`高铁管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gaotieguanjia.sgmodule`
- **今日油价** (`今日油价`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gasolineprice.sgmodule`
- **油价面板** (`油价面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gasolinepricepanel.sgmodule`
- **工地记工** (`工地记工`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gdrj.sgmodule`
- **🍟 Fries: 🌐 General Enhanced β** (`🍟 Fries: 🌐 General Enhanced β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/general-mac-beta.sgmodule`
- **🍟 Fries: 🌐 General Enhanced** (`🍟 Fries: 🌐 General Enhanced`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/general-mac.sgmodule`
- ** Response Geo Services to 🇦🇺AU** (` Response Geo Services to 🇦🇺AU`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-au.sgmodule`
- ** Response Geo Services to 🇨🇳CN** (` Response Geo Services to 🇨🇳CN`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-cn.sgmodule`
- ** Response Geo Services to 🇭🇰HK** (` Response Geo Services to 🇭🇰HK`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-hk.sgmodule`
- ** Response Geo Services to 🇯🇵JP** (` Response Geo Services to 🇯🇵JP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-jp.sgmodule`
- ** Response Geo Services to 🇹🇼TW** (` Response Geo Services to 🇹🇼TW`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-tw.sgmodule`
- ** Response Geo Services to 🇬🇧UK** (` Response Geo Services to 🇬🇧UK`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-uk.sgmodule`
- ** Redirect Geo Services to 🇺🇸US** (` Redirect Geo Services to 🇺🇸US`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services-us.sgmodule`
- ** Response Geo Services to 🇺🇸US** (` Response Geo Services to 🇺🇸US`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geo-services.sgmodule`
- **Geocaching 助手** (`Geocaching 助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/geocaching-helper.sgmodule`
- **中国电信 Cookie** (`中国电信 Cookie`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/get-10000-cookie.sgmodule`
- **京东 WSKEY** (`京东 WSKEY`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/get-jd-wskey.sgmodule`
- **Get Cookies** (`Get Cookies`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/getcookies.sgmodule`
- **瓜瓜龙启蒙** (`瓜瓜龙启蒙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gglqm.sgmodule`
- **av杀手-看脚本内注释** (`av杀手-看脚本内注释`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ghs-surge.sgmodule`
- **稿好作文** (`稿好作文`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ghzw.sgmodule`
- **金立 (Gionee)** (`金立 (Gionee)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gionee.sgmodule`
- **GitHub 429 繁中修复** (`GitHub 429 繁中修复`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/github-429-zh-hant.sgmodule`
- **GitHub Private Access** (`GitHub Private Access`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/github-private-repo.sgmodule`
- **GitHub Raw 走 CDN** (`GitHub`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GitHub.sgmodule`
- **Github Private** (`Github Private`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/githubprivate.sgmodule`
- **全局Github加速访问** (`全局Github加速访问`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gitproxy.sgmodule`
- **高级恋爱话术** (`高级恋爱话术`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gjlahs.sgmodule`
- **GLaDOS** (`GLaDOS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GLaDOS.sgmodule`
- **全球购骑士卡** (`全球购骑士卡`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/globalshoppingknightcard.sgmodule`
- **环球网** (`环球网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/globaltimes.sgmodule`
- **Go.com** (`Go.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/go-com.sgmodule`
- **出门天气卡** (`出门天气卡`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/going-out-weather.sgmodule`
- **国美电器** (`国美电器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gomeappliances.sgmodule`
- **公考雷达** (`公考雷达`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gongkaoleida.sgmodule`
- **工时记录** (`工时记录`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gongshijilu.sgmodule`
- **闲鱼 去广告** (`Goofish`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Goofish.sgmodule`
- **Google Rewrite** (`Google Rewrite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-2-2.sgmodule`
- **Google重定向** (`Google重定向`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-3.sgmodule`
- **ASurge: 谷歌中国重定向** (`ASurge: 谷歌中国重定向`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-cn.sgmodule`
- **Google Search Cleanup** (`Google Search Cleanup`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-cleanup.sgmodule`
- **Google Search redirect CN to COM** (`Google Search redirect CN to COM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-cn-to-com.sgmodule`
- **Google Search for abbr: www.abbreviations.com** (`Google Search for abbr: www.abbreviations.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-abbr.sgmodule`
- **Google Search for amap: www.amap.com** (`Google Search for amap: www.amap.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-amap.sgmodule`
- **Google Search for bd: www.baidu.com** (`Google Search for bd: www.baidu.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-bd.sgmodule`
- **Google Search for bdm: map.baidu.com** (`Google Search for bdm: map.baidu.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-bdm.sgmodule`
- **Google Search for bing: www.bing.com** (`Google Search for bing: www.bing.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-bing.sgmodule`
- **Google Search for \: DuckDuckGo I'm feeling lucky** (`Google Search for \: DuckDuckGo I'm feeling lucky`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ddg-backslash.sgmodule`
- **Google Search for !: DuckDuckGo Bangs** (`Google Search for !: DuckDuckGo Bangs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ddg-bangs.sgmodule`
- **Google Search for ddg: www.duckduckgo.com** (`Google Search for ddg: www.duckduckgo.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ddg.sgmodule`
- **Google Search for gm: www.google.com/maps/** (`Google Search for gm: www.google.com/maps/`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-gm.sgmodule`
- **Google Search for g: www.google.com** (`Google Search for g: www.google.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-google.sgmodule`
- **Google Search for gt: translate.google.com** (`Google Search for gt: translate.google.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-gt.sgmodule`
- **Google Search for hilton: www.hilton.com/en/** (`Google Search for hilton: www.hilton.com/en/`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-hilton.sgmodule`
- **Google Search for hiltonzh: www.hilton.com/zh-hans/** (`Google Search for hiltonzh: www.hilton.com/zh-hans/`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-hiltonzh.sgmodule`
- **Google Search for ikea: www.ikea.cn** (`Google Search for ikea: www.ikea.cn`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ikea.sgmodule`
- **Google Search for ipinfo: ipinfo.io** (`Google Search for ipinfo: ipinfo.io`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ipinfo.sgmodule`
- **Google Search for IP.SB** (`Google Search for IP.SB`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ipsb.sgmodule`
- **Google Search for jd: search.jd.com** (`Google Search for jd: search.jd.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-jd.sgmodule`
- **Google Search for jdo: order.jd.com** (`Google Search for jdo: order.jd.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-jdo.sgmodule`
- **Google Search for jisho: jisho.org** (`Google Search for jisho: jisho.org`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-jisho.sgmodule`
- **Google Search for marriott: www.marriott.com** (`Google Search for marriott: www.marriott.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-marriott.sgmodule`
- **Google Search for marriottcn: www.marriott.com.cn** (`Google Search for marriottcn: www.marriott.com.cn`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-marriottcn.sgmodule`
- **Google Search for ojad: www.gavo.t.u-tokyo.ac.jp/ojad/** (`Google Search for ojad: www.gavo.t.u-tokyo.ac.jp/ojad/`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-ojad.sgmodule`
- **Google Search for pkgs: pkgs.org/search/** (`Google Search for pkgs: pkgs.org/search/`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-pkgs.sgmodule`
- **Google Search for pkgsdl: pkgs.org/download/** (`Google Search for pkgsdl: pkgs.org/download/`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-pkgsdl.sgmodule`
- **Google Search for tb: s.taobao.com** (`Google Search for tb: s.taobao.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-tb.sgmodule`
- **Google Search for tm: s.taobao.com** (`Google Search for tm: s.taobao.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-tm.sgmodule`
- **Google Search for xhs: www.xiaohongshu.com** (`Google Search for xhs: www.xiaohongshu.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-xhs.sgmodule`
- **Google Search for yahoo: search.yahoo.com** (`Google Search for yahoo: search.yahoo.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-yahoo.sgmodule`
- **Google Search for yp: www.xiaomiyoupin.com** (`Google Search for yp: www.xiaomiyoupin.com`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-yp.sgmodule`
- **Google Search for zdic: www.zdic.net** (`Google Search for zdic: www.zdic.net`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-search-for-zdic.sgmodule`
- **Google Simplify URL** (`Google Simplify URL`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/google-simplify-url.sgmodule`
- **Google** (`Google`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Google.sgmodule`
- **Google人机** (`Google人机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GoogleCAPTCHA.sgmodule`
- **GoogleCN2COM** (`GoogleCN2COM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/googlecn2com.sgmodule`
- **购物党** (`购物党`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gouwudang.sgmodule`
- **勾正数据（GozenData）** (`勾正数据（GozenData）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gozendata.sgmodule`
- **过期啦** (`过期啦`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gql.sgmodule`
- **grammarly** (`grammarly`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/grammarly.sgmodule`
- **国双 (Gridsum)** (`国双 (Gridsum)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gridsum.sgmodule`
- **grow** (`grow`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/grow.sgmodule`
- **古诗词大全** (`古诗词大全`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gscdq.sgmodule`
- **故事飞船** (`故事飞船`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gsfc.sgmodule`
- **gsonhub@prod的脚本v=egfr** (`gsonhub@prod的脚本v=egfr`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gsonhub.sgmodule`
- **挂号网（微医）** (`挂号网（微医）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guahaowangweiyi.sgmodule`
- **怪兽充电** (`怪兽充电`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guaishouchongdian.sgmodule`
- **广州地铁乘车码** (`广州地铁乘车码`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guangzhoumetroqrcode.sgmodule`
- **广州农商银行** (`广州农商银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guangzhoururalcommercialbank.sgmodule`
- **冠寓** (`冠寓`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guanyu.sgmodule`
- **GUGA一超级白板** (`GUGA一超级白板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guga.sgmodule`
- **盖得排行去广告** (`盖得排行去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GuideRank_remove_ads.sgmodule`
- **GuitarTuner** (`GuitarTuner`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guitartuner.sgmodule`
- **国泰君安** (`国泰君安`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/guotaijunan.sgmodule`
- **格至日记** (`格至日记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/gzrj.sgmodule`
- **哈富证券** (`哈富证券`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hafusecurities.sgmodule`
- **海尔服务小程序** (`海尔服务小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haierservice.sgmodule`
- **海角视频解锁VIP** (`海角视频解锁VIP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haijiao.sgmodule`
- **海马爸比** (`海马爸比`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haimababi.sgmodule`
- **海豚优惠** (`海豚优惠`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haitunyouhui.sgmodule`
- **嗨学** (`嗨学`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haixue.sgmodule`
- **杭州公交** (`杭州公交`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hangzhoubus.sgmodule`
- **杭州市民** (`杭州市民`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hangzhoucitizen.sgmodule`
- **韩剧TV** (`韩剧TV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hanjutv.sgmodule`
- **Hao123** (`Hao123`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hao123.sgmodule`
- **好好住** (`好好住`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haohaozhu.sgmodule`
- **好奇心日报** (`好奇心日报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haoqixindaily.sgmodule`
- **好型体重秤** (`好型体重秤`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haoxingtizhongcheng.sgmodule`
- **好游快爆** (`好游快爆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/haoyoukuaibao.sgmodule`
- **Happy:Days** (`Happy:Days`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/happydays.sgmodule`
- **Harness Enhance** (`Harness Enhance`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/harness-enhance.sgmodule`
- **汉堡儿童故事** (`汉堡儿童故事`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hbetgs.sgmodule`
- **海报工厂** (`海报工厂`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hbgc.sgmodule`
- **烘焙小屋** (`烘焙小屋`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hbxw.sgmodule`
- **小睡眠去广告** (`小睡眠去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HeartideBrainWave_remove_ads.sgmodule`
- **和风天气** (`和风天气`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hefengweather.sgmodule`
- **黑料不打烊净化** (`黑料不打烊净化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/heiliao-adblock.sgmodule`
- **合利宝展业通** (`合利宝展业通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/helibaozhanyetong.sgmodule`
- **哈啰净化** (`哈罗`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/helloobike.sgmodule`
- **横店电影小程序** (`横店电影小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hengdiancinema.sgmodule`
- **和讯网** (`和讯网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hexun.sgmodule`
- **Hide VPN Icon** (`Hide VPN Icon`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hide-vpn-icon-4.sgmodule`
- **ASurge: iOS Hide VPN Icon** (`ASurge: iOS Hide VPN Icon`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hide-vpn-icon.sgmodule`
- **HiFini签到** (`HiFini签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hifini.sgmodule`
- **希尔顿** (`希尔顿`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hilton.sgmodule`
- **喜马拉雅去广告** (`喜马拉雅去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HimalayaFM.sgmodule`
- **皮樂今天翻車了嗎** (`皮樂今天翻車了嗎`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hiraku-info.sgmodule`
- **历史上的今天** (`历史上的今天`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/histoday.sgmodule`
- **Historical Price** (`Historical Price`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/historical-price-2.sgmodule`
- **历史价格** (`历史价格`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/historyprice-2.sgmodule`
- **京东历史价格** (`京东历史价格`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HistoryPrice.sgmodule`
- **香港抖音去广告** (`香港抖音去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HKDouYin_remove_ads.sgmodule`
- **慧考智学** (`慧考智学`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hkzx.sgmodule`
- **换脸 AI黑科技** (`换脸 AI黑科技`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hlai.sgmodule`
- **婚礼精选** (`婚礼精选`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hljx.sgmodule`
- **活力伊利签到** (`活力伊利签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hlyl-surge.sgmodule`
- **王者营地 去广告** (`HOK_GameHelper`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HOK_GameHelper.sgmodule`
- **红版报** (`红版报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hongbanbao.sgmodule`
- **红果短剧去广告** (`红果短剧去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HongGuo.sgmodule`
- **Hong Kong Toolbar去广告** (`Hong Kong Toolbar去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HongKongToolbar_remove_ads.sgmodule`
- **崩坏3** (`崩坏3`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/honkaiimpact3.sgmodule`
- **今日平台热榜** (`今日平台热榜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hotoday.sgmodule`
- **汇丰汇选** (`汇丰汇选`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hsbcselect.sgmodule`
- **好事发生** (`好事发生`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hsfs.sgmodule`
- **海豚儿童英语** (`海豚儿童英语`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/htetyy.sgmodule`
- **海豚记账本** (`海豚记账本`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/htjzb.sgmodule`
- **🍟 Fries: 🚫 Block HTTPDNS β** (`🍟 Fries: 🚫 Block HTTPDNS β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/httpdns-block-beta.sgmodule`
- **🍟 Fries: 🚫 Block HTTPDNS** (`🍟 Fries: 🚫 Block HTTPDNS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/httpdns-block.sgmodule`
- **HTTPDNS拦截器** (`HTTPDNS拦截器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HTTPDNSGuard.sgmodule`
- **HTTPS抓包** (`HTTPS抓包`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/https.sgmodule`
- **华宝智投** (`华宝智投`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huabaozhitou.sgmodule`
- **华彩生活** (`华彩生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huacaishenghuo.sgmodule`
- **黄豆短剧VIP解锁** (`黄豆短剧VIP解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huangdou.sgmodule`
- **黄果短剧去广告** (`黄果短剧去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huangguo.sgmodule`
- **黄油相机** (`黄油相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huangyouxiangji.sgmodule`
- **幻宇星球 VIP 解锁** (`幻宇星球 VIP 解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huanyu.sgmodule`
- **花生地铁** (`花生地铁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huashengditie.sgmodule`
- **华盛通** (`华盛通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huashengtong.sgmodule`
- **画世界** (`画世界`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huashijie.sgmodule`
- **Huawei AspiegelBot** (`Huawei AspiegelBot`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huaweiaspiegelbot.sgmodule`
- **华为商城** (`华为商城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huaweistore.sgmodule`
- **花小猪** (`花小猪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huaxiaozhu.sgmodule`
- **华住会** (`华住会`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huazhuclub.sgmodule`
- **互传** (`互传`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huchuan.sgmodule`
- **汇付天下** (`汇付天下`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huifuworld.sgmodule`
- **荟聚动漫** (`荟聚动漫`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huijudongmanads.sgmodule`
- **沪江网校** (`沪江网校`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hujiangonlineschool.sgmodule`
- **湖南卫视** (`湖南卫视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hunantv.sgmodule`
- **火猫** (`火猫`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huomao.sgmodule`
- **虎扑去广告** (`虎扑去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HuPu.sgmodule`
- **虎嗅去广告** (`虎嗅去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Huxiu_remove_ads.sgmodule`
- **虎牙直播** (`虎牙直播`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/huyalive.sgmodule`
- **幻休** (`幻休`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hx.sgmodule`
- **Lungy:呼吸练习** (`Lungy:呼吸练习`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hxlx.sgmodule`
- **呼吸 小组件** (`呼吸 小组件`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hxxzj.sgmodule`
- **hyperweb** (`hyperweb`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hyperweb.sgmodule`
- **幻影相册** (`幻影相册`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hyxc.sgmodule`
- **绘影字幕** (`绘影字幕`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hyzm.sgmodule`
- **汇中考** (`汇中考`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/hzk.sgmodule`
- **i3** (`i3`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/i3.sgmodule`
- **工商银行** (`工商银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/icbc.sgmodule`
- **工银E生活** (`工银E生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/icbcelife.sgmodule`
- **工银e生活小程序** (`工银e生活小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/icbcelifeminiprogram.sgmodule`
- **iCloud Contacts Drop Non-Existent Domains** (`iCloud Contacts Drop Non-Existent Domains`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/icloud-contacts-drop-nx-domains.sgmodule`
- **iconKiller** (`iconKiller`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iconkiller.sgmodule`
- **iDaily净化[墨鱼版]** (`iDaily`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iDailyAds.sgmodule`
- **凤凰新闻去广告** (`凤凰新闻去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ifengNews_remove_ads.sgmodule`
- **同花顺** (`同花顺`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ifind.sgmodule`
- **讯飞** (`讯飞`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iflytek.sgmodule`
- **讯飞输入法** (`讯飞输入法`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iflytekinputmethod.sgmodule`
- **iKuuu 每日签到** (`iKuuu 每日签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ikuuu.sgmodule`
- **i Love PDF** (`i Love PDF`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ilovepdf.sgmodule`
- **imageX-Ai绘画** (`imageX-Ai绘画`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/imagex.sgmodule`
- **小象超市去广告** (`小象超市去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iMaiCai_remove_ads.sgmodule`
- **imChat test** (`imChat test`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/imcaht.sgmodule`
- **Imgur Direct Link** (`Imgur Direct Link`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/imgur-direct-link.sgmodule`
- **imuseum** (`imuseum`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/imuseum.sgmodule`
- **兴业银行** (`兴业银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/industrialbank.sgmodule`
- **映客直播** (`映客直播`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/inkelive.sgmodule`
- **ins社区** (`ins社区`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ins.sgmodule`
- **insav** (`insav`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/insav-tv.sgmodule`
- **invideo** (`invideo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/invideo.sgmodule`
- **IP-Check** (`IP-Check`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ip-check.sgmodule`
- **面板-节点信息** (`面板-节点信息`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ip-info.sgmodule`
- **IP纯净度，AI流媒体解锁** (`IP纯净度，AI流媒体解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ip-quality.sgmodule`
- **IPA应用辅助安装器** (`IPA应用辅助安装器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ipa-install.sgmodule`
- **IPA Manager** (`IPAManager`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IPAManager.sgmodule`
- **应用安装** (`应用安装`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ipatool-2.sgmodule`
- **IPA工具箱助手** (`IPA工具箱助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IPATool.sgmodule`
- **iPhone/iPad 直營店庫存檢查** (`iPhone/iPad 直營店庫存檢查`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iphone-check-store.sgmodule`
- **iPhone/iPad 直營店庫存檢查 - 獲得機型代碼** (`iPhone/iPad 直營店庫存檢查 - 獲得機型代碼`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iphone-get-model.sgmodule`
- **网络IP信息** (`网络IP信息`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ipinfo.sgmodule`
- **IP 纯净度 · IPPure** (`IP 纯净度 · IPPure`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ippure-surge.sgmodule`
- **IP纯净度** (`IP纯净度`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ippurity.sgmodule`
- **IPv6** (`IPv6`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ipv6.sgmodule`
- **爱奇艺签到** (`爱奇艺签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iqiyi-3-2.sgmodule`
- **爱奇艺** (`爱奇艺`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IQIYI.sgmodule`
- **爱奇艺体育 去广告** (`IQIYI_Ssports`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IQIYI_Ssports.sgmodule`
- **掌阅去广告** (`掌阅去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iReader_remove_ads.sgmodule`
- **天气预报去广告** (`天气预报去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iReaderCityWeather_remove_ads.sgmodule`
- **得间小说去广告** (`得间小说去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iReaderDejian_remove_ads.sgmodule`
- ** iRingo: 🗺️ MapKit (Rewrite)** (` iRingo: 🗺️ MapKit (Rewrite)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-mapkit-rewrite.sgmodule`
- ** iRingo: 🗺️ Maps** (` iRingo: 🗺️ Maps`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-maps.sgmodule`
- ** iRingo: 📰 News** (` iRingo: 📰 News`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-news.sgmodule`
- ** iRingo: ⭕ Siri** (` iRingo: ⭕ Siri`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-siri.sgmodule`
- ** iRingo: ✈ TestFlight** (` iRingo: ✈ TestFlight`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-testflight-2-2.sgmodule`
- **TestFlight · 区域与通用应用（iRingo）** (`TestFlight · 区域与通用应用（iRingo）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-testflight-2.sgmodule`
- ** iRingo: 📺 TV app** (` iRingo: 📺 TV app`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-tv.sgmodule`
- ** iRingo: 🌤 WeatherKit (Rewrite)** (` iRingo: 🌤 WeatherKit (Rewrite)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iringo-weatherkit-rewrite.sgmodule`
- ** iRingo: 📍 Location** (`iRingo.Location.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iRingo.Location.Native-2.sgmodule`
- ** iRingo: 📍 Location** (` iRingo: 📍 Location`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iRingo.Location.Native.sgmodule`
- ** iRingo: 🌤 WeatherKit** (`WeatherKit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iRingo.WeatherKit.sgmodule`
- **iRingo: WeatherKit** (`iRingo_WeatherKit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iRingo_WeatherKit.sgmodule`
- **iScreen** (`iScreen`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iscreen.sgmodule`
- **IT之家去广告** (`IT之家去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IThome_remove_ads.sgmodule`
- **iTunes** (`iTunes`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iTunes.sgmodule`
- **最美壁纸去广告** (`最美壁纸去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iWallBiZhi_remove_ads.sgmodule`
- **JavDB网页快捷看番[已失效]** (`JavDB网页`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JavDB.WebEnhance.sgmodule`
- **JAVHD解锁VIP** (`JAVHD解锁VIP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/javhd.sgmodule`
- **JD iOS Tasks&Cookies Module** (`JD iOS Tasks&Cookies Module`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jd-2.sgmodule`
- **JD BaiTiao** (`JD BaiTiao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jd-baitiao.sgmodule`
- **JD DailyBonus** (`JD DailyBonus`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jd-dailybonus.sgmodule`
- **京东比价Lite** (`京东比价Lite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jd-price-lite.sgmodule`
- **京东云无线宝** (`京东云无线宝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jdcloudwifidevice.sgmodule`
- **京东金融** (`京东金融`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jdfinance.sgmodule`
- **京东健康** (`京东健康`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jdhealth.sgmodule`
- **JD historical price** (`JD historical price`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jdhprice.sgmodule`
- **京东读书** (`京东读书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jdreading.sgmodule`
- **JD搜索广告再见** (`JD搜索广告再见`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jdsearch.sgmodule`
- **减脂食谱** (`减脂食谱`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jfsp.sgmodule`
- **建工计算器** (`建工计算器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jgjsq.sgmodule`
- **简讯** (`简讯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jianxun.sgmodule`
- **简影** (`简影`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jianying.sgmodule`
- **驾校一点通** (`驾校一点通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jiaxiaoyidiantong.sgmodule`
- **加油广东** (`加油广东`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jiayouguangdong.sgmodule`
- **世纪佳缘** (`世纪佳缘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jiayuandating.sgmodule`
- **jibjab** (`jibjab`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jibjab.sgmodule`
- **机场流量** (`机场流量`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jichang.sgmodule`
- **街电** (`街电`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jiedian.sgmodule`
- **界面新闻** (`界面新闻`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jiemiannews.sgmodule`
- **机核网** (`机核网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jihewang.sgmodule`
- **记乎** (`记乎`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jihu.sgmodule`
- **极简汇率解锁** (`极简汇率解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jijianhuilv.sgmodule`
- **金十** (`jin10`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jin10_splash_ad_block.sgmodule`
- **金十数据去广告** (`金十数据去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Jin10Data_remove_ads.sgmodule`
- **京东去广告与界面极致精简** (`京东去广告与界面极致精简`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JingDong.sgmodule`
- **京东外卖 去广告** (`JingdongWaimai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JingdongWaimai.sgmodule`
- **京喜** (`京喜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jingxi.sgmodule`
- **今日水印相机** (`今日水印相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jinrishuiyincamera.sgmodule`
- **今日头条** (`今日头条`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jinrongtoutiao.sgmodule`
- **韭菜公社** (`韭菜公社`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jiucaigongshe.sgmodule`
- **极简日记** (`极简日记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jjrj.sgmodule`
- **极简时钟** (`极简时钟`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jjsz.sgmodule`
- **尽简衣橱** (`尽简衣橱`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jjyc.sgmodule`
- **驾考宝典 去广告** (`驾考宝典 去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jkbd-noads.sgmodule`
- **捷停车签到** (`捷停车签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jparking.sgmodule`
- **解剖大师** (`解剖大师`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jpds.sgmodule`
- **金融界** (`金融界`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jrj.sgmodule`
- **精塾国学** (`精塾国学`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jsgx.sgmodule`
- **极速扫描仪** (`极速扫描仪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jssmy.sgmodule`
- **加藤视频** (`加藤视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jtsp.sgmodule`
- **句读** (`句读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/judou.sgmodule`
- **Jump去广告** (`Jump去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Jump_remove_ads.sgmodule`
- **简易表格** (`简易表格`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jybg.sgmodule`
- **九州短剧** (`九州短剧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/jzdj.sgmodule`
- **Safari Kagi 搜尋** (`Safari Kagi 搜尋`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kagi.sgmodule`
- **开练** (`开练`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kailian.sgmodule`
- **开拍** (`开拍`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kaipai.sgmodule`
- **开心拍** (`开心拍`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kaixinpai.sgmodule`
- **看东方（百视TV）** (`看东方（百视TV）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kandongfang.sgmodule`
- **看理想** (`看理想`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kanlixiang.sgmodule`
- **看天下** (`看天下`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kantianxia.sgmodule`
- **快对答案** (`快对答案`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kd.sgmodule`
- **金山文档 去广告** (`KDocs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KDocs.sgmodule`
- **帆书去广告** (`帆书去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KebidaDushu_remove_ads.sgmodule`
- **Keep** (`Keep`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Keep.sgmodule`
- **去除 keep 广告** (`去除 keep 广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/keepads.sgmodule`
- **可拍** (`可拍`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kepai.sgmodule`
- **酷狗铃声去广告** (`酷狗铃声去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KGRing_remove_ads.sgmodule`
- **kika** (`kika`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kika.sgmodule`
- **随手记去广告** (`随手记去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KingdeeMyMoney_remove_ads.sgmodule`
- **金山词霸** (`金山词霸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kingsoftpowerword.sgmodule`
- **金山系 (Kingsoft)** (`金山系 (Kingsoft)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kingsoftseries.sgmodule`
- **看剧学英语** (`看剧学英语`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kjxyy.sgmodule`
- **看理想VIP解锁** (`看理想VIP解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/klx-2.sgmodule`
- **酷狗音乐热歌榜** (`酷狗音乐热歌榜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/km.sgmodule`
- **Koan 提问日记** (`Koan 提问日记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/koan.sgmodule`
- **KocoWidgets** (`KocoWidgets`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kocowidgets.sgmodule`
- **KOOK去广告** (`KOOK去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KOOK_remove_ads.sgmodule`
- **口袋校园** (`口袋校园`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/koudaixiaoyuan.sgmodule`
- **卡片日记** (`卡片日记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kprj.sgmodule`
- **KTV@${env}** (`KTV@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ktv-tpl.sgmodule`
- **KTV@prod** (`KTV@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ktv.sgmodule`
- **酷6网** (`酷6网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ku6.sgmodule`
- **快递100** (`快递100`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuaidi100.sgmodule`
- **快懂百科** (`快懂百科`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuaidongbaike.sgmodule`
- **快对去广告** (`快对去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KuaiDuiZuoYe_remove_ads.sgmodule`
- **快看** (`快看`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuaikan.sgmodule`
- **快看漫画去广告** (`快看漫画去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KuaiKanComic_remove_ads.sgmodule`
- **快乐广播** (`快乐广播`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuaileguangbo.sgmodule`
- **kuaishou Rewrite** (`kuaishou Rewrite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuaishou-2.sgmodule`
- **快速问医生** (`快速问医生`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuaisuwenyisheng.sgmodule`
- **快压zip** (`快压zip`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuayazip.sgmodule`
- **酷狗音乐会员解锁** (`酷狗音乐会员解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kugou.sgmodule`
- **酷狗概念版去广告** (`酷狗概念版去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KuGouYouth_remove_ads.sgmodule`
- **库街区去广告** (`库街区去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KuroBBS_remove_ads.sgmodule`
- **酷我增强模组** (`酷我增强模组`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuwo.sgmodule`
- **酷我音乐** (`酷我音乐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuwomusic-2.sgmodule`
- **酷我音乐 去广告** (`KuwoMusic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KuwoMusic.sgmodule`
- **酷我会员** (`酷我会员`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/kuwovip.sgmodule`
- **快手 去广告** (`Kwai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Kwai.sgmodule`
- **快影去广告** (`快影去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KwaiVideoeditor_remove_ads.sgmodule`
- **咖映** (`咖映`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ky.sgmodule`
- **莱充** (`莱充`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/laichong.sgmodule`
- **来电** (`来电`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/laidian.sgmodule`
- **来疯** (`来疯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/laifeng.sgmodule`
- **徕卡水印相机** (`徕卡水印相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/laika.sgmodule`
- **拉卡拉** (`拉卡拉`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lakala.sgmodule`
- **蓝基因** (`蓝基因`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lanjiyin-2.sgmodule`
- **蓝基因医学** (`蓝基因医学`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lanjiyin.sgmodule`
- **懒人听书** (`懒人听书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lanrentingshu.sgmodule`
- **懒投资** (`懒投资`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lantouzi.sgmodule`
- **莱充充电签到** (`莱充充电签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lccd-surge.sgmodule`
- **律动鼓点舞** (`律动鼓点舞`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ldgdw.sgmodule`
- **乐堡潮玩馆小程序** (`乐堡潮玩馆小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lebaochaowanguan.sgmodule`
- **乐橙** (`乐橙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lecheng.sgmodule`
- **乐视** (`乐视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/leeco.sgmodule`
- **乐居** (`乐居`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/leju.sgmodule`
- **乐刻** (`乐刻`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/leke.sgmodule`
- **联想** (`联想`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lenovo.sgmodule`
- **联想至像打印** (`联想至像打印`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lenovoprint.sgmodule`
- **灵敢提词器** (`灵敢提词器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lgtcq.sgmodule`
- **灵敢足迹** (`灵敢足迹`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lgzj.sgmodule`
- **两步路** (`两步路`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/liangbulu.sgmodule`
- **猎聘** (`猎聘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/liepin.sgmodule`
- **生活指数定时提醒** (`生活指数定时提醒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lifeindex.sgmodule`
- **Lifeviewer** (`Lifeviewer`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lifeviewer.sgmodule`
- **lightroom** (`lightroom`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lightroom.sgmodule`
- **LINE 廣告阻擋** (`LINE 廣告阻擋`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/line-ad.sgmodule`
- **Line** (`Line`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/line.sgmodule`
- **linearitcurve** (`linearitcurve`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/linearitcurve.sgmodule`
- **LING Club-原菱菱邦** (`LING Club-原菱菱邦`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lingclub.sgmodule`
- **Lingokids** (`Lingokids`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lingokids.sgmodule`
- **Lingvist** (`Lingvist`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lingvist.sgmodule`
- **LinkedIn** (`LinkedIn`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/linkedin.sgmodule`
- **LinkWiFi** (`LinkWiFi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/linkwifi.sgmodule`
- **linxi** (`linxi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/linxi.sgmodule`
- **Listenify 增强** (`Listenify`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Listenify.sgmodule`
- **纷玩岛去广告** (`纷玩岛去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/LiveLab_remove_ads.sgmodule`
- **莉景天气** (`莉景天气`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ljtq.sgmodule`
- **流利说·阅读** (`流利说·阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lls.sgmodule`
- **Local-DNS-Mapping** (`Local-DNS-Mapping`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/local-dns-mapping-2.sgmodule`
- **Local Device Loopback** (`Local Device Loopback`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/localdeviceloopback.sgmodule`
- ** Modify Location Services to 🇺🇳I18N** (` Modify Location Services to 🇺🇳I18N`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/location-services-beta.sgmodule`
- **LocSim** (`LocSim`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/locsim.sgmodule`
- **lofter** (`lofter`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lofter.sgmodule`
- **掌上英雄联盟去广告** (`掌上英雄联盟去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/LOL_Bible_remove_ads.sgmodule`
- **Loon Redirect** (`Loon Redirect`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/loonredirect.sgmodule`
- **Lovekey键盘** (`Lovekey键盘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lovekey.sgmodule`
- **乐刷短剧** (`乐刷短剧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lsdj.sgmodule`
- **鲁班到家用户版** (`鲁班到家用户版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lubandaojia.sgmodule`
- **瑞幸咖啡去广告** (`瑞幸咖啡去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/LuckinCoffee.sgmodule`
- **洛丽塔 VIP 解锁** (`洛丽塔 VIP 解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/luolita.sgmodule`
- **罗森点点** (`罗森点点`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/luosendiandian.sgmodule`
- **lUV-万能小组件** (`lUV-万能小组件`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/luv.sgmodule`
- **旅法师营地** (`旅法师营地`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lvfashiyingdi.sgmodule`
- **旅途随身听** (`旅途随身听`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lvtusuishenting.sgmodule`
- **来音智能陪练** (`来音智能陪练`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ly.sgmodule`
- **Lycos** (`Lycos`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lycos.sgmodule`
- **录音机** (`录音机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lyj.sgmodule`
- **录音专业版** (`录音专业版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/lyzyb.sgmodule`
- **联掌门户去广告** (`联掌门户去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/LZMH_remove_ads.sgmodule`
- **m3u8** (`m3u8`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/m3u8.sgmodule`
- **MacKeeper** (`MacKeeper`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mackeeper.sgmodule`
- **macOS翻译** (`macOS翻译`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/macos-translate.sgmodule`
- **马达出行** (`马达出行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/madachuxing.sgmodule`
- **马蜂窝** (`马蜂窝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mafengwo-2.sgmodule`
- **马蜂窝 去广告** (`MaFengWo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MaFengWo.sgmodule`
- **买单吧** (`买单吧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/maidanba.sgmodule`
- **埋堆堆** (`埋堆堆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/maiduidui-2.sgmodule`
- **买单侠 去广告** (`MaiDuiDui`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MaiDuiDui.sgmodule`
- **脉脉** (`脉脉`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/maimai.sgmodule`
- **马卡龙玩图** (`马卡龙玩图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/makalongwantu.sgmodule`
- **Makeding (苏州思杰马克丁)** (`Makeding (苏州思杰马克丁)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/makeding.sgmodule`
- **妈妈网** (`妈妈网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mama.sgmodule`
- **妈妈网孕育** (`妈妈网孕育`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mamawangyunyu.sgmodule`
- **芒果TV** (`芒果TV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MangoTV.sgmodule`
- **漫画人** (`漫画人`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/manhuaren.sgmodule`
- **猫耳FM** (`猫耳FM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/maoerfm.sgmodule`
- **猫眼票房与影讯** (`猫眼票房与影讯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/maoyan-2.sgmodule`
- **猫眼** (`猫眼`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/maoyan.sgmodule`
- **马克水印相机去广告** (`马克水印相机去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/marki_remove_ads.sgmodule`
- **目标地图** (`目标地图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mbdt.sgmodule`
- **麥當勞取得 token** (`麥當勞取得 token`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mcdonalds-token.sgmodule`
- **麥當勞自動簽到（花費積分）** (`麥當勞自動簽到（花費積分）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mcdonalds-use-point.sgmodule`
- **麥當勞繞過版本檢查** (`麥當勞繞過版本檢查`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mcdonalds-version-bypass.sgmodule`
- **麥當勞自動簽到** (`麥當勞自動簽到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mcdonalds.sgmodule`
- **中国移动云盘 去广告** (`MCloud`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MCloud.sgmodule`
- **免耽漫画** (`免耽漫画`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mdmanhua.sgmodule`
- **谜底时钟** (`谜底时钟`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mdsz.sgmodule`
- **美柚** (`美柚`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeetYou.sgmodule`
- **美篇** (`美篇`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meipian.sgmodule`
- **每日精选** (`每日精选`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meirijingxuan.sgmodule`
- **每日优鲜** (`每日优鲜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meiriyouxian.sgmodule`
- **美食杰去广告** (`美食杰去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeiShiJie_remove_ads.sgmodule`
- **meistertask** (`meistertask`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meistertask.sgmodule`
- **美团 & 美团外卖** (`美团 & 美团外卖`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meituan-meituanwaimai.sgmodule`
- **美团** (`MeiTuan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeiTuan.sgmodule`
- **美团充电宝小程序** (`美团充电宝小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meituanpowerbank.sgmodule`
- **美团外卖 去广告** (`MeituanWaimai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeituanWaimai.sgmodule`
- **美团众包** (`美团众包`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meituanzhongbao.sgmodule`
- **美颜相机去广告** (`美颜相机去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeituMYXJ_remove_ads.sgmodule`
- **美图秀秀** (`美图秀秀`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meituxiuxiu.sgmodule`
- **美味不用等** (`美味不用等`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meiweibuyongdeng.sgmodule`
- **美丽修行去广告** (`美丽修行去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Meizhixiuxing_remove_ads.sgmodule`
- **魅族 (Meizu)** (`魅族 (Meizu)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/meizu.sgmodule`
- **MEMRISE** (`MEMRISE`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/memrise.sgmodule`
- **漫画台** (`漫画台`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mht.sgmodule`
- **秒拍** (`秒拍`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miaopai.sgmodule`
- **小喵看书去广告** (`小喵看书去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MiaoRead_remove_ads.sgmodule`
- **Microsoft** (`Microsoft`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/microsoft.sgmodule`
- **米读** (`米读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/midu.sgmodule`
- **咪咕视频** (`咪咕视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miguvideo-2.sgmodule`
- **咪咕视频 · 广告域名补充** (`咪咕视频 · 广告域名补充`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miguvideo-adblock-lite.sgmodule`
- **咪咕视频 去广告** (`MiguVideo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MiguVideo.sgmodule`
- **米家去广告** (`米家去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MiHome.sgmodule`
- **米游社 去广告** (`miHoYoBBS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miHoYoBBS.sgmodule`
- **米游社去广告** (`米游社去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miHoYoBBS_remove_ads.sgmodule`
- **MitM All Hostnames** (`MitM All Hostnames`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mimt-all-hostnames.sgmodule`
- **mindkit** (`mindkit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mindkit.sgmodule`
- **顺丰速运** (`顺丰速运`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mini-program-ddgksf2013.sgmodule`
- **App&小程序净化合集** (`App&小程序净化合集`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mini-program-fmz200.sgmodule`
- **MiniWatts 真实电池** (`MiniWatts 真实电池`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miniwatts-realbattery.sgmodule`
- **薄荷壁纸** (`薄荷壁纸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mint.sgmodule`
- **AV去广告** (`AV去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/missav.sgmodule`
- **MitM All** (`MitM All`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mitm-all.sgmodule`
- **ASurge: MitM** (`ASurge: MitM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mitm.sgmodule`
- **mix-camera** (`mix-camera`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mix-camera.sgmodule`
- **MIX** (`MIX`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mix.sgmodule`
- **梦剧场** (`梦剧场`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mjc.sgmodule`
- **面具公社** (`面具公社`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mjgs.sgmodule`
- **麦咭TV** (`麦咭TV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mjtv.sgmodule`
- **米克锁屏** (`米克锁屏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mksp.sgmodule`
- **漫客栈去广告** (`漫客栈去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MKZ_remove_ads.sgmodule`
- **肯德基去广告** (`肯德基去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-11.sgmodule`
- **腾讯视频去广告** (`腾讯视频去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-12.sgmodule`
- **麦当劳去广告** (`麦当劳去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-15.sgmodule`
- **实时油价** (`实时油价`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-16.sgmodule`
- **蜜雪冰城签到** (`蜜雪冰城签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-2.sgmodule`
- **节假日信息** (`节假日信息`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-20.sgmodule`
- **Apple证书屏蔽验证** (`Apple证书屏蔽验证`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-22.sgmodule`
- **Cloudflare 一键优选（预览版）** (`Cloudflare 一键优选（预览版）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-23.sgmodule`
- **地区节点综合排名** (`地区节点综合排名`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-24.sgmodule`
- **流媒体智能选点_优化版** (`流媒体智能选点_优化版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-25.sgmodule`
- **面板脚本修复合集** (`面板脚本修复合集`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-28.sgmodule`
- **京东比价** (`京东比价`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-29.sgmodule`
- **大众点评去广告** (`大众点评去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-4.sgmodule`
- **广告过滤整理** (`广告过滤整理`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-5.sgmodule`
- **WeChat优化** (`WeChat优化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-6.sgmodule`
- **捷停车去广告** (`捷停车去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module-7.sgmodule`
- **奶茶多合一签到** (`奶茶多合一签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/module.sgmodule`
- **萌娘百科去广告** (`萌娘百科去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MoeGirlWiki_remove_ads.sgmodule`
- **蘑菇街** (`蘑菇街`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mogustreet.sgmodule`
- **蘑菇租房** (`蘑菇租房`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/moguzufang.sgmodule`
- **MOJi辞書** (`MOJi辞書`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/moji.sgmodule`
- **墨迹天气** (`墨迹天气`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mojiweather.sgmodule`
- **mojo** (`mojo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mojo.sgmodule`
- **molycam** (`molycam`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/molycam.sgmodule`
- **Momo 每日簽到** (`Momo 每日簽到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/momo-checkin.sgmodule`
- **Mondly** (`Mondly`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mondly.sgmodule`
- **MoneyThings** (`MoneyThings`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/moneythings.sgmodule`
- **猫扑 (Mop)** (`猫扑 (Mop)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mop.sgmodule`
- **Moshi** (`Moshi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/moshi-pro.sgmodule`
- **Motivation** (`Motivation`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/motivation.sgmodule`
- **摩托范去广告** (`摩托范去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MotorFans_remove_ads.sgmodule`
- **魔图** (`魔图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/motu.sgmodule`
- **热映电影资讯** (`热映电影资讯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/movie.sgmodule`
- **美团买菜** (`美团买菜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mtmaicai.sgmodule`
- **猫头鹰文件** (`猫头鹰文件`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mtywj.sgmodule`
- **多平台签到** (`多平台签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/multi-platform-checkin.sgmodule`
- **多重搜索** (`多重搜索`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/multisearch.sgmodule`
- **Musixmatch** (`Musixmatch`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/musixmatch.sgmodule`
- **蜜雪冰城** (`蜜雪冰城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mxbc.sgmodule`
- **自用cookie** (`自用cookie`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mycookie.sgmodule`
- **myfitnesspal** (`myfitnesspal`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/myfitnesspal.sgmodule`
- **猫语翻译器** (`猫语翻译器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/myfyq.sgmodule`
- **myplate** (`myplate`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/myplate.sgmodule`
- **网页使用优化** (`网页使用优化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/mywebuse.sgmodule`
- **奈菲影视** (`奈菲影视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/naifeiyingshi.sgmodule`
- **奈雪** (`奈雪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/naixue.sgmodule`
- **云鲸智能去广告** (`云鲸智能去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NarwelRobots_remove_ads.sgmodule`
- **Naver** (`Naver`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/naver.sgmodule`
- **NBPro净化[墨鱼版]** (`NBpro`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NBProAds.sgmodule`
- **ASurge: All Hybrid** (`ASurge: All Hybrid`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/net-all-hybrid.sgmodule`
- **ASurge: WiFi Assist** (`ASurge: WiFi Assist`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/net-wifi-assist.sgmodule`
- **网易** (`网易`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netease.sgmodule`
- **网易大神** (`网易大神`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteasedashen.sgmodule`
- **网易考拉** (`网易考拉`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteasekaola.sgmodule`
- **网易邮箱** (`网易邮箱`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteasemail.sgmodule`
- **网易邮箱大师净化[墨鱼版]** (`网易邮箱大师`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NeteaseMailAds.sgmodule`
- **网易有钱** (`网易有钱`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteasemoney.sgmodule`
- **网易云音乐净化[墨鱼版]** (`网易云音乐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NeteaseMusic.sgmodule`
- **网易新闻去广告** (`网易新闻去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NeteaseNews_remove_ads.sgmodule`
- **网易蜗牛读书** (`网易蜗牛读书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteasesnailreading.sgmodule`
- **网易严选** (`网易严选`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteaseyanxuan.sgmodule`
- **网易有道词典** (`网易有道词典`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/neteaseyoudaodictionary.sgmodule`
- **🍟 Fries: Netflix** (`🍟 Fries: Netflix`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netflix-beta.sgmodule`
- **Display Netflix Ratings** (`Display Netflix Ratings`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netflix-rating-2.sgmodule`
- **Netflix IMDB 評分** (`Netflix IMDB 評分`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netflix-rating.sgmodule`
- **Netflix-Ratings** (`Netflix-Ratings`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netflix-ratings.sgmodule`
- **奈飞评分+双字幕** (`奈飞评分+双字幕`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netflix_rating.sgmodule`
- **网络信息面板** (`网络信息面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/netinfo.sgmodule`
- **网络防火墙** (`网络防火墙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/networkfirewall.sgmodule`
- **New Relic** (`New Relic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/newrelic.sgmodule`
- **NFC门禁卡公交卡** (`NFC门禁卡公交卡`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nfc.sgmodule`
- **Nicegram** (`Nicegram`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nicegram-2.sgmodule`
- **宁聚** (`宁聚`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ningju.sgmodule`
- **日产智联** (`日产智联`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nissanintelligentconnect.sgmodule`
- **牛听听** (`牛听听`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/niutingting.sgmodule`
- **NjetchAutoLogin** (`NjetchAutoLogin`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/njtechautologin.sgmodule`
- **网易云热歌榜** (`网易云热歌榜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nm.sgmodule`
- **国家医保服务平台** (`国家医保服务平台`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nmiserviceplatform.sgmodule`
- **NobyDa** (`NobyDa`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nobyda.sgmodule`
- **NodeSeek & DeepFlood** (`NodeSeek`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NodeSeek.sgmodule`
- **Notability** (`Notability`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/notability.sgmodule`
- **通知推送** (`通知推送`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/notification.sgmodule`
- **Now冥想** (`Now冥想`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/now.sgmodule`
- **乃糖小组件** (`乃糖小组件`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nt.sgmodule`
- **NTPlay** (`NTPlay`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ntplay.sgmodule`
- **奶由壁纸** (`奶由壁纸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/nybz.sgmodule`
- **oclean** (`oclean`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oclean.sgmodule`
- **ofo共享单车** (`ofo共享单车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ofobicycle.sgmodule`
- **油价提醒** (`油价提醒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oil.sgmodule`
- **OKOK去广告** (`OKOK去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/OKOK_remove_ads.sgmodule`
- **OKX 自由球 2026** (`OKX 自由球 2026`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/okx-freekick.sgmodule`
- **oldroll** (`oldroll`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oldroll.sgmodule`
- **欧莱雅会员俱乐部签到** (`欧莱雅会员俱乐部签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oly-surge.sgmodule`
- **omofun** (`omofun`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/omofun.sgmodule`
- **ONE** (`ONE`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/one.sgmodule`
- **OneTodo** (`OneTodo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/onetodo.sgmodule`
- **安吉星** (`安吉星`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/onstar.sgmodule`
- **openai** (`openai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/openai.sgmodule`
- **OpenCat 自訂模型** (`OpenCat 自訂模型`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/opencat-custom-model.sgmodule`
- **Openmultimedia** (`Openmultimedia`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/openmultimedia.sgmodule`
- **Oppo EDL API Mock** (`Oppo EDL API Mock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oppo-edl.sgmodule`
- **OPPO** (`OPPO`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oppo.sgmodule`
- **Optimix（奥迪美）** (`Optimix（奥迪美）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/optimix.sgmodule`
- **Oray** (`Oray`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oray.sgmodule`
- **开源中国** (`开源中国`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oschina.sgmodule`
- **Oupeng (欧朋)** (`Oupeng (欧朋)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oupeng.sgmodule`
- **Auto Outbound Mode** (`Auto Outbound Mode`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/outbound-mode.sgmodule`
- **Outfit7（会说话的汤姆猫）** (`Outfit7（会说话的汤姆猫）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/outfit7.sgmodule`
- **Outlook** (`Outlook`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/outlook.sgmodule`
- **牛津高阶词典第十版** (`牛津高阶词典第十版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/oxfordald10th.sgmodule`
- **Ozan 偽造 UUID** (`Ozan 偽造 UUID`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ozan-fake-uuid.sgmodule`
- **Ozan 取得 UUID** (`Ozan 取得 UUID`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ozan-get-uuid.sgmodule`
- **派客** (`派客`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/paike.sgmodule`
- **PAKO 自用去广告** (`PAKO 自用去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pako-adblock.sgmodule`
- **Panda小组件** (`Panda小组件`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/panda.sgmodule`
- **PandaTV 解除区域限制** (`PandaTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PandaTV.sgmodule`
- **pandora** (`pandora`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pandora.sgmodule`
- **胖乖生活去广告** (`胖乖生活去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PangguaiLife_remove_ads.sgmodule`
- **奔图** (`奔图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pantum.sgmodule`
- **电脑之家** (`电脑之家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pchome.sgmodule`
- **太平洋电脑** (`太平洋电脑`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pconline.sgmodule`
- **太平洋知科技** (`太平洋知科技`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pconlinetech.sgmodule`
- **PDF Viewer** (`PDF Viewer`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pdfviewer.sgmodule`
- **peak** (`peak`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peak.sgmodule`
- **PeakVisor** (`PeakVisor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peakvisor.sgmodule`
- **PeanutWiFi** (`PeanutWiFi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peanutwifi.sgmodule`
- **Pear视频解析** (`Pear视频解析`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pear.sgmodule`
- **配音** (`配音`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peiyin.sgmodule`
- **配音秀** (`配音秀`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peiyinxiu.sgmodule`
- **人民网** (`人民网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peopledaily.sgmodule`
- **人民日报** (`人民日报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/peoplesdaily.sgmodule`
- **Percento** (`Percento`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/percento.sgmodule`
- **完美世界电竞** (`完美世界电竞`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/perfectworldesports.sgmodule`
- **凤凰新媒体** (`凤凰新媒体`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/phoenixnewmedia.sgmodule`
- **手机中国** (`手机中国`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/phonechina.sgmodule`
- **Photoable** (`Photoable`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/photoable.sgmodule`
- **photomath** (`photomath`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/photomath.sgmodule`
- **PhotoRoom** (`PhotoRoom`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/photoroom.sgmodule`
- **photoshop Express** (`photoshop Express`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/photoshop.sgmodule`
- **票根** (`票根`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/piaogen.sgmodule`
- **票星球** (`票星球`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/piaoxingqiu.sgmodule`
- **中国人保去广告** (`中国人保去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PICC_Insurance_remove_ads.sgmodule`
- **piccollage** (`piccollage`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/piccollage.sgmodule`
- **Picsew** (`Picsew`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/picesw.sgmodule`
- **PICOOC去广告** (`PICOOC去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PICOOC_remove_ads.sgmodule`
- **picsart** (`picsart`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/picsart.sgmodule`
- **pikpak** (`pikpak`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pikpak.sgmodule`
- **pillow** (`pillow`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pillow.sgmodule`
- **拼多多去广告** (`拼多多去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PinDuoDuo.sgmodule`
- **平安白云@${env}** (`平安白云@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pingan-tpl.sgmodule`
- **平安白云@prod** (`平安白云@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pingan.sgmodule`
- **中国平安** (`中国平安`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pinganchina.sgmodule`
- **平安好车主** (`平安好车主`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pinganhaochezhu.sgmodule`
- **平安口袋银行** (`平安口袋银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pinganpocketbank.sgmodule`
- **平安证券** (`平安证券`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pingansecurities.sgmodule`
- **平安壹钱包** (`平安壹钱包`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pinganyiqianbao.sgmodule`
- **PingMe 自动助手** (`PingMe 自动助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pingme-auto.sgmodule`
- **PingMe 签到整合版** (`PingMe 签到整合版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pingme.sgmodule`
- **Pinterest 去广告** (`Pinterest`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Pinterest.sgmodule`
- **皮皮搞笑** (`皮皮搞笑`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pipigaoxiao.sgmodule`
- **皮皮虾去广告** (`皮皮虾去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PiPiXia_remove_ads.sgmodule`
- **Pixelance** (`Pixelance`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pixelanceai.sgmodule`
- **pixelcut** (`pixelcut`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pixelcut.sgmodule`
- **必胜客** (`必胜客`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pizzahut.sgmodule`
- **Planny** (`Planny`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/planny.sgmodule`
- **po0 防火墙自动加白** (`po0 防火墙自动加白`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/po0-firewall-offset.sgmodule`
- **pocket lists** (`pocket lists`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pocketlists.sgmodule`
- **polarr** (`polarr`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/polarr.sgmodule`
- **block pop ads** (`block pop ads`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pop.sgmodule`
- **porntube VIP 解锁** (`porntube VIP 解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/porntube-shadowrocket.sgmodule`
- **Porntube VIP 解锁（Stash 参数版）** (`Porntube`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Porntube.sgmodule`
- **PPTV** (`PPTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pptv.sgmodule`
- **PrettyUp** (`PrettyUp`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/prettyup.sgmodule`
- **DNS防泄露** (`DNS防泄露`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Prevent_DNS_Leaks.sgmodule`
- **京东&淘宝历史价格** (`京东&淘宝历史价格`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/price.sgmodule`
- **private ads** (`private ads`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/private.sgmodule`
- **proknockout** (`proknockout`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/proknockout.sgmodule`
- **ProxyOnly** (`ProxyOnly`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/proxyonly.sgmodule`
- **邮储银行** (`邮储银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/psbc.sgmodule`
- **普通话测试** (`普通话测试`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pthcs.sgmodule`
- **拼图酱** (`拼图酱`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ptj.sgmodule`
- **PTT Imgur 修正** (`PTT Imgur 修正`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ptt-imgur-fix.sgmodule`
- **PTT 跳過年齡驗證** (`PTT 跳過年齡驗證`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ptt.sgmodule`
- **浦大喜奔** (`浦大喜奔`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pudaxiben.sgmodule`
- **朴朴超市** (`朴朴超市`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pupusupermarket.sgmodule`
- **Pure记账** (`Pure记账`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pure.sgmodule`
- **PushPlus微信推送广告** (`PushPlus微信推送广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/pushpluswechatpushad.sgmodule`
- **Q-Search** (`Q-Search`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Q-Search-2.sgmodule`
- **Safari超级搜索** (`Safari超级搜索`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Q-Search.sgmodule`
- **亲宝宝去广告** (`亲宝宝去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Qbb_remove_ads.sgmodule`
- **千本笔记** (`千本笔记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qbbj.sgmodule`
- **起点** (`起点`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qidian.sgmodule`
- **起点读书** (`起点读书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qidianreading.sgmodule`
- **起伏** (`起伏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qifu.sgmodule`
- **齐鲁网** (`齐鲁网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qilu.sgmodule`
- **企迈 - QMAI(包含: 挪瓦咖啡、林里柠檬茶、霸王茶姬、陈香贵)** (`企迈 - QMAI(包含: 挪瓦咖啡、林里柠檬茶、霸王茶姬、陈香贵)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qimai.sgmodule`
- **七猫小说去广告** (`七猫小说去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qimao.sgmodule`
- **轻图** (`轻图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qingtu.sgmodule`
- **Block Qinlin AD** (`Block Qinlin AD`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qinlin.sgmodule`
- **穷游** (`穷游`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qiongyou.sgmodule`
- **妻社 VIP解锁** (`妻社 VIP解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qishe.sgmodule`
- **汽水音乐** (`汽水音乐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qishuimusic.sgmodule`
- **球迷报** (`球迷报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qiumibao.sgmodule`
- **启信宝去广告** (`启信宝去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QiXinBao_remove_ads.sgmodule`
- **妻友社区解锁** (`妻友社区解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qiyoushequ.sgmodule`
- **钱迹** (`钱迹`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qj.sgmodule`
- **情侣飞行棋** (`情侣飞行棋`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qlfxq.sgmodule`
- **QQ音乐热歌榜** (`QQ音乐热歌榜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qm.sgmodule`
- **全民幸福社** (`全民幸福社`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qmxfs.sgmodule`
- **青柠海报** (`青柠海报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qnhb.sgmodule`
- **QQ 链接解锁** (`QQ`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QQ.sgmodule`
- **QQ浏览器** (`QQ浏览器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qqbrowser.sgmodule`
- **全民K歌去广告** (`全民K歌去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QQKSong_remove_ads.sgmodule`
- **QQ音乐** (`QQ音乐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QQMusic.sgmodule`
- **腾讯新闻App去广告** (`腾讯新闻App去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qqnews.sgmodule`
- **QQ钱包** (`QQ钱包`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qqwallet.sgmodule`
- **聚合搜索 @zqzess** (`聚合搜索 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qsearch-2.sgmodule`
- **聚合搜索** (`聚合搜索`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qsearch.sgmodule`
- **Safari聚合搜搜索DuckDuckGo版** (`Safari聚合搜搜索DuckDuckGo版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qsearchddg.sgmodule`
- **聚合搜索mac版 @zqzess** (`聚合搜索mac版 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qsearchmac.sgmodule`
- **蜻蜓FM去广告** (`蜻蜓FM去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QtingFM_remove_ads.sgmodule`
- **全民生活** (`全民生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/quanminshenghuo.sgmodule`
- **全能浏览器** (`全能浏览器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/quannengbrowser.sgmodule`
- **夸克去广告** (`夸克去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuarkBrowser.sgmodule`
- **夸克扫描王 去广告** (`QuarkScanKing`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuarkScanKing.sgmodule`
- **夸克扫描王去广告** (`夸克扫描王去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuarkScanking_remove_ads.sgmodule`
- **quarkV2** (`quarkV2`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/quarkv2.sgmodule`
- **去哒** (`去哒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/quda.sgmodule`
- **趣铃** (`趣铃`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/quling.sgmodule`
- **去哪儿** (`去哪儿`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qunar.sgmodule`
- **去上网 去广告** (`QuShangWang`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuShangWang.sgmodule`
- **趣颜** (`趣颜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/quyan.sgmodule`
- **和风天气 去广告** (`QWeather`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QWeather.sgmodule`
- **预览 QX 资源** (`预览 QX 资源`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qx-resource-preview.sgmodule`
- **Quantumult X转换为Surge适用的格式** (`Quantumult X转换为Surge适用的格式`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qx-surge.sgmodule`
- **qq空间广告屏蔽** (`qq空间广告屏蔽`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/qzoneadblock-2.sgmodule`
- **铁路12306 去广告** (`Railway12306`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Railway12306.sgmodule`
- **RARBG** (`RARBG`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rarbg.sgmodule`
- **今日汇率** (`今日汇率`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rates.sgmodule`
- **ASurge: Real IP** (`ASurge: Real IP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/real-ip.sgmodule`
- **All about Reddit** (`All about Reddit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/reddit-2.sgmodule`
- **Reddit 增强** (`Reddit 增强`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/reddit-4.sgmodule`
- **Redirect** (`Redirect`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Redirect.sgmodule`
- **Redirect2Ng** (`Nagram`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Redirect2Ng.sgmodule`
- **Redirect2Swift** (`Swiftgram`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Redirect2Swift.sgmodule`
- **Redirect2Turrit** (`Turrit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Redirect2Turrit.sgmodule`
- **小红书去广告** (`小红书去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RedNote.sgmodule`
- **ReelShort去广告** (`ReelShort去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ReelShort_remove_ads.sgmodule`
- **ReFix** (`ReFix`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/refix.sgmodule`
- **版本更新雷达** (`版本更新雷达`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/release-radar.sgmodule`
- **Relens** (`Relens`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/relens.sgmodule`
- **Reloc Anti-Snapback** (`Reloc Anti-Snapback`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/reloc-antisnapback.sgmodule`
- **可莉广告过滤器** (`可莉广告过滤器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Remove_ads_by_keli.sgmodule`
- **人人视频** (`人人视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/renrenvideo.sgmodule`
- **Retake** (`Retake`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/retake.sgmodule`
- **Reven** (`Reven`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Reven.sgmodule`
- **RevenueCat** (`RevenueCat`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RevenueCat.sgmodule`
- **RevenueCat 解锁** (`RevenueCat_baby`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RevenueCat_baby.sgmodule`
- **重定向** (`重定向`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rewrite.sgmodule`
- **Ad rewrite rules, By NobyDa** (`Ad rewrite rules, By NobyDa`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rewriterules.sgmodule`
- **日日煮** (`日日煮`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ririzhu.sgmodule`
- **风鸟去广告** (`风鸟去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RiskBird_remove_ads.sgmodule`
- **日淘任意门** (`日淘任意门`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ritaorenyimen.sgmodule`
- **Roborock去广告** (`Roborock去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Roborock_remove_ads.sgmodule`
- **萝卜快跑去广告** (`萝卜快跑去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RoboTaxi_remove_ads.sgmodule`
- **Traffic Routing Rules** (`Traffic Routing Rules`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/routing-rules.sgmodule`
- **如期** (`如期`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rq.sgmodule`
- **RQrun去广告** (`RQrun去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RQrun_remove_ads.sgmodule`
- **软眠眠** (`软眠眠`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rsm.sgmodule`
- **RSS订阅** (`RSS订阅`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rss-reader.sgmodule`
- **今日辟谣** (`今日辟谣`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rumors.sgmodule`
- **瑞网微视** (`瑞网微视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rwws.sgmodule`
- **日杂相机** (`日杂相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/rzxj.sgmodule`
- **SafeRedirect** (`SafeRedirect`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/saferedirect.sgmodule`
- **360智慧生活去广告** (`360智慧生活去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SafetyHome_remove_ads.sgmodule`
- **上汽大众** (`上汽大众`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/saicvolkswagen.sgmodule`
- **山姆会员商店** (`山姆会员商店`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/samclub.sgmodule`
- **samsclub** (`samsclub`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/samsclub.sgmodule`
- **三联中读** (`三联中读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sanlianzhongdu.sgmodule`
- **Sape** (`Sape`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sape.sgmodule`
- **色采** (`色采`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sc.sgmodule`
- **脚本性能测试** (`脚本性能测试`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/script-bench-surge.sgmodule`
- **Script Hub: 重写 & 规则集转换** (`Script Hub: 重写 & 规则集转换`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/script-hub-surge.sgmodule`
- **Script-Hub** (`Script-Hub`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Script-Hub.sgmodule`
- **剑网三无界去广告** (`剑网三无界去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SeasunJX3_remove_ads.sgmodule`
- **希沃白板5** (`希沃白板5`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/seewowhiteboard5.sgmodule`
- **7分钟HIIT运动** (`7分钟HIIT运动`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/seven.sgmodule`
- **顺丰速运 去广告** (`SF-Express`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SF-Express.sgmodule`
- **顺丰优选** (`顺丰优选`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sfbest.sgmodule`
- **顺丰快递** (`顺丰快递`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sfexpress.sgmodule`
- **顺丰快递小程序** (`顺丰快递小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sfexpressminiprogram.sgmodule`
- **时光手账** (`时光手账`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sgsz.sgmodule`
- **时光序** (`时光序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sgx.sgmodule`
- **shadowlinkVPN** (`shadowlinkVPN`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shadowlinkVPN.sgmodule`
- **闪动校园去广告** (`闪动校园去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ShandongSchool_remove_ads.sgmodule`
- **闪萌** (`闪萌`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shanmeng.sgmodule`
- **闪现一下** (`闪现一下`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shanxianyixia.sgmodule`
- **少数派** (`少数派`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shaoshupai.sgmodule`
- **Sharp Al** (`Sharp Al`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sharp.sgmodule`
- **SHEIN 每日自動簽到** (`SHEIN 每日自動簽到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shein-checkin.sgmodule`
- **盛趣游戏** (`盛趣游戏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shengqugames.sgmodule`
- **省省回头车** (`省省回头车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shengshenghuitouche.sgmodule`
- **神马** (`神马`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shenma.sgmodule`
- **深圳通** (`深圳通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shenzhentong.sgmodule`
- **神舟汽车** (`神舟汽车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shenzhouauto.sgmodule`
- **识货** (`识货`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shihuo.sgmodule`
- **蝦蝦果園自動搶種子** (`蝦蝦果園自動搶種子`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shopee-auto-crop.sgmodule`
- **蝦蝦果園自動化** (`蝦蝦果園自動化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shopee-auto-water.sgmodule`
- **蝦皮每日自動簽到** (`蝦皮每日自動簽到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shopee-checkin.sgmodule`
- **蝦皮自動追蹤物流** (`蝦皮自動追蹤物流`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shopee-delivery-bot.sgmodule`
- **蝦皮取得 token** (`蝦皮取得 token`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shopee-token.sgmodule`
- **小店掌柜去广告** (`小店掌柜去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ShopKeeperAdmin_remove_ads.sgmodule`
- **口袋壁纸去广告** (`口袋壁纸去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ShoujiDesk_remove_ads.sgmodule`
- **收钱吧** (`收钱吧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shouqianba.sgmodule`
- **首汽约车** (`首汽约车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shouqiyueche.sgmodule`
- **收银通商户端去广告** (`收银通商户端去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ShouYinTongMerchant_remove_ads.sgmodule`
- **水印猫会员信息解锁（Stash）** (`ShuiYinMao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ShuiYinMao.sgmodule`
- **书旗小说** (`书旗小说`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shuqinovel.sgmodule`
- **数盟 (Shuzilm)** (`数盟 (Shuzilm)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/shuzilm.sgmodule`
- **四川航空** (`四川航空`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sichuanairlines.sgmodule`
- **四季線上影視** (`四季線上影視`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sijixianshangyingshi.sgmodule`
- **Silimini** (`Silimini`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/silimini.sgmodule`
- **新浪** (`新浪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sina.sgmodule`
- **新浪新闻** (`新浪新闻`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sinanews.sgmodule`
- **新浪财经去广告** (`新浪财经去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SinaStock_remove_ads.sgmodule`
- ** iRingo: ⭕ Siri & Search β** (` iRingo: ⭕ Siri & Search β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-beta.sgmodule`
- ** iRingo: ⭕ Siri & Spotlight β** (` iRingo: ⭕ Siri & Spotlight β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-macos-beta.sgmodule`
- ** Enable Siri Suggestions** (` Enable Siri Suggestions`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-suggestions-for-uppercase-proxy.sgmodule`
- ** Enable Siri Suggestions 🇯🇵JP** (` Enable Siri Suggestions 🇯🇵JP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-suggestions-jp.sgmodule`
- ** Enable Siri Suggestions 🇹🇼TW** (` Enable Siri Suggestions 🇹🇼TW`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-suggestions-tw.sgmodule`
- ** Enable Siri Suggestions 🇺🇸US** (` Enable Siri Suggestions 🇺🇸US`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-suggestions-us.sgmodule`
- ** iRingo: ⭕ Siri β** (` iRingo: ⭕ Siri β`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/siri-v2-macos-beta.sgmodule`
- **手机扫描仪** (`手机扫描仪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sjsmy.sgmodule`
- **手机通话录音机** (`手机通话录音机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sjthly.sgmodule`
- **时空壁纸** (`时空壁纸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/skbz.sgmodule`
- **Sketchar** (`Sketchar`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sketchar.sgmodule`
- **SkipProxy** (`SkipProxy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/skip-proxy-2.sgmodule`
- **Skip Proxy And Real-IP Lists** (`Skip Proxy And Real-IP Lists`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/skip-proxy-lists.sgmodule`
- **ASurge: Skip Proxy** (`ASurge: Skip Proxy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/skip-proxy.sgmodule`
- **Skip Proxy Check** (`Skip Proxy Check`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/skipcheck.sgmodule`
- **创维** (`创维`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/skyworth.sgmodule`
- **创维智慧云去广告** (`创维智慧云去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SkyworthDigitalPicamera_remove_ads.sgmodule`
- **smallpdf** (`smallpdf`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smallpdf.sgmodule`
- **Smart Al** (`Smart Al`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smartai.sgmodule`
- **慧生活798去广告** (`慧生活798去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SmartLife_remove_ads.sgmodule`
- **闪萌表情** (`闪萌表情`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smbq.sgmodule`
- **石墨文档** (`石墨文档`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smwd.sgmodule`
- **私密相册管家** (`私密相册管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smxcgj.sgmodule`
- **什么值得买** (`什么值得买`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smzdm-2.sgmodule`
- **Remove some ADs in SMZDM** (`Remove some ADs in SMZDM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/smzdm-3.sgmodule`
- **蜗牛睡眠** (`蜗牛睡眠`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/snailsleep.sgmodule`
- **Snapchat** (`Snapchat`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/snapchat.sgmodule`
- **少年得到** (`少年得到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sndd.sgmodule`
- **流媒体资源嗅探@${env}** (`流媒体资源嗅探@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sniff-tpl.sgmodule`
- **流媒体资源嗅探@prod** (`流媒体资源嗅探@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sniff.sgmodule`
- **B612咔叽去广告** (`B612咔叽去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SnowCamera_remove_ads.sgmodule`
- **SODA相机** (`SODA相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/soda.sgmodule`
- **Sofascore去广告** (`Sofascore去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Sofascore.sgmodule`
- **搜狗** (`搜狗`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sogou.sgmodule`
- **搜狗输入法** (`搜狗输入法`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sogouinput.sgmodule`
- **You're So Great** (`You're So Great`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sogreat.sgmodule`
- **搜狐** (`搜狐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sohu.sgmodule`
- **Sorted** (`Sorted`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sorted.sgmodule`
- **搜电充电** (`搜电充电`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/soudianchongdian.sgmodule`
- **房天下 (Soufun)** (`房天下 (Soufun)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/soufun.sgmodule`
- **Soul** (`Soul`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Soul.sgmodule`
- **soundcloud** (`soundcloud`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/soundcloud.sgmodule`
- **搜图神器** (`搜图神器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/soutushenqi.sgmodule`
- **Spark Mail** (`Spark Mail`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spark.sgmodule`
- **视频编辑** (`视频编辑`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spbj.sgmodule`
- **浦发银行** (`浦发银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spdbank.sgmodule`
- **Speedtest 广告vip & 净化** (`Speedtest 广告vip & 净化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/speedtest.sgmodule`
- **视频剪辑神器** (`视频剪辑神器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spjjsq.sgmodule`
- **开屏广告净化** (`SplashAdGuard`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SplashAdGuard.sgmodule`
- **Spotify(>=iOS15)** (`Spotify(>=iOS15)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spotify-2.sgmodule`
- **Spotify RmAd** (`Spotify RmAd`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spotify-3-2.sgmodule`
- **Spotify Premium** (`Spotify Premium`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Spotify.sgmodule`
- **Spotify歌词增强** (`Spotify歌词增强`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Spotify_lyrics_translation.sgmodule`
- **Spotify Premium Unlock** (`Spotify Premium Unlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/spotifyunlock.sgmodule`
- **SRSS** (`SRSS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/srss.sgmodule`
- **SSA丝社** (`SSA丝社`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ssa.sgmodule`
- **SSH Local** (`SSH Local`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ssh.sgmodule`
- **刷刷题** (`刷刷题`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ssti.sgmodule`
- **StartUpAds** (`StartUpAds`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/StartUpAds-2.sgmodule`
- **墨鱼去开屏𝐕𝟐.𝟎** (`墨鱼去开屏2.0`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/StartUpAds.sgmodule`
- **星途 starway** (`星途 starway`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/starway.sgmodule`
- **Sub-Store** (`Sub-Store`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Stash.sgmodule`
- **面板-流媒体检测** (`面板-流媒体检测`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/stream-test.sgmodule`
- **流媒体解锁** (`流媒体解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/streaming.sgmodule`
- **stripe** (`stripe`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/stripe.sgmodule`
- **Styleart** (`Styleart`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/styleart.sgmodule`
- **Sub-Sync 订阅同步** (`Sub-Sync 订阅同步`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sub-sync.sgmodule`
- **苏打校园APP** (`苏打校园APP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sudaxiaoyuanapp.sgmodule`
- **苏e行** (`苏e行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/suehang.sgmodule`
- **向日葵** (`向日葵`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/sunflower.sgmodule`
- **苏宁易购** (`苏宁易购`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/suning.sgmodule`
- **Surge block-quic: all-proxy** (`Surge block-quic: all-proxy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-block-quic-all-proxy.sgmodule`
- **Surge block-quic: all** (`Surge block-quic: all`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-block-quic-all.sgmodule`
- **Surge block-quic: always-allow** (`Surge block-quic: always-allow`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-block-quic-always-allow.sgmodule`
- **Surge block-quic: per-policy** (`Surge block-quic: per-policy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-block-quic-per-policy.sgmodule`
- **Surge 功能檢查** (`Surge 功能檢查`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-check.sgmodule`
- **Surge 运行监控** (`Surge 运行监控`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-runtime.sgmodule`
- **Surge Takeover Mode: Default** (`Surge Takeover Mode: Default`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-takeover-mode-default.sgmodule`
- **Surge Takeover Mode: Non-Default Route** (`Surge Takeover Mode: Non-Default Route`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-takeover-mode-non-default-route.sgmodule`
- **Surge Takeover Mode: Priority Takeover by Proxy** (`Surge Takeover Mode: Priority Takeover by Proxy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-takeover-mode-priority-takeover-by-proxy.sgmodule`
- **Surge Takeover Mode: Proxy Only** (`Surge Takeover Mode: Proxy Only`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-takeover-mode-proxy-only.sgmodule`
- **Surge Takeover Mode: Proxy + VIF** (`Surge Takeover Mode: Proxy + VIF`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surge-takeover-mode-proxy-vif.sgmodule`
- **内存** (`内存`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/surgemonitor.sgmodule`
- **苏周到** (`苏周到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/suzhoudao.sgmodule`
- **switch游戏价格监控 @zqzess** (`switch游戏价格监控 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/switchgamepricemonitor.sgmodule`
- **symbolab** (`symbolab`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/symbolab.sgmodule`
- **🌐Fix T-mobile Wifi-Calling via DNS** (`🌐Fix T-mobile Wifi-Calling via DNS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/t-mobile.sgmodule`
- **台铃智能** (`台铃智能`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tailingintelligent.sgmodule`
- **Talkatone** (`Talkatone`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/talkatone.sgmodule`
- **tangerine** (`tangerine`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tangerine.sgmodule`
- **Tangtoutiao** (`Tangtoutiao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tangtoutiao.sgmodule`
- **Tanwan (贪玩)** (`Tanwan (贪玩)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tanwan.sgmodule`
- **Taobao/Tmall Simplify URL** (`Taobao/Tmall Simplify URL`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/taobao-simplify-url.sgmodule`
- **淘宝** (`淘宝`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaoBao.sgmodule`
- **淘宝闪购去广告与界面精简** (`淘宝闪购去广告与界面精简`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/taobaoflashpure-2.sgmodule`
- **飞猪** (`飞猪`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaobaoTravel.sgmodule`
- **飞猪旅行去广告** (`飞猪旅行去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaobaoTravel_remove_ads.sgmodule`
- **淘票票 去广告** (`TaoPiaoPiao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaoPiaoPiao.sgmodule`
- **淘票票去广告** (`淘票票去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Taopiaopiao_remove_ads.sgmodule`
- **淘淘阅读** (`淘淘阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/taotaoreading.sgmodule`
- **淘淘搜** (`淘淘搜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/taotaosou.sgmodule`
- **TapTap** (`TapTap`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/taptap.sgmodule`
- **他趣去广告** (`他趣去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Taqu_remove_ads.sgmodule`
- **TaoBao Price** (`TaoBao Price`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tb-price.sgmodule`
- **TB搜索广告再见** (`TB搜索广告再见`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tbsearch.sgmodule`
- **多屏互动去广告** (`多屏互动去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TCLnScreen_remove_ads.sgmodule`
- **中国电信@${env}** (`中国电信@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telecom-tpl.sgmodule`
- **中国电信@prod** (`中国电信@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telecom.sgmodule`
- **Telegram访问增强_媒体加速版** (`Telegram访问增强_媒体加速版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-2-3.sgmodule`
- **Telegram访问增强** (`Telegram访问增强`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-2.sgmodule`
- **Telegram访问增强_稳定版** (`Telegram访问增强_稳定版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-3.sgmodule`
- **Telegram访问增强_纯净稳定版** (`Telegram访问增强_纯净稳定版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-4.sgmodule`
- **Telegram访问增强_自动优化版** (`Telegram访问增强_自动优化版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-5.sgmodule`
- **Telegram访问增强_适配版** (`Telegram访问增强_适配版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-6.sgmodule`
- **Telegram 外链跳转** (`Telegram 外链跳转`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-jump.sgmodule`
- **Telegram 跳转 Nagram** (`Telegram 跳转 Nagram`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-nagram-redirect.sgmodule`
- **Telegram访问增强_媒体加速Pro版** (`Telegram访问增强_媒体加速Pro版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/telegram-pro-2.sgmodule`
- **Telegram 链接跳转** (`Telegram`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Telegram.sgmodule`
- **Telegram重定向** (`Telegram重定向`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Telegram302.sgmodule`
- **腾讯大王卡动态免流@prod** (`腾讯大王卡动态免流@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencent-2.sgmodule`
- **腾讯大王卡动态免流@${env}** (`腾讯大王卡动态免流@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencent-tpl.sgmodule`
- **腾讯系** (`腾讯系`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencent.sgmodule`
- **腾讯广告** (`腾讯广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentads.sgmodule`
- **腾讯文档 去广告** (`TencentDocs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TencentDocs.sgmodule`
- **腾讯游戏** (`腾讯游戏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentgames.sgmodule`
- **腾讯游戏社区** (`腾讯游戏社区`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentgamescommunity.sgmodule`
- **腾讯地图** (`腾讯地图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentmaps.sgmodule`
- **腾讯手机管家** (`腾讯手机管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentmobilemanager.sgmodule`
- **腾讯新闻** (`腾讯新闻`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentnews.sgmodule`
- **腾讯乘车码** (`腾讯乘车码`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentridecode.sgmodule`
- **腾讯视频** (`tencentvideo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentvideo_splash_ad_block.sgmodule`
- **腾讯视频 HD 去广告（iPad 极速专享版）v1.21** (`腾讯视频 HD 去广告（iPad 极速专享版）v1.21`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentvideohd-ipad.sgmodule`
- **腾讯智慧** (`腾讯智慧`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tencentwisdom.sgmodule`
- **tenpercent** (`tenpercent`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tenpercent.sgmodule`
- **TeraBox去广告** (`TeraBox去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TeraBox_remove_ads.sgmodule`
- **ASurge: Test Emby** (`ASurge: Test Emby`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/test-emby.sgmodule`
- **ASurge: Test Pixiv** (`ASurge: Test Pixiv`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/test-pixiv.sgmodule`
- **TestFlight 解锁** (`TestFlight 解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/testflight-2.sgmodule`
- **TestFlight账户管理** (`TestFlight账户管理`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/testflightaccount-2.sgmodule`
- **TestFlight区域限制解除** (`TestFlight区域限制解除`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/testflightdownload.sgmodule`
- **TestFlight Monitor** (`TestFlightMonitor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TestFlightMonitor.sgmodule`
- **TestFlight地区解锁** (`TestFlight地区解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TestFlightRegionUnlock.sgmodule`
- **TG链接重定向** (`TG链接重定向`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tg.sgmodule`
- **Telegram跳转** (`Telegram跳转`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tgredirect.sgmodule`
- **Twitter/Telegram 检测面板** (`Twitter/Telegram 检测面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tgtwittercheck.sgmodule`
- **TG/X节点测速** (`TG/X节点测速`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tgtwitternodepicker.sgmodule`
- **TG/X节点测速推荐** (`TG/X节点测速推荐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tgtwitternodespeedtest.sgmodule`
- **故宫博物馆小程序** (`故宫博物馆小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/thepalacemuseum.sgmodule`
- **澎湃新闻** (`澎湃新闻`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/thepapernews.sgmodule`
- **通话录音** (`通话录音`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/thly.sgmodule`
- **Threads 圖片修復** (`Threads 圖片修復`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/threads-image-fix.sgmodule`
- **迅雷** (`迅雷`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/thunder.sgmodule`
- **迅雷 去广告** (`ThunderCloudDisk`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ThunderCloudDisk.sgmodule`
- **天府银行小程序** (`天府银行小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianfubankminiprogram.sgmodule`
- **天府手机银行** (`天府手机银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianfumobilebank.sgmodule`
- **天府市民云** (`天府市民云`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianfushiminyun.sgmodule`
- **天府通** (`天府通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianfutong.sgmodule`
- **今日天气** (`今日天气`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianqi.sgmodule`
- **天气通去广告** (`天气通去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TianQiTong_remove_ads.sgmodule`
- **天山云TV** (`天山云TV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianshanyuntv.sgmodule`
- **天神** (`天神`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianshen.sgmodule`
- **天天基金** (`天天基金`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tiantianfund.sgmodule`
- **天天看看** (`天天看看`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tiantiankankan.sgmodule`
- **天星金融** (`天星金融`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianxingfinance.sgmodule`
- **天翼云盘** (`天翼云盘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tianyiclouddrive.sgmodule`
- **贴吧去广告(>=iOS15)** (`贴吧去广告(>=iOS15)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tieba-3.sgmodule`
- **百度贴吧签到整合版** (`百度贴吧签到整合版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tieba-4.sgmodule`
- **贴吧部分去广告** (`贴吧部分去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tieba-mini.sgmodule`
- **抖音** (`抖音`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tiktok-2.sgmodule`
- **套路键盘** (`套路键盘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tljp.sgmodule`
- **套路SM VIP解锁** (`套路SM VIP解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tlsm.sgmodule`
- **天猫养车** (`天猫养车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tmallautocare.sgmodule`
- **天猫校园去广告** (`天猫校园去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TmallCampus_remove_ads.sgmodule`
- **天猫精灵** (`天猫精灵`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tmallgenie.sgmodule`
- **TODO清单** (`TODO清单`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/todo.sgmodule`
- **tok cam** (`tok cam`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tokcam.sgmodule`
- **同程旅行** (`同程旅行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tongchengtravel.sgmodule`
- **同盾** (`同盾`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tongdun.sgmodule`
- **同花顺广告再见** (`同花顺广告再见`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tonghuashun.sgmodule`
- **ToonMe卡通头像** (`ToonMe卡通头像`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/toonme.sgmodule`
- **Top Widgets** (`Top Widgets`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/top-widget.sgmodule`
- **Topluntan** (`Topluntan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/toplt.sgmodule`
- **TouchRetouch** (`TouchRetouch`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/touchretouch.sgmodule`
- **淘票票评分** (`淘票票评分`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tpp.sgmodule`
- **Trakt 中文与播放器跳转** (`Trakt 中文与播放器跳转`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/trakt-zh-redirect.sgmodule`
- **Trakt 增强** (`Trakt`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Trakt.sgmodule`
- **TruthSocial** (`TruthSocial`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/truthsocial.sgmodule`
- **天天豆** (`天天豆`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ttd.sgmodule`
- **TT语音** (`TT语音`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ttvoice.sgmodule`
- **团油** (`团油`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tuanyou.sgmodule`
- **TubeMax去广告** (`TubeMax去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TubeMax_remove_ads.sgmodule`
- **图怪兽去广告** (`图怪兽去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TuGuaiShou_remove_ads.sgmodule`
- **途虎** (`tuhu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tuhu_splash_ad_block.sgmodule`
- **途虎养车** (`途虎养车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tuhuautocare.sgmodule`
- **推栏** (`推栏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tuilan.sgmodule`
- **途家民宿** (`途家民宿`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tujiahomestay.sgmodule`
- **Tumblr** (`Tumblr`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tumblr.sgmodule`
- **途牛** (`途牛`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tuniu.sgmodule`
- **Turn** (`Turn`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/turn.sgmodule`
- **图图记账** (`图图记账`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tutu.sgmodule`
- **电视热度榜** (`电视热度榜`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/tv.sgmodule`
- **乐播投屏去广告** (`乐播投屏去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TV_Assistant_remove_ads.sgmodule`
- **Twitch去廣告** (`Twitch`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TwitchAdBlock.sgmodule`
- **Twitter** (`Twitter`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/twitter-2-2.sgmodule`
- **Twitter(X)画质增强_优化版** (`Twitter(X)画质增强_优化版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/twitter-2.sgmodule`
- **Twitter Image Fix** (`Twitter Image Fix`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/twitter-image.sgmodule`
- **腾讯文档去广告** (`腾讯文档去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TXDocs_remove_ads.sgmodule`
- **腾讯体育净化** (`腾讯体育`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/txsports-ad-clean.sgmodule`
- **腾讯视频净化** (`TxvideoAD`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TxvideoAD.sgmodule`
- **游久网** (`游久网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/u9game.sgmodule`
- **User-Agent for Edge** (`User-Agent for Edge`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ua4edge.sgmodule`
- **UAPI热榜聚合** (`UAPI_HotBoard`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/UAPI_HotBoard.sgmodule`
- **UC浏览器** (`UC浏览器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ucbrowser.sgmodule`
- **udn news** (`udn news`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/udnnews.sgmodule`
- **U净** (`U净`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ujing.sgmodule`
- **Uki去广告** (`Uki去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Uki_remove_ads.sgmodule`
- **Uki 界面净化** (`UkiPure`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/UkiPure.sgmodule`
- **航旅纵横 · 去广告** (`航旅纵横 · 去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/umetrip-adblock-lite.sgmodule`
- **航旅纵横 去广告** (`Umetrip`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Umetrip.sgmodule`
- **中国联通面板** (`中国联通面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/unicom-panel.sgmodule`
- **中国联通@${env}** (`中国联通@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/unicom-tpl.sgmodule`
- **中国联通@prod** (`中国联通@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/unicom.sgmodule`
- **云闪付** (`云闪付`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/unionpaycloudpay.sgmodule`
- **Unity Ads** (`Unity Ads`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/unityads.sgmodule`
- **Urban Airship** (`Urban Airship`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/urbanairship.sgmodule`
- **URIs** (`URIs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/uris-test.sgmodule`
- **URL Locally Redirect to Target** (`URL Locally Redirect to Target`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/url-locally-redirect-to-target.sgmodule`
- **URL Rewrite** (`URL Rewrite`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/url-rewrite-2.sgmodule`
- **Old URL Rewrite rules for Advertising** (`Old URL Rewrite rules for Advertising`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/urlrewrite4ad.sgmodule`
- **usAge Pro** (`usAgePro`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/usAgePro.sgmodule`
- **悠视网** (`悠视网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/uusee.sgmodule`
- **v2ex签到** (`v2ex签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/v2ex-surge.sgmodule`
- **V2EX** (`V2EX`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/V2EX.sgmodule`
- **v2free机场签到 @zqzess** (`v2free机场签到 @zqzess`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/v2freecheckin.sgmodule`
- **面板合集v3** (`面板合集v3`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/v3.sgmodule`
- **掌上无畏契约去广告** (`掌上无畏契约去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ValorantBible_remove_ads.sgmodule`
- **飞常准** (`飞常准`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/variflight.sgmodule`
- **Varlens** (`Varlens`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/varlens.sgmodule`
- **VCUS** (`VCUS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vcus.sgmodule`
- **vgTime** (`vgTime`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vgtime-2-2.sgmodule`
- **vgTimeApp去广告** (`vgTimeApp去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vgtime-2.sgmodule`
- **萤石云视频去广告** (`萤石云视频去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/VideoGo_remove_ads.sgmodule`
- **VIF Excluded Routes** (`VIF Excluded Routes`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vif.sgmodule`
- **唯品会** (`唯品会`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vipshop.sgmodule`
- **vista看天下** (`vista看天下`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vistakantianxia.sgmodule`
- **看理想 去广告** (`Vistopia`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Vistopia.sgmodule`
- **Vivacut** (`Vivacut`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vivacut.sgmodule`
- **Vivo** (`Vivo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vivo.sgmodule`
- **VIVO商城** (`VIVO商城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vivomall.sgmodule`
- **VN视频剪辑** (`VN视频剪辑`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vn.sgmodule`
- **志愿汇去广告** (`Volunteer.AdBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Volunteer.AdBlock.sgmodule`
- **vsco** (`vsco`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/vscopro.sgmodule`
- **VVebo** (`VVebo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/VVebo.sgmodule`
- **VVebo时间线修复** (`VVebo时间线修复`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/VVebo_repair.sgmodule`
- **挖财记账去广告** (`挖财记账去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WaCaiJiZhang_remove_ads.sgmodule`
- **歪麦霸王餐** (`歪麦霸王餐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/waimaibawangcan.sgmodule`
- **WakeUp课程表去广告** (`WakeUp课程表去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WakeupSchedule_remove_ads.sgmodule`
- **Wake瑜伽** (`Wake瑜伽`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wakeyj.sgmodule`
- **wallcraft** (`wallcraft`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wallcraft.sgmodule`
- **沃尔玛去广告** (`沃尔玛去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Walmart_remove_ads.sgmodule`
- **万词王** (`万词王`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wanciwang.sgmodule`
- **万达智慧商业** (`万达智慧商业`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wanda.sgmodule`
- **万达电影** (`万达电影`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wandacinema.sgmodule`
- **豌豆荚** (`豌豆荚`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wandoujia.sgmodule`
- **网上国网** (`网上国网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wangshangguowang.sgmodule`
- **Waps（无线广告交易中心）** (`Waps（无线广告交易中心）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/waps.sgmodule`
- **WARP节点查询** (`WARP节点查询`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WARP_Node_Query.sgmodule`
- **华数TV** (`华数TV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wasutv.sgmodule`
- **Watchout** (`Watchout`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/watchout.sgmodule`
- **水印相机** (`watermark_camera`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/watermark_camera_splash_ad_block.sgmodule`
- **我的番茄** (`我的番茄`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wdfq.sgmodule`
- **豌豆清单** (`豌豆清单`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wdqd.sgmodule`
- **中国天气去广告** (`中国天气去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WeatherChina_remove_ads.sgmodule`
- **Weather Fit** (`Weather Fit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/weatherfit.sgmodule`
- **影视网站去广告** (`影视网站去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/webadblock.sgmodule`
- **WebPage** (`WebPage`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WebPage.sgmodule`
- **WeChat** (`WeChat`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechat-2.sgmodule`
- **微信图片外链修复** (`微信图片外链修复`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechat-image-hotlink-fix.sgmodule`
- **微信小程序 · 广告过滤（无脚本版）** (`微信小程序 · 广告过滤（无脚本版）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechat-miniprograms-adblock-lite.sgmodule`
- **微信公众号 · 广告过滤** (`微信公众号 · 广告过滤`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechat-official-accounts-adblock-lite.sgmodule`
- **WeChat RmAd** (`WeChat RmAd`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechat.sgmodule`
- **微信外部链接解锁** (`微信外部链接解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechat110.sgmodule`
- **微信公众号去广告** (`微信公众号去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechatadblock.sgmodule`
- **WeChat公众号屏蔽小程序广告** (`WeChat公众号屏蔽小程序广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechatantiad.sgmodule`
- **微付金币** (`微付金币`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechatpay.sgmodule`
- **微信阅读积分兑换** (`微信阅读积分兑换`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechatread.sgmodule`
- **微信解除链接限制** (`微信解除链接限制`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wechatunlocklinkrestrict.sgmodule`
- **微博轻享版去广告** (`微博轻享版去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/weibo-2.sgmodule`
- **微博去广告** (`微博去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WeiBo.sgmodule`
- **微博净化[墨鱼版]** (`微博助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WeiboEnhanced.sgmodule`
- **微博lite去广告** (`微博lite去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/weibolitead.sgmodule`
- **Weico(微博客户端)** (`Weico(微博客户端)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/weico.sgmodule`
- **微店去广告** (`微店去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Weidian_remove_ads.sgmodule`
- **威锋净化[墨鱼版]** (`威锋`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WeiFengAds.sgmodule`
- **微信阅读精简** (`微信阅读精简`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/weread.sgmodule`
- **WeTalk 自动助手** (`WeTalk 自动助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wetalk-auto.sgmodule`
- **微信小程序去广告** (`微信小程序去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WexinMiniPrograms_Remove_ads.sgmodule`
- **workout for women** (`workout for women`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wfw.sgmodule`
- **卫岗天天订签到** (`卫岗天天订签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wgttd-surge.sgmodule`
- **Whale Cloud (鲸云)** (`Whale Cloud (鲸云)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/whalecloud.sgmodule`
- **是誰在講幹話** (`是誰在講幹話`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/whosis-sayings.sgmodule`
- **无痕去水印** (`无痕去水印`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/whqsy.sgmodule`
- **widgetsmith** (`widgetsmith`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/widgetsmith.sgmodule`
- **Wi-Fi Assist** (`Wi-Fi Assist`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wifi-assist.sgmodule`
- **WiFi万能钥匙** (`WiFi万能钥匙`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wifimasterkey.sgmodule`
- **Wikiwand** (`Wikiwand`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wikiwand.sgmodule`
- **Wink** (`Wink`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wink.sgmodule`
- **温尼伯站** (`温尼伯站`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/winnipegstation.sgmodule`
- **万能变声器** (`万能变声器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wnbsq.sgmodule`
- **黄历面板** (`黄历面板`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wncalendar.sgmodule`
- **五年日记本** (`五年日记本`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wnrjb.sgmodule`
- **万源阅读** (`万源阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wnyd.sgmodule`
- **我爱卡社区管家** (`我爱卡社区管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/woaikacommunitymanager.sgmodule`
- **Wostore (联通沃商店)** (`Wostore (联通沃商店)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wostore.sgmodule`
- **喔知wozi背单词** (`喔知wozi背单词`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wozi.sgmodule`
- **WPS会员** (`WPS会员`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wps-2.sgmodule`
- **WPS@prod** (`WPS@prod`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wps-4.sgmodule`
- **WPS@${env}** (`WPS@${env}`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wps-tpl.sgmodule`
- **WPS每日签到** (`WPS每日签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WPS_checkin.sgmodule`
- **金山文档去广告** (`金山文档去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WPS_Documents_remove_ads.sgmodule`
- **物品指南** (`物品指南`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wpzn.sgmodule`
- **网速测试大师** (`网速测试大师`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wscsds.sgmodule`
- **网速管家** (`网速管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wsgj.sgmodule`
- **悟空遥控器** (`悟空遥控器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wukongremotecontrol.sgmodule`
- **无他相机** (`无他相机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wutacamera.sgmodule`
- **微信读书免费卡解锁** (`微信读书免费卡解锁`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wxds.sgmodule`
- **微信听书** (`微信听书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wxts.sgmodule`
- **网易云svip会员（完全免费不要到处分享）** (`网易云svip会员（完全免费不要到处分享）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wyy-surge.sgmodule`
- **问真八字** (`问真八字`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/wzbz.sgmodule`
- **小伴龙学数学** (`小伴龙学数学`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xblxsx.sgmodule`
- **小包搜题** (`小包搜题`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xbst.sgmodule`
- **爱卡汽车网** (`爱卡汽车网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xcarauto.sgmodule`
- **xfbs** (`xfbs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xfbs.sgmodule`
- **磁力宅播放器去广告** (`磁力宅播放器去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XFuse_remove_ads.sgmodule`
- **习惯管家** (`习惯管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xggj.sgmodule`
- **xgn** (`xgn`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xgn.sgmodule`
- **下厨房** (`下厨房`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiachufang.sgmodule`
- **厦门航空** (`厦门航空`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiamenairlines.sgmodule`
- **虾米音乐** (`虾米音乐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiamimusic.sgmodule`
- **小爱音箱** (`小爱音箱`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoaispeaker.sgmodule`
- **小白智慧打印去广告** (`小白智慧打印去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaobaiPrint_remove_ads.sgmodule`
- **小白学习打印机** (`小白学习打印机`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaobaistudyprinter.sgmodule`
- **小Biu智家** (`小Biu智家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaobiusmarthome.sgmodule`
- **小蚕惠生活 去广告** (`XiaoCan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaoCan.sgmodule`
- **小蚕霸王餐** (`小蚕霸王餐`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaocanbawangcan.sgmodule`
- **小电充电** (`小电充电`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaodianchongdian.sgmodule`
- **小黑盒 去广告** (`XiaoHeiHe`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaoHeiHe.sgmodule`
- **小合拓展** (`小合拓展`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaohetuozhan.sgmodule`
- **小桔充电去广告** (`小桔充电去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaojukejiCharge_remove_ads.sgmodule`
- **小桔科技** (`小桔科技`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaojutechnology.sgmodule`
- **小利生活** (`小利生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaolishenghuo.sgmodule`
- **小芒** (`小芒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomang.sgmodule`
- **小米** (`小米`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomi.sgmodule`
- **小米金融** (`小米金融`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomifinance.sgmodule`
- **小米商城** (`小米商城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomimall.sgmodule`
- **小米打印** (`小米打印`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomiprint.sgmodule`
- **小米音箱去广告** (`小米音箱去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaomiSpeaker_remove_ads.sgmodule`
- **小米运动** (`小米运动`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomisports.sgmodule`
- **小米有品** (`小米有品`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaomiyoupin.sgmodule`
- **小牛** (`小牛`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoniu.sgmodule`
- **小佩宠物** (`小佩宠物`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaopeipet.sgmodule`
- **笑容加** (`笑容加`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaorongjia.sgmodule`
- **小特 - 首选特斯拉中文社区** (`小特 - 首选特斯拉中文社区`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaote.sgmodule`
- **小兔充充** (`小兔充充`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaotuchongchong.sgmodule`
- **小小影视** (`小小影视`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoxiaoyingshi.sgmodule`
- **晓晓优选** (`晓晓优选`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoxiaoyouxuan.sgmodule`
- **小熊艺术** (`小熊艺术`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoxiongart.sgmodule`
- **小熊拦截** (`小熊拦截`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoxiongintercept.sgmodule`
- **小艺** (`小艺`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoyi.sgmodule`
- **小影** (`小影`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoying.sgmodule`
- **小宇宙广告过滤（测试版）** (`小宇宙广告过滤（测试版）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiaoyuzhou-splash-adblock.sgmodule`
- **西窗烛** (`西窗烛`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xichuangzhu.sgmodule`
- **稀饭动漫** (`稀饭动漫`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xifananime.sgmodule`
- **星财富** (`星财富`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xingcaifu.sgmodule`
- **星火英语** (`星火英语`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xinghuoenglish.sgmodule`
- **兴业证券** (`兴业证券`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xingyesecurities.sgmodule`
- **新华网** (`新华网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xinhuanet.sgmodule`
- **新民网** (`新民网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xinmin.sgmodule`
- **新片场** (`新片场`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xinpianchang.sgmodule`
- **心悦俱乐部** (`心悦俱乐部`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xinyueclub.sgmodule`
- **熊猫直播** (`熊猫直播`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xiongmaolive.sgmodule`
- **西施眼** (`西施眼`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xishiyan.sgmodule`
- **小决定** (`小决定`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xjd.sgmodule`
- **xjh51 香蕉视频** (`xjh51 香蕉视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xjh51.sgmodule`
- **香蕉视频** (`香蕉视频`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xjsp.sgmodule`
- **小鸡专注** (`小鸡专注`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xjzz.sgmodule`
- **小鹿声文** (`小鹿声文`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xlsw.sgmodule`
- **xmind思维导图** (`xmind思维导图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xmind.sgmodule`
- **熊猫睡眠** (`熊猫睡眠`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xmsm.sgmodule`
- **XPTV 伪 CMS 源** (`XPTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XPTV.sgmodule`
- **向日葵阅读** (`向日葵阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xrk.sgmodule`
- **雪球** (`snowball`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XueQiu.sgmodule`
- **寻医问药** (`寻医问药`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xunyiwenyao.sgmodule`
- **迅游加速器** (`迅游加速器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xunyouaccelerator.sgmodule`
- **XV暗网破解** (`XV暗网破解`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xv.sgmodule`
- **小熊便签** (`小熊便签`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xxbq.sgmodule`
- **小习惯** (`小习惯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xxg.sgmodule`
- **小熊录屏** (`小熊录屏`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xxlp.sgmodule`
- **小熊油耗** (`小熊油耗`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xxyh.sgmodule`
- **小小优趣** (`小小优趣`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xxyq.sgmodule`
- **小鹦看看** (`小鹦看看`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xykk.sgmodule`
- **新语听书** (`新语听书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xyts.sgmodule`
- **熊掌记** (`熊掌记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xzj.sgmodule`
- **小组件盒子** (`小组件盒子`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xzjhz.sgmodule`
- **新知卫星地图** (`新知卫星地图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/xzwsdt.sgmodule`
- **Yahoo** (`Yahoo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yahoo.sgmodule`
- **鸭奈飞** (`鸭奈飞`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yanaifei.sgmodule`
- **曜影医疗** (`曜影医疗`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yaoyingmedical.sgmodule`
- **亚瑟浏览器** (`亚瑟浏览器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yase.sgmodule`
- **一寸证件照** (`一寸证件照`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yczjz.sgmodule`
- **有道词典** (`有道词典`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ydcd.sgmodule`
- **阅读记录** (`阅读记录`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ydjl.sgmodule`
- **ydm** (`ydm`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ydm-2.sgmodule`
- **ydm-淫荡猫** (`ydm-淫荡猫`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ydm.sgmodule`
- **易查** (`易查`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yicha.sgmodule`
- **易车** (`易车`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yiche.sgmodule`
- **一点资讯** (`一点资讯`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yidiannews.sgmodule`
- **亦飞GIF** (`亦飞GIF`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yifeigif.sgmodule`
- **一号店** (`一号店`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yihaodian.sgmodule`
- **易捷加油** (`易捷加油`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yijiejiayou.sgmodule`
- **医考帮** (`医考帮`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yikaobang.sgmodule`
- **盈宝证券** (`盈宝证券`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yingbaosecurities.sgmodule`
- **盈立智投** (`盈立智投`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yinglizhitou.sgmodule`
- **银盛通** (`银盛通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yinshengtong.sgmodule`
- **银盛小Y管家** (`银盛小Y管家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yinshengxiaoymanager.sgmodule`
- **音悦Tai** (`音悦Tai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yinyuetai.sgmodule`
- **一起考教师** (`一起考教师`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yiqikaojiaoshi.sgmodule`
- **一淘** (`一淘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yitao.sgmodule`
- **一甜相机去广告** (`一甜相机去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Yitian_remove_ads.sgmodule`
- **易校园** (`易校园`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yixiaoyuan.sgmodule`
- **一言** (`一言`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yiyan.sgmodule`
- **翼支付** (`翼支付`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yizhifu.sgmodule`
- **一键换脸** (`一键换脸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yjhl.sgmodule`
- **易截图2** (`易截图2`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yjt2.sgmodule`
- **一木记账** (`一木记账`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ymjz.sgmodule`
- **永安行** (`永安行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yonganxing.sgmodule`
- **永辉** (`永辉`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yonghui.sgmodule`
- **有道云笔记去广告** (`有道云笔记去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YoudaoNote_remove_ads.sgmodule`
- **有道翻译官去广告** (`有道翻译官去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YoudaoTrans_remove_ads.sgmodule`
- **优酷** (`优酷`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youku.sgmodule`
- **优酷视频去广告** (`优酷视频去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YouKu_Video_remove_ads.sgmodule`
- **优酷视频 去广告** (`YoukuVideo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YoukuVideo.sgmodule`
- **友邻优课** (`友邻优课`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youlinyouke.sgmodule`
- **有米** (`有米`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youmi.sgmodule`
- **优书** (`优书`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youshu.sgmodule`
- **Youtube (Music) Enhance** (`Youtube (Music) Enhance`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youtube-3-2.sgmodule`
- **YouTube 去广告** (`YouTube 去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YouTube-ADBlock-Enhanced.sgmodule`
- **YouTube · LLM 翻译字幕** (`YouTube · LLM 翻译字幕`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youtube-llm-captions.sgmodule`
- **YouTube Shorts Cleanup (iOS app)** (`YouTube Shorts Cleanup (iOS app)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youtube-shorts-cleanup-mobile.sgmodule`
- **YouTube Shorts Cleanup** (`YouTube Shorts Cleanup`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youtube-shorts-cleanup.sgmodule`
- **Block YouTube Advertising** (`Block YouTube Advertising`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youtubead-2.sgmodule`
- **YouTube双语翻译** (`YouTube双语翻译`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YouTubeSubtitlesTranslation.sgmodule`
- **有兔阅读(米兔)** (`有兔阅读(米兔)`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youtureading.sgmodule`
- **悠洗APP** (`悠洗APP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youxiapp.sgmodule`
- **游迅网** (`游迅网`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/youxun.sgmodule`
- **悠易互通** (`悠易互通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yoyiinteractive.sgmodule`
- **音频剪辑** (`音频剪辑`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ypjj.sgmodule`
- **一起欺词** (`一起欺词`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yqqc.sgmodule`
- **一书一课** (`一书一课`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ysyk.sgmodule`
- **YTNoProxy** (`YTNoProxy`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ytnoproxy.sgmodule`
- **一天阅读** (`一天阅读`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ytyd.sgmodule`
- **猿辅导** (`猿辅导`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yuanfudao.sgmodule`
- **元聚网络（漫画岛，追书神器，甜瓜小说）** (`元聚网络（漫画岛，追书神器，甜瓜小说）`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yuanjunetwork.sgmodule`
- **元气桌面壁纸** (`元气桌面壁纸`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yuanqi.sgmodule`
- **省钱快报去广告** (`省钱快报去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YueDanBa_remove_ads.sgmodule`
- **阅友去广告** (`阅友去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Yueyou_remove_ads.sgmodule`
- **云宝宝大数据** (`云宝宝大数据`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yunbaobaobigdata.sgmodule`
- **云快充** (`云快充`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yunkuaichong.sgmodule`
- **云麦** (`云麦`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yunmai.sgmodule`
- **好轻去广告** (`好轻去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YunmaiScale_remove_ads.sgmodule`
- **云听** (`云听`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yunting.sgmodule`
- **云之家** (`云之家`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yunzhijia.sgmodule`
- **育学园** (`育学园`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yuxueyuan.sgmodule`
- **一万年日记** (`一万年日记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ywnrj.sgmodule`
- **语文趣配音** (`语文趣配音`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ywqpy.sgmodule`
- **YY去广告** (`YY去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YY_Voice_remove_ads.sgmodule`
- **yyjy1** (`yyjy1`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yyjy1.sgmodule`
- **YY直播平台** (`YY直播平台`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yyliveplatform.sgmodule`
- **YY语音去广告** (`YY语音去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YYVoiceTool_remove_ads.sgmodule`
- **柚子轻断食** (`柚子轻断食`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/yzqds.sgmodule`
- **ZAKER新闻** (`ZAKER新闻`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zakernews.sgmodule`
- **斑马海报** (`斑马海报`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zebra.sgmodule`
- **涨乐财富通** (`涨乐财富通`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhanglecaifutong.sgmodule`
- **掌上道具城** (`掌上道具城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhangshangdaojucheng.sgmodule`
- **掌上公交** (`掌上公交`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhangshanggongjiao.sgmodule`
- **掌上京彩** (`掌上京彩`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhangshangjingcai.sgmodule`
- **掌上鹿城** (`掌上鹿城`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhangshanglucheng.sgmodule`
- **掌上生活** (`掌上生活`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhangshangshenghuo.sgmodule`
- **招财猫直聘** (`招财猫直聘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhaocaimaozhipin.sgmodule`
- **浙里办** (`浙里办`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zheliban.sgmodule`
- **真不卡** (`真不卡`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhenbuka.sgmodule`
- **郑好办** (`郑好办`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhenghaoban.sgmodule`
- **正气助手** (`正气助手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhengqizhushou.sgmodule`
- **直播吧 · 广告域名补充** (`直播吧 · 广告域名补充`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhibo8-adblock-lite.sgmodule`
- **指点天下** (`指点天下`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhidiantianxia.sgmodule`
- **职工普惠** (`职工普惠`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhigongpuhui.sgmodule`
- **知乎App去广告** (`知乎App去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhihu-4-2.sgmodule`
- **Zhihu_Desktop** (`Zhihu_Desktop`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhihu-desktop.sgmodule`
- **知乎** (`知乎`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZhiHu.sgmodule`
- **知乎优化** (`知乎优化`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZhihuOpt.sgmodule`
- **智联招聘净化[墨鱼版]** (`智联招聘`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZhiLianZhaoPinAds.sgmodule`
- **纸条** (`纸条`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhitiao.sgmodule`
- **智行APP** (`智行APP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhixingapp.sgmodule`
- **众邦银行** (`众邦银行`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhongbangbank.sgmodule`
- **中关村** (`中关村`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhongguancun.sgmodule`
- **中华万年历** (`中华万年历`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhonghuawannianli.sgmodule`
- **中通快递** (`中通快递`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhongtongexpress.sgmodule`
- **中油好客e站小程序** (`中油好客e站小程序`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhongyouhaokeestation.sgmodule`
- **中油优途** (`中油优途`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhongyouyoutu.sgmodule`
- **中羽在线** (`中羽在线`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhongyuonline.sgmodule`
- **中华日历** (`中华日历`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhrl.sgmodule`
- **中华诗词库** (`中华诗词库`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhsck.sgmodule`
- **转转 去广告** (`ZhuanZhuan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZhuanZhuan.sgmodule`
- **猪八戒** (`猪八戒`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhubajie.sgmodule`
- **追剧达人** (`追剧达人`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhuijudaren.sgmodule`
- **追书神器** (`追书神器`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhuishushenqi.sgmodule`
- **住这儿** (`住这儿`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zhuzheer.sgmodule`
- **自如** (`自如`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ziru.sgmodule`
- **ziwi签到** (`ziwi签到`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ziwi-surge.sgmodule`
- **指尖笔记** (`指尖笔记`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zjbj.sgmodule`
- **指尖时光** (`指尖时光`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zjsg.sgmodule`
- **证件照高清版** (`证件照高清版`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zjzgqb.sgmodule`
- **站酷高高手** (`站酷高高手`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zkggs.sgmodule`
- **朝暮计划** (`朝暮计划`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zmjh.sgmodule`
- **智能视频抠图** (`智能视频抠图`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/znspkt.sgmodule`
- **指南针GPS** (`指南针GPS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/znz.sgmodule`
- **指南针定位** (`指南针定位`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/znzdw.sgmodule`
- **中关村在线** (`中关村在线`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zol.sgmodule`
- **纵横小说去广告** (`纵横小说去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZongHeng_remove_ads.sgmodule`
- **真题伴侣** (`真题伴侣`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ztbl.sgmodule`
- **字体册** (`字体册`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ztc.sgmodule`
- **最右去广告** (`最右去广告`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZuiYou_remove_ads.sgmodule`
- **佐糖** (`佐糖`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zuotangall.sgmodule`
- **作业帮** (`作业帮`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zuoyebang.sgmodule`
- **真心话大冒险** (`真心话大冒险`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zxhdmx.sgmodule`
- **知音漫客** (`知音漫客`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zymk.sgmodule`
- **杂志天下** (`杂志天下`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/zztx.sgmodule`
<!-- MODULES:END -->

## 手工模块（远程订阅）

以下模块手工维护（`manual-modules.json` 保护，每日拉取不覆盖）：

- **京东Cookie获取** (`JD-Cookie-Capture`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JD-Cookie-Capture.sgmodule`
- **网易云Cookie获取** (`Netease-Cookie`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Netease-Cookie.sgmodule`
- **获取cookie&token合集** (`Wool-Cookies`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Wool-Cookies.sgmodule`
- **内存流量Tailscale实时监控** (`MemoryTraffic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MemoryTraffic.sgmodule`
- **适配可莉插件中心** (`PluginHub`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PluginHub.sgmodule`
- **Network Info Panel** (`Network-Info`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Network-Info.sgmodule`
- **回环地址直连** (`Loopback`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Loopback.sgmodule`
- **Sub-Store(β)** (`Sub-Store`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Sub-Store.sgmodule`
- **Exclude Reserved IP** (`Sukka-Exclude-Reserved-IP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Sukka-Exclude-Reserved-IP.sgmodule`

## 自动更新机制

- GitHub Actions 每天 03:17 UTC（北京时间 11:17）运行，也可手动触发（workflow_dispatch）。
- 每次运行先拉上游 `Stash/` 目录清单自动发现全部 .stoverride（新增模块自动纳入，上游删除的自动移除），写入 `sources.json`，再用 `convert.py` 逐个转换成 `modules/` 下的 .sgmodule；单个模块转换失败会跳过并记录，不影响其他模块。
- 转换结果有变化才 commit，没变化直接结束。

## 转换说明

`convert.py` 为纯 Python 标准库实现（自带 YAML 子集解析器），覆盖：

- 模块头（name/desc/author/homepage/icon/category）与参数（`#!arguments` + `{{{占位}}}` + `#!arguments-desc`）
- 规则（DOMAIN / DOMAIN-SUFFIX / DOMAIN-KEYWORD / IP-CIDR / AND / OR、pre-matching；Stash 专有 no-track 标记移除并在模块头部注释）
- `http.mitm` → `[MITM] hostname = %APPEND% ...`
- `http.mock` → URL Rewrite 的 reject-dict / reject-array（非空 JSON 或非 200 状态码转为 reject-200 / reject 并注释）
- `http.body-rewrite` → `[Body Rewrite]`（http-response-jq 等）
- `http.url-rewrite` / `http.header-rewrite` → 对应段落
- `http.script` / `cron.script` + `script-providers` 远程脚本 → `[Script]`；内嵌 payload 脚本抽取托管到本仓库 `scripts/` 并引用其 raw 链接
- 无 Surge 等价的结构（如 Stash 专有 dns 策略、http.force-http-engine）会跳过并在模块头部注释说明，不会静默丢弃

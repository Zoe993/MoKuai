# Stash-To-Surge

把 [your98k/Rule-Hub](https://github.com/your98k/Rule-Hub) `Stash/` 目录下的全部 Stash 覆写（.stoverride）自动转换成 Surge 模块（.sgmodule）。每天定时拉取上游：自动发现新增模块、重新转换全部模块，有变化才提交，不需要手工维护清单。`exclude.json` 里的模块（如 Stash 专有 DNS 策略 DNSLeakGuard 系列，Surge 无等价功能）自动发现时跳过，不纳入。

## 远程订阅（Surge 模块链接）

在 Surge 里添加模块时填对应链接即可，之后上游更新会自动同步到这里：

<!-- MODULES:BEGIN -->
- **123云盘 去广告** (`123Pan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/123Pan.sgmodule`
- **广告拦截整合版** (`AdBlock.Unified`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AdBlock.Unified.sgmodule`
- **爱回收 去广告** (`AiHuiShou`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AiHuiShou.sgmodule`
- **阿里云盘 去广告** (`Alipan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Alipan.sgmodule`
- **高德地图去广告** (`Amap`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Amap.sgmodule`
- **AppleOS Monitor** (`AppleOSMonitor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppleOSMonitor.sgmodule`
- **AppRaven 会员解锁** (`AppRaven`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppRaven.sgmodule`
- **AppStore Monitor** (`AppStoreMonitor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/AppStoreMonitor.sgmodule`
- **阿基米德 去广告** (`ArchimedesFM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ArchimedesFM.sgmodule`
- **百度地图去广告** (`BaiduMap`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduMap.sgmodule`
- **百度网盘** (`BaiduNetDisk`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduNetDisk.sgmodule`
- **百度贴吧去广告** (`BaiduTieba`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduTieba.sgmodule`
- **百度文库 去广告** (`BaiduWenku`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BaiduWenku.sgmodule`
- **银行类 去广告** (`Bank`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Bank.sgmodule`
- **📺 BiliBili: 🛡️ ADBlock (Stash 原生参数版)** (`Bilibili.ADBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Bilibili.ADBlock.sgmodule`
- **📺 BiliBili: 🌐 Global · 原生参数版** (`BiliBili.Global.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BiliBili.Global.Native.sgmodule`
- **🪐 Biliverse: ⚙️ Enhanced · 原生参数版** (`Biliverse.Enhanced.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Biliverse.Enhanced.Native.sgmodule`
- **📺 BiliBili: 🔀 Redirect · 原生参数版** (`Biliverse.Redirect.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Biliverse.Redirect.Native.sgmodule`
- **波点音乐 去广告** (`BodianMusic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/BodianMusic.sgmodule`
- **菜鸟** (`CaiNiao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CaiNiao.sgmodule`
- **财新 去广告** (`CaiXin`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CaiXin.sgmodule`
- **扫描全能王 解锁会员（基础版）** (`CamScanner`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CamScanner.sgmodule`
- **扫描全能王 解锁至尊会员** (`CamScanner.VIP`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CamScanner.VIP.sgmodule`
- **超格教育 去广告** (`ChaoGeJiaoYu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChaoGeJiaoYu.sgmodule`
- **超星学习通去广告** (`ChaoXingStudy.AdBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChaoXingStudy.AdBlock.sgmodule`
- **车来了 去广告** (`CheLaiLe`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CheLaiLe.sgmodule`
- **中国广电 去广告** (`ChinaBroadnet`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChinaBroadnet.sgmodule`
- **中国移动 去广告** (`ChinaMobile`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChinaMobile.sgmodule`
- **中国联通 去广告** (`ChinaUnicom`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ChinaUnicom.sgmodule`
- **CMS 资源站 去广告** (`CMS_Adblock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CMS_Adblock.sgmodule`
- **彩云天气Pro** (`ColorfulCloudsWeatherPro`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ColorfulCloudsWeatherPro.sgmodule`
- **Cookie & Task** (`CookieTask`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CookieTask.sgmodule`
- **酷安去广告** (`CoolApk.AdBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CoolApk.AdBlock.sgmodule`
- **酷安 链接重定向** (`CoolApk`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CoolApk.sgmodule`
- **小宇宙 去广告** (`CosmosFM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/CosmosFM.sgmodule`
- **携程旅行去广告** (`Ctrip.fmz200`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Ctrip.fmz200.sgmodule`
- **大麦 去广告** (`DaMai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DaMai.sgmodule`
- **得物 去广告** (`DeWu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DeWu.sgmodule`
- **滴滴出行 去广告** (`DiDi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DiDi.sgmodule`
- **叮咚买菜 去广告** (`DingDongMaiCai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DingDongMaiCai.sgmodule`
- **DJ多多去广告** (`DjDuoDuo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DjDuoDuo.sgmodule`
- **豆瓣 去广告** (`DouBan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DouBan.sgmodule`
- **抖音 去广告** (`Douyin_HK`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Douyin_HK.sgmodule`
- **番茄小说去广告** (`DragonRead`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/DragonRead.sgmodule`
- **多邻国解锁会员** (`Duolingo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Duolingo.sgmodule`
- **萤石云视频 去广告** (`Ezviz`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Ezviz.sgmodule`
- **帆书 去广告** (`FanShu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FanShu.sgmodule`
- **粉笔 去广告** (`FenBi`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FenBi.sgmodule`
- **Filmix 会员解锁** (`Filmix`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Filmix.sgmodule`
- **FilmNoir解锁内购** (`FilmNoir.Unlock.v2`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/FilmNoir.Unlock.v2.sgmodule`
- **浮现 Floaty 解锁 Pro** (`Floaty`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Floaty.sgmodule`
- **Forward 订阅转发** (`Forward`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Forward.sgmodule`
- **盒马 去广告** (`Freshippo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Freshippo.sgmodule`
- **GitHub Raw 走 CDN** (`GitHub`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GitHub.sgmodule`
- **GLaDOS** (`GLaDOS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/GLaDOS.sgmodule`
- **闲鱼 去广告** (`Goofish`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Goofish.sgmodule`
- **Google CN 域名跳转** (`Google`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Google.sgmodule`
- **喜马拉雅 去广告** (`HimalayaFM`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HimalayaFM.sgmodule`
- **王者营地 去广告** (`HOK_GameHelper`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HOK_GameHelper.sgmodule`
- **红果短剧去广告** (`HongGuo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HongGuo.sgmodule`
- **HTTPDNS 防绕行** (`HTTPDNSGuard`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HTTPDNSGuard.sgmodule`
- **虎扑去广告** (`HuPu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/HuPu.sgmodule`
- **IPA Manager** (`IPAManager`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IPAManager.sgmodule`
- **爱奇艺 去广告** (`IQIYI`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IQIYI.sgmodule`
- **爱奇艺体育 去广告** (`IQIYI_Ssports`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/IQIYI_Ssports.sgmodule`
- ** iRingo: 📍 Location** (`iRingo.Location.Native`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iRingo.Location.Native.sgmodule`
- **iRingo: WeatherKit** (`iRingo_WeatherKit`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iRingo_WeatherKit.sgmodule`
- **iTunes** (`iTunes`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/iTunes.sgmodule`
- **京东** (`JingDong`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JingDong.sgmodule`
- **京东外卖 去广告** (`JingdongWaimai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/JingdongWaimai.sgmodule`
- **金山文档 去广告** (`KDocs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KDocs.sgmodule`
- **Keep 去广告** (`Keep`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Keep.sgmodule`
- **酷我音乐 去广告** (`KuwoMusic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/KuwoMusic.sgmodule`
- **快手 去广告** (`Kwai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Kwai.sgmodule`
- **Listenify 增强** (`Listenify`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Listenify.sgmodule`
- **瑞幸咖啡 去广告** (`LuckinCoffee`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/LuckinCoffee.sgmodule`
- **马蜂窝 去广告** (`MaFengWo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MaFengWo.sgmodule`
- **买单侠 去广告** (`MaiDuiDui`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MaiDuiDui.sgmodule`
- **芒果TV 去广告** (`MangoTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MangoTV.sgmodule`
- **中国移动云盘 去广告** (`MCloud`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MCloud.sgmodule`
- **美柚 去广告** (`MeetYou`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeetYou.sgmodule`
- **美团** (`MeiTuan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeiTuan.sgmodule`
- **美团外卖 去广告** (`MeituanWaimai`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MeituanWaimai.sgmodule`
- **咪咕视频 去广告** (`MiguVideo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MiguVideo.sgmodule`
- **米游社 去广告** (`miHoYoBBS`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/miHoYoBBS.sgmodule`
- **MyBlockAds** (`MyBlockAds`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/MyBlockAds.sgmodule`
- **网易云音乐** (`NeteaseMusic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NeteaseMusic.sgmodule`
- **NodeSeek & DeepFlood** (`NodeSeek`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/NodeSeek.sgmodule`
- **PandaTV 解除区域限制** (`PandaTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PandaTV.sgmodule`
- **拼多多 去广告** (`PinDuoDuo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/PinDuoDuo.sgmodule`
- **Pinterest 去广告** (`Pinterest`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Pinterest.sgmodule`
- **Porntube VIP 解锁（Stash 参数版）** (`Porntube`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Porntube.sgmodule`
- **QQ 链接解锁** (`QQ`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QQ.sgmodule`
- **QQ音乐 去广告** (`QQMusic`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QQMusic.sgmodule`
- **夸克浏览器 去广告** (`QuarkBrowser`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuarkBrowser.sgmodule`
- **夸克扫描王 去广告** (`QuarkScanKing`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuarkScanKing.sgmodule`
- **去上网 去广告** (`QuShangWang`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QuShangWang.sgmodule`
- **和风天气 去广告** (`QWeather`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/QWeather.sgmodule`
- **铁路12306 去广告** (`Railway12306`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Railway12306.sgmodule`
- **链接重定向合集** (`Redirect`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Redirect.sgmodule`
- **小红书** (`RedNote`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RedNote.sgmodule`
- **Reven** (`Reven`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Reven.sgmodule`
- **RevenueCat** (`RevenueCat`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RevenueCat.sgmodule`
- **RevenueCat 解锁** (`RevenueCat_baby`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/RevenueCat_baby.sgmodule`
- **顺丰速运 去广告** (`SF-Express`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SF-Express.sgmodule`
- **水印猫会员信息解锁（Stash）** (`ShuiYinMao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ShuiYinMao.sgmodule`
- **Soul 去广告** (`Soul`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Soul.sgmodule`
- **开屏广告净化** (`SplashAdGuard`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/SplashAdGuard.sgmodule`
- **Spotify 去广告** (`Spotify`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Spotify.sgmodule`
- **淘宝 去广告** (`TaoBao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaoBao.sgmodule`
- **飞猪 去广告** (`TaobaoTravel`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaobaoTravel.sgmodule`
- **淘票票 去广告** (`TaoPiaoPiao`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TaoPiaoPiao.sgmodule`
- **Telegram 链接跳转** (`Telegram`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Telegram.sgmodule`
- **腾讯文档 去广告** (`TencentDocs`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TencentDocs.sgmodule`
- **TestFlight Monitor** (`TestFlightMonitor`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TestFlightMonitor.sgmodule`
- **迅雷 去广告** (`ThunderCloudDisk`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ThunderCloudDisk.sgmodule`
- **Trakt 增强** (`Trakt`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Trakt.sgmodule`
- **腾讯视频净化** (`TxvideoAD`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/TxvideoAD.sgmodule`
- **UAPI热榜聚合** (`UAPI_HotBoard`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/UAPI_HotBoard.sgmodule`
- **Uki 界面净化** (`UkiPure`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/UkiPure.sgmodule`
- **航旅纵横 去广告** (`Umetrip`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Umetrip.sgmodule`
- **usAge Pro** (`usAgePro`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/usAgePro.sgmodule`
- **V2EX** (`V2EX`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/V2EX.sgmodule`
- **看理想 去广告** (`Vistopia`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Vistopia.sgmodule`
- **志愿汇去广告** (`Volunteer.AdBlock`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/Volunteer.AdBlock.sgmodule`
- **VVebo 修复** (`VVebo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/VVebo.sgmodule`
- **WebPage** (`WebPage`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WebPage.sgmodule`
- **微博去广告** (`WeiBo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/WeiBo.sgmodule`
- **小蚕惠生活 去广告** (`XiaoCan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaoCan.sgmodule`
- **小黑盒 去广告** (`XiaoHeiHe`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XiaoHeiHe.sgmodule`
- **XPTV 伪 CMS 源** (`XPTV`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XPTV.sgmodule`
- **雪球 去广告** (`XueQiu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/XueQiu.sgmodule`
- **优酷视频 去广告** (`YoukuVideo`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YoukuVideo.sgmodule`
- **YouTube 去广告增强版** (`YouTube-ADBlock-Enhanced`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/YouTube-ADBlock-Enhanced.sgmodule`
- **知乎 去广告** (`ZhiHu`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZhiHu.sgmodule`
- **转转 去广告** (`ZhuanZhuan`)
  `https://raw.githubusercontent.com/Zoe993/Stash-To-Surge/main/modules/ZhuanZhuan.sgmodule`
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

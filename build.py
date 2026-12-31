#!/usr/bin/env python3
"""生成 software-watchlist 静态站点。

数据来源：GitHub API（user/starred + releases/latest），抓取结果保存在 data.json。
用法：python3 build.py    # 读取 data.json，输出 index.html
"""
import json, datetime, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today()

CATS = [
    ("android", "Android 应用与系统增强", "Shizuku / Xposed / 去广告 / 阅读 / 追番"),
    ("windows", "Windows 与桌面客户端", "系统增强、右键菜单、启动器、桌面小工具"),
    ("music", "音乐播放与歌词", "播放器、歌词工具、Spotify 定制"),
    ("media", "下载 · 媒体处理 · AI 工具", "yt-dlp 生态、转码、超分、语音转换、翻译"),
    ("server", "自托管与网络服务", "NAS / 面板 / 相册 / 同步 / 代理"),
    ("game", "游戏辅助与自动化", "日常任务、模拟器前端、启动器"),
    ("emu", "模拟器", "PS4 / PSP / Switch"),
    ("ext", "浏览器扩展与脚本", "用户脚本、B 站增强、翻译注入"),
    ("list", "清单 · 教程 · 非软件", "Awesome 列表、面试/学习资料、规则库"),
]

CAT_OF = {}


def s(cat, *names):
    for n in names:
        CAT_OF[n.lower()] = cat


s("android", "samolego/Canta", "aistra0528/Hail", "LSPosed/LSPrivilege", "ReChronoRain/HyperCeiler",
  "gkd-kit/gkd", "YangguangZhou/Monet-All", "chr233/PureNGA", "tumuyan/AnyLauncher", "microg/GmsCore",
  "Team-xManager/xManager", "komikku-app/komikku", "gedoor/legado", "ComicSparks/pikapika",
  "Notsfsssf/pixez-flutter", "xiaoyaocz/flutter_dmzj", "guozhigq/pilipala", "xiaye13579/BBLL",
  "open-ani/animeko", "Predidit/Kazumi", "JunkFood02/Seal", "ImranR98/Obtainium", "T8RIN/ImageToolbox",
  "tumuyan/RealSR-NCNN-Android", "pengchujin/aerial-tv", "mooseIre/update_miui_ota", "czy0729/Bangumi",
  "bb-music/flutter-app")
s("windows", "Tatsu-syo/noMeiryoUI", "zhongyang219/TrafficMonitor", "AlexanderPro/SmartSystemMenu",
  "BluePointLilac/ContextMenuManager", "zetaloop/OFGB", "massgravel/Microsoft-Activation-Scripts",
  "zbezj/HEU_KMS_Activator", "BartoszCichecki/LenovoLegionToolkit", "ayangweb/EcoPaste",
  "Macro-Deck-App/Macro-Deck", "Richasy/LoopbackManager.Desktop", "Tichau/FileConverter",
  "ErrorFlynn/ytdlp-interface", "f-shake/RemoteFFmpegGUI", "chenjing1294/GifCapture", "SDchao/Time2Rest",
  "ZJH365/MediaPlayerPlus", "RuliaReader/Rulia", "BTMuli/TeyvatGuide", "Scighost/Starward",
  "alpha-liu-01/SpeedyNote", "alesimula/wsa_pacman", "Uotan-Dev/UotanToolboxNT", "Richasy/Bili.Copilot",
  "xushengfeng/eSearch", "DanielToyama/WeChatAutoLogin", "ChatGPTNextWeb/NextChat", "lencx/ChatGPT")
s("music", "qier222/YesPlayMusic", "namidaco/namida", "team-spotube/spotube", "WXRIW/Lyricify-App",
  "zhongyang219/MusicPlayer2", "HyPlayer/HyPlayer", "Ferry-200/coriander_player", "lovegaoshi/azusa-player-mobile",
  "amll-dev/applemusic-like-lyrics", "magic-akari/lrc-maker", "chenmozhijin/LDDC", "real-zony/ZonyLrcToolsX",
  "xhongc/music-tag-web", "LoveLiveMusicPlayer/LoveLiveMusicPlayer", "spicetify/cli", "mrpond/BlockTheSpot",
  "gloaysa/whatsplaying")
s("media", "yt-dlp/yt-dlp", "iawia002/lux", "BililiveRecorder/BililiveRecorder", "HIM049/BADownloaderUI",
  "hxz393/BaiduPanFilesTransfers", "icloud-photos-downloader/icloud_photos_downloader", "xfangfang/Macast",
  "nagadomi/waifu2x", "RVC-Project/Retrieval-based-Voice-Conversion-WebUI", "svc-develop-team/so-vits-svc",
  "SakuraLLM/SakuraLLM", "LokerL/tts-vue", "spotDL/spotify-downloader", "10miaomiao/bili-down-out")
s("server", "rclone/rclone", "home-assistant/core", "XiaoMi/ha_xiaomi_home", "1Panel-dev/1Panel",
  "whyour/qinglong", "cloudreve/cloudreve", "photoview/photoview", "notionnext-org/NotionNext",
  "jstaf/onedriver", "canton7/SyncTrayzor", "c0re100/qBittorrent-Enhanced-Edition",
  "clash-verge-rev/clash-verge-rev")
s("game", "LmeSzinc/AzurLaneAutoScript", "MaaAssistantArknights/MaaAssistantArknights",
  "moesnow/March7thAssistant", "babalae/better-genshin-impact", "babalae/bettergi-scripts-list",
  "langren1353/GM_script", "Kin-L/SucroseGameAssistant", "shiokaze/UmamusumeAutoTrainer",
  "gibbed/SteamAchievementManager", "Heroic-Games-Launcher/HeroicGamesLauncher", "taisei-project/taisei")
s("emu", "shadps4-emu/shadPS4", "hrydgard/ppsspp", "triwinds/ns-emu-tools")
s("ext", "uazo/cromite", "hanydd/BilibiliSponsorBlock", "ChinaGodMan/UserScripts", "hymbz/ComicReadScript",
  "BewlyBewly/BewlyBewly", "EhTagTranslation/EhSyringe", "wechatsync/Wechatsync", "juexe/YuqueSync",
  "Adpro-Team/GKD_THS_List", "crimx/ext-saladict")
s("list", "deepseek-ai/awesome-deepseek-integration", "aalansehaiyang/technology-talk", "geekcompany/DeerResume",
  "geekcompany/ResumeSample", "std-microblock/chromatic", "juliuskreutz/stardb-exporter",
  "doocs/source-code-hunter", "techa03/goodsKill", "seemoo-lab/openhaystack", "firasdib/Regex101",
  "SocialSisterYi/bilibili-API-collect", "timschneeb/awesome-shizuku", "RikkaApps/App-Ops-issue-tracker",
  "201206030/novel", "offa/android-foss", "Generator/Awesome-Android-TV-FOSS-Apps",
  "bangumi-users/awesome-bangumi", "jaywcjlove/awesome-mac", "521xueweihan/HelloGitHub",
  "awesome-selfhosted/awesome-selfhosted", "he2121/MyRPCFromZero", "Shenzhi-Wang/Llama3-Chinese-Chat",
  "taowen/awesome-lowcode", "SilenceLove/HXPhotoPicker", "gejun123456/MyBatisCodeHelper-Pro", "NVIDIA/DLSS",
  "YunaiV/Blog", "testerSunshine/12306", "nageoffer/12306", "WindRunnerMax/EveryDay", "ehgen0ng/wuhu",
  "doocs/leetcode", "CyC2018/CS-Notes", "Isotr0py/SakuraLLM-Notebooks", "Mayandev/notion-avatar",
  "WuKongSecurity/SpiderBOX", "tuteng/Best-websites-a-programmer-should-visit-zh", "iCSToCS/CSBook",
  "XIU2/TrackersListCollection", "vcb-s/guides", "fighting41love/funNLP", "521xueweihan/GitHub520")

# 人工确认的口径说明（少数仓库默认语言/描述不足，补一句人话）
NOTE = {
    "open-ani/animeko": "一站式追番 · Bangumi 同步",
    "samolego/Canta": "免 root 卸载系统应用",
    "aistra0528/Hail": "冻结 / 隐藏 / 卸载应用",
    "JunkFood02/Seal": "Android 端 yt-dlp 下载器",
    "ImranR98/Obtainium": "直接从 Release 更新 App",
    "gkd-kit/gkd": "规则点击跳过开屏广告",
    "pengchujin/aerial-tv": "开机自启的干净电视桌面",
    "komikku-app/komikku": "Mihon 系漫画阅读器",
    "gedoor/legado": "阅读 3.0 · 书源阅读器",
    "c0re100/qBittorrent-Enhanced-Edition": "qB 增强版 · 反吸血",
    "clash-verge-rev/clash-verge-rev": "Tauri 写的代理客户端 GUI",
    "rclone/rclone": "云存储 rsync · 挂载同步",
    "whyour/qinglong": "定时任务 / 脚本面板",
    "cloudreve/cloudreve": "自建网盘",
    "photoview/photoview": "自建相册",
    "1Panel-dev/1Panel": "Linux 服务器面板",
    "jstaf/onedriver": "Linux 上挂载 OneDrive",
    "notionnext-org/NotionNext": "Notion 转静态博客",
    "home-assistant/core": "智能家居中枢",
    "XiaoMi/ha_xiaomi_home": "米家接入 Home Assistant",
    "yt-dlp/yt-dlp": "命令行视频下载的事实标准",
    "iawia002/lux": "Go 写的视频下载 CLI",
    "BililiveRecorder/BililiveRecorder": "B 站直播自动录制",
    "nagadomi/waifu2x": "二次元图片超分（老牌）",
    "RVC-Project/Retrieval-based-Voice-Conversion-WebUI": "10 分钟语音克隆 / 变声",
    "svc-develop-team/so-vits-svc": "歌声转换 · 已停更",
    "SakuraLLM/SakuraLLM": "日→中轻小说 / Galgame 翻译模型",
    "LokerL/tts-vue": "微软 TTS 桌面工具",
    "spicetify/cli": "Spotify 客户端换皮 / 插件",
    "mrpond/BlockTheSpot": "Spotify 去广告补丁",
    "xhongc/music-tag-web": "音乐标签刮削 Web 端",
    "chenmozhijin/LDDC": "逐字歌词下载匹配",
    "magic-akari/lrc-maker": "歌词滚动姬",
    "amll-dev/applemusic-like-lyrics": "Apple Music 风歌词组件",
    "qier222/YesPlayMusic": "网易云第三方桌面端",
    "team-spotube/spotube": "Spotify 免费听歌客户端",
    "namidaco/namida": "本地 + YouTube 音乐播放器",
    "WXRIW/Lyricify-App": "Spotify / 网易云滚动歌词",
    "MaaAssistantArknights/MaaAssistantArknights": "明日方舟一键长草",
    "moesnow/March7thAssistant": "星穹铁道日常自动化",
    "babalae/better-genshin-impact": "原神自动化（BetterGI）",
    "LmeSzinc/AzurLaneAutoScript": "碧蓝航线脚本",
    "shadps4-emu/shadPS4": "PS4 模拟器",
    "hrydgard/ppsspp": "PSP 模拟器",
    "triwinds/ns-emu-tools": "Switch 模拟器安装 / 更新器",
    "Heroic-Games-Launcher/HeroicGamesLauncher": "Epic / GOG 启动器",
    "gibbed/SteamAchievementManager": "Steam 成就管理",
    "taisei-project/taisei": "东方同人弹幕游戏",
    "uazo/cromite": "去广告 Chromium 分支",
    "hanydd/BilibiliSponsorBlock": "B 站跳过恰饭片段",
    "BewlyBewly/BewlyBewly": "B 站首页美化扩展",
    "ChinaGodMan/UserScripts": "油猴脚本合集",
    "crimx/ext-saladict": "划词翻译 / 词典",
    "xushengfeng/eSearch": "截屏 OCR 搜索贴图",
    "ayangweb/EcoPaste": "跨平台剪贴板管理",
    "zhongyang219/TrafficMonitor": "任务栏网速 / CPU 悬浮窗",
    "BluePointLilac/ContextMenuManager": "Win 右键菜单管理",
    "Tatsu-syo/noMeiryoUI": "Windows 字体替换",
    "zetaloop/OFGB": "一键关 Win11 广告",
    "massgravel/Microsoft-Activation-Scripts": "Windows / Office 激活脚本",
    "Tichau/FileConverter": "右键批量转格式",
    "ErrorFlynn/ytdlp-interface": "yt-dlp 图形界面",
    "Macro-Deck-App/Macro-Deck": "把手机 / 平板当宏键盘",
    "BartoszCichecki/LenovoLegionToolkit": "拯救者控制中心替代",
    "Uotan-Dev/UotanToolboxNT": "安卓 / OpenHarmony 工具箱",
    "alesimula/wsa_pacman": "WSA 应用安装器",
    "Richasy/Bili.Copilot": "B 站 Windows 原生客户端",
    "Scighost/Starward": "米哈游游戏启动器",
    "ChatGPTNextWeb/NextChat": "自部署 AI 聊天前端",
    "lencx/ChatGPT": "ChatGPT 桌面壳 · 已停更",
    "alpha-liu-01/SpeedyNote": "轻量笔记 + PDF 批注",
    "RuliaReader/Rulia": "Windows 漫画阅读器",
    "BTMuli/TeyvatGuide": "原神攻略桌面工具",
    "f-shake/RemoteFFmpegGUI": "FFmpeg Web + Win 前端",
    "10miaomiao/bili-down-out": "B 站缓存导出",
    "hxz393/BaiduPanFilesTransfers": "百度网盘批量转存",
    "icloud-photos-downloader/icloud_photos_downloader": "iCloud 照片批量下载",
    "xfangfang/Macast": "DLNA 投屏接收端 · 已停更",
    "spotDL/spotify-downloader": "Spotify 歌单下载",
    "HIM049/BADownloaderUI": "BA 图集下载器",
    "wechatsync/Wechatsync": "一文多平台分发",
    "Adpro-Team/GKD_THS_List": "GKD 第三方规则订阅",
    "timschneeb/awesome-shizuku": "Shizuku 生态清单",
    "offa/android-foss": "Android FOSS 清单",
    "521xueweihan/GitHub520": "修 GitHub 图裂 / 慢",
    "XIU2/TrackersListCollection": "每日更新的 BT Tracker 列表",
}


def load():
    with open(os.path.join(HERE, "data.json"), encoding="utf-8") as f:
        return json.load(f)


def days_since(d):
    try:
        return (TODAY - datetime.date.fromisoformat(d)).days
    except Exception:
        return None


def fmt_star(n):
    if n >= 10000:
        return "%.1f 万" % (n / 10000)
    if n >= 1000:
        return "%.1f k" % (n / 1000)
    return str(n)


def status_of(it):
    """返回 (文案, css class)。口径：以最近提交与最新发版的时间差判断。"""
    dp, dr = days_since(it["pushed"]), days_since(it["release_at"] or "")
    if it.get("archived"):
        return "已归档", "b-dead"
    if dp is None:
        return "未知", "b-mute"
    if dp > 365:
        return "停更 1 年+", "b-dead"
    if dp > 180:
        return "停更半年+", "b-warn"
    if dr is not None and dr > 45:
        return "有新提交未发版", "b-info"
    return "活跃", "b-ok"


def esc(t):
    return html.escape(t or "", quote=True)


def short(t, n=46):
    t = (t or "").replace("\n", " ").strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def build():
    data = load()
    items = []
    for r in data:
        cat = CAT_OF.get(r["full"].lower())
        assert cat, "未分类：" + r["full"]
        it = dict(r)
        it["cat"] = cat
        it["note"] = NOTE.get(r["full"]) or short(r["desc"])
        it["status"], it["cls"] = status_of(it)
        it["dp"] = days_since(it["pushed"])
        it["dr"] = days_since(it["release_at"] or "")
        items.append(it)

    by_cat = {c: [x for x in items if x["cat"] == c] for c, _, _ in CATS}
    for c in by_cat:
        by_cat[c].sort(key=lambda x: (x["dp"] if x["dp"] is not None else 9999))

    soft = [x for x in items if x["cat"] != "list"]
    active = [x for x in soft if x["status"] == "活跃"]
    pending = [x for x in soft if x["status"] == "有新提交未发版"]
    stale = [x for x in soft if x["status"] in ("停更半年+", "停更 1 年+", "已归档")]
    week = [x for x in soft if (x["dp"] is not None and x["dp"] <= 7)]

    # ---------- 行渲染 ----------
    def row(x):
        ver = "—"
        if x["release_tag"]:
            ver = '<a class="tag" href="%s" target="_blank" rel="noopener">%s</a>' % (
                esc(x["release_url"]), esc(x["release_tag"][:26]))
        rel_d = x["release_at"] or "—"
        star = '<span class="star">%s</span>' % fmt_star(x["star"])
        lang = ('<span class="lang">%s</span>' % esc(x["lang"])) if x["lang"] else ""
        return (
            '<tr data-cat="%s" data-k="%s">'
            '<td class="p"><a href="https://github.com/%s" target="_blank" rel="noopener">%s</a>'
            '<div class="note">%s</div></td>'
            '<td class="v">%s</td><td class="d">%s</td><td class="d">%s</td>'
            '<td class="s">%s%s</td><td class="st"><span class="badge %s">%s</span></td></tr>'
        ) % (
            x["cat"], esc((x["full"] + " " + x["note"]).lower()),
            esc(x["full"]), esc(x["full"]),
            esc(x["note"]), ver, rel_d, esc(x["pushed"]),
            star, lang, x["cls"], x["status"],
        )

    def section(key, title, sub):
        rows = by_cat[key]
        if not rows:
            return ""
        stubs = "".join(row(x) for x in rows)
        return """
<section id="c-%s" class="cat">
  <h2>%s <em>%d</em></h2>
  <p class="sub">%s</p>
  <div class="tw"><table>
  <thead><tr><th>项目</th><th>最新版本</th><th>发版</th><th>最近提交</th><th>Star</th><th>状态</th></tr></thead>
  <tbody>%s</tbody></table></div>
</section>""" % (key, esc(title), len(rows), esc(sub), stubs)

    sections = "".join(section(c, t, s) for c, t, s in CATS)

    chips = '<button class="chip on" data-f="all">全部 <i>%d</i></button>' % len(items)
    chips += "".join(
        '<button class="chip" data-f="%s">%s <i>%d</i></button>' % (c, t.split(" ·")[0], len(by_cat[c]))
        for c, t, _ in CATS)

    def minilist(lst, mode, empty="暂无"):
        if not lst:
            return '<p class="empty">%s</p>' % empty
        def tail(x):
            if mode == "release":
                return ("距上个版本 %s 天" % x["dr"]) if x["dr"] is not None else "未发过版"
            return ("%s 天未提交" % x["dp"]) if x["dp"] is not None else ""
        return "<ul class=\"mini\">" + "".join(
            '<li><a href="https://github.com/%s" target="_blank" rel="noopener">%s</a>'
            '<span>%s</span></li>' % (esc(x["full"]), esc(x["full"]), tail(x))
            for x in lst[:16]) + "</ul>"

    generated = TODAY.isoformat()
    doc = TEMPLATE.format(
        n=len(items), ncat=len(CATS), nactive=len(active), npend=len(pending), nsoft=len(soft),
        nstale=len(stale), nweek=len(week), generated=generated,
        chips=chips, sections=sections,
        pend=minilist(pending, "release"), stale=minilist(stale, "commit"),
    )
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(doc)
    print("ok", len(items), "项目 →  index.html")


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>软件清单 · 我 star 的 APP 与软件</title>
<style>
:root{{--bg:#faf8f4;--card:#fff;--ink:#2b2723;--mute:#7d7469;--gold:#a8792e;--accent:#7a4b2a;--line:#e8e2d8}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:var(--accent);text-decoration:none}}a:hover{{text-decoration:underline}}
nav.top{{display:flex;gap:14px;align-items:center;font-size:14px;padding:14px 22px;border-bottom:1px solid var(--line);color:var(--mute);background:#fffbf6}}
nav.top a{{color:var(--gold)}}
nav.top .sep{{margin-left:auto}}
.wrap{{max-width:1120px;margin:0 auto;padding:38px 22px 70px}}
h1{{font-size:30px;line-height:1.3;margin:0 0 10px;letter-spacing:.5px}}
.lede{{color:var(--mute);margin:0 0 26px;font-size:15px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:0 0 30px}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}}
.stat b{{display:block;font-size:24px;color:var(--accent);font-weight:600;line-height:1.2}}
.stat span{{font-size:13px;color:var(--mute)}}
.tools{{position:sticky;top:0;z-index:9;background:linear-gradient(var(--bg) 78%,rgba(250,248,244,.6));padding:10px 0 12px;margin:0 0 6px}}
input.search{{width:100%;padding:11px 14px;border:1px solid var(--line);border-radius:10px;background:#fff;font-size:15px;color:var(--ink);outline:none}}
input.search:focus{{border-color:var(--gold);box-shadow:0 0 0 3px rgba(168,121,46,.12)}}
.chips{{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0}}
.chip{{border:1px solid var(--line);background:#fff;color:var(--mute);border-radius:999px;padding:6px 14px;font-size:13px;cursor:pointer;font-family:inherit}}
.chip i{{font-style:normal;opacity:.55;margin-left:2px}}
.chip.on{{background:var(--accent);border-color:var(--accent);color:#fff}}
.chip.on i{{opacity:.8}}
section.cat{{margin:34px 0 0}}
h2{{font-size:20px;margin:0 0 4px;padding-left:11px;border-left:4px solid var(--gold);line-height:1.35}}
h2 em{{font-style:normal;font-size:13px;color:var(--mute);font-weight:400;margin-left:6px}}
.sub{{color:var(--mute);font-size:13px;margin:0 0 12px;padding-left:15px}}
.tw{{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:14px;min-width:820px}}
thead th{{text-align:left;font-weight:500;font-size:12px;color:var(--mute);padding:11px 12px;border-bottom:1px solid var(--line);white-space:nowrap;background:#fffdfa}}
tbody td{{padding:11px 12px;border-bottom:1px solid #f2eee7;vertical-align:top}}
tbody tr:last-child td{{border-bottom:none}}
tbody tr:hover td{{background:#fffcf5}}
td.p{{min-width:250px}}
td.p>a{{font-weight:600;font-size:14.5px;word-break:break-word}}
td.p .note{{color:var(--mute);font-size:12.5px;line-height:1.5;margin-top:2px}}
td.v,td.d{{white-space:nowrap;color:#5a5249}}
td.d{{font-variant-numeric:tabular-nums;font-size:13px}}
a.tag{{display:inline-block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;background:#f4efe6;color:var(--accent);padding:2px 7px;border-radius:5px}}
a.tag:hover{{background:#ede5d6;text-decoration:none}}
.star{{font-variant-numeric:tabular-nums;font-weight:600;color:var(--accent)}}
.lang{{display:block;font-size:11.5px;color:#a79e92;margin-top:1px}}
.badge{{display:inline-block;font-size:12px;padding:2px 9px;border-radius:999px;white-space:nowrap}}
.b-ok{{background:#e9f2e6;color:#3f6b36}}
.b-info{{background:#eaf0f7;color:#3a5b7d}}
.b-warn{{background:#f8eeda;color:#8a6420}}
.b-dead{{background:#f6e7e5;color:#8c4238}}
.b-mute{{background:#f0ede8;color:#8b8277}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin:16px 0 0}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.card h3{{margin:0 0 8px;font-size:15px;border:none;padding:0}}
.card h3 span{{color:var(--mute);font-weight:400;font-size:13px;margin-left:6px}}
ul.mini{{list-style:none;margin:0;padding:0;font-size:13.5px}}
ul.mini li{{display:flex;justify-content:space-between;gap:10px;padding:5px 0;border-bottom:1px dashed #f0ebe3}}
ul.mini li:last-child{{border-bottom:none}}
ul.mini li span{{color:#a79e92;font-size:12px;white-space:nowrap}}
p.empty{{color:#a79e92;font-size:13px;margin:0}}
.note-block{{background:#fffbf3;border:1px solid #efe4cd;border-radius:12px;padding:16px 18px;font-size:14px;color:#6b6156;margin:30px 0 0}}
.note-block b{{color:var(--accent)}}
footer{{margin:44px 0 0;padding-top:18px;border-top:1px solid var(--line);color:#a79e92;font-size:13px;display:flex;gap:14px;flex-wrap:wrap}}
.hide{{display:none}}
@media(max-width:640px){{
  h1{{font-size:24px}}.wrap{{padding:26px 14px 60px}}
  .tools{{position:static}}
  td.p{{min-width:180px}}table{{min-width:660px}}
}}
</style>
</head>
<body>
<nav class="top"><a href="https://ganbarubyyy.github.io/myArticles/">← 文章目录</a><span class="sep">software-watchlist · GanbaRubyyy</span></nav>
<div class="wrap">
<h1>我 star 的、关注的、需要更新的 APP 与软件</h1>
<p class="lede">GitHub Star 清单的可筛选视图。{n} 个仓库按用途分成 {ncat} 类，标注最新发行版、最近提交与「是否需要更新」，用来盯版本、找替代、清理停更项目。下表的活跃度统计只覆盖软件类 {nsoft} 个仓库，清单 / 教程类不参与判断。数据抓取于 {generated}。</p>

<div class="stats">
  <div class="stat"><b>{n}</b><span>收录仓库</span></div>
  <div class="stat"><b>{nactive}</b><span>软件 · 近半年仍在更新</span></div>
  <div class="stat"><b>{npend}</b><span>软件 · 有新提交未发版</span></div>
  <div class="stat"><b>{nstale}</b><span>软件 · 停更半年以上</span></div>
  <div class="stat"><b>{nweek}</b><span>软件 · 最近 7 天有提交</span></div>
</div>

<div class="cards">
  <div class="card"><h3>有新提交、还没发版<span>可蹲下一个版本 · 共 {npend} 个</span></h3>{pend}</div>
  <div class="card"><h3>该考虑换掉或自建分支<span>停更半年以上 · 共 {nstale} 个</span></h3>{stale}</div>
</div>

<div class="tools">
  <input class="search" id="q" type="search" placeholder="搜项目名、中文说明、语言…  例如 播放器 / Kotlin / 模拟器">
  <div class="chips" id="chips">{chips}</div>
</div>

{sections}

<div class="note-block">
<b>这份清单怎么用：</b>「最新版本」取各仓库 <code>releases/latest</code>，没有发版习惯的项目显示「—」；「状态」按最近一次 commit 与最新发版的时间差判断——超过 45 天没发版算<b>有新提交未发版</b>，超过 180 天无提交算<b>停更半年+</b>，超过 365 天或仓库已归档算<b>停更 1 年+</b>。状态只反映代码活跃度，不代表软件不能用；像 so-vits-svc、Macast 这类已停更但仍可离线使用的项目，我照样留着。
</div>

<footer>
  <span>数据：GitHub API（starred + releases）</span>
  <span>生成：{generated}</span>
  <span><a href="data.json">data.json</a> · <a href="https://github.com/GanbaRubyyy/software-watchlist">仓库源码</a></span>
</footer>
</div>
<script>
(function(){{
  var q=document.getElementById('q'),chips=document.getElementById('chips'),cur='all';
  function apply(){{
    var k=(q.value||'').trim().toLowerCase();
    document.querySelectorAll('section.cat').forEach(function(sec){{
      var rows=sec.querySelectorAll('tbody tr'),shown=0;
      rows.forEach(function(tr){{
        var okCat=(cur==='all'||tr.dataset.cat===cur);
        var okK=(!k||tr.dataset.k.indexOf(k)>-1);
        var show=okCat&&okK;tr.classList.toggle('hide',!show);if(show)shown++;
      }});
      sec.classList.toggle('hide',shown===0);
    }});
  }}
  chips.addEventListener('click',function(e){{
    var b=e.target.closest('.chip');if(!b)return;
    chips.querySelectorAll('.chip').forEach(function(x){{x.classList.remove('on')}});
    b.classList.add('on');cur=b.dataset.f;apply();
  }});
  q.addEventListener('input',apply);
}})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()

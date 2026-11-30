# -*- coding: utf-8 -*-
"""供应链雷达周更脚本（2026-11-30）

标准：ee6be6d —— 权威来源 / 交叉验证 / 来源可溯 / 中英双语
- 四栏固定顺序：重点新闻 → 热门议题 → 研究瞭望 → 应用风向
- verified=True 仅用于 ≥2 家独立媒体（或独立研究机构）佐证的条目
- 同步两处：docs/radar-data.json 与 docs/index.html 内嵌 <script id="embeddedRadar">
幂等：整份重建，重复执行结果一致。

本期收录区间：2026-11-24 ~ 2026-11-30
本期单源条目（verified=False，如实标注）：
  - 热门议题「四大洲港口罢工拥堵预警」：贸促会/网易/同花顺/新浪/慈溪外贸均属同一份预警通稿转载
  - 热门议题「美 20% 产能过剩关税 + 成本转嫁」：美方为拟议、纽约联储/税收基金会数字经单一中文稿转述
  - 研究瞭望「韧性超越降本」：DP World 有官方新闻稿，但 Gartner 2031/中物联数字为报告聚合站转述
  - 应用风向「DHL 巴西旺季」：核心数字出自 DHL 自述，Skyline Wire 系转述 CPG Click 同一稿
选题已避开上期（11-23）重复：洛杉矶/长滩罢工叫停、北欧到港 131%、胡塞警告撤离+战争险、
双子星复航苏伊士、WCI 四连跌 4176、路由器停飞、301 再延两月、世界航商大会、
Gartner 减员调查、麦肯锡 83%/50%、安永中物联双报告、DHL 9000 台机器人、移动大模型 85%、天津港 ART。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
JSON_PATH = DOCS / "radar-data.json"
HTML_PATH = DOCS / "index.html"

UPDATED_AT = "2026-11-30T18:10:00+08:00"

COLORS = ["#e05656", "#f0a13a", "#5b8cff", "#35c2b0"]


def S(label, url):
    return {"label": label, "url": url}


def IT(zh_t, en_t, zh_d, en_d, sources, verified):
    return {
        "title": {"zh": zh_t, "en": en_t},
        "desc": {"zh": zh_d, "en": en_d},
        "sources": sources,
        "verified": verified,
    }


# ---------------- 重点新闻 / Key News ----------------
KEY_NEWS = [
    IT(
        "沙特红海港口“暗船化”：10 月可追溯挂靠暴跌 74%、170 余艘船关闭 AIS，胡塞威胁从“涉沙船舶”扩大到所有挂靠船舶",
        "Saudi Red Sea ports go dark: traceable calls fell 74% in October and over 170 ships switched off AIS, as Houthi threats widen from Saudi-linked vessels to all port callers",
        "《劳氏日报》海事情报（Lloyd's List Intelligence）11 月 27 日数据：10 月外国可追溯货船挂靠沙特 10 个红海港口的次数同比暴跌 74%，4—5 月该月均超过 500 艘次、7 月胡塞宣布“海上禁运”时已降至 420 艘次。跌幅在能源港最剧烈——吉赞港 10 月仅录得 1 艘次可追溯挂靠（6 月 31 艘），延布港 12 艘次、同比 -87%，阿卜杜拉国王港从 6 月 40 艘次降至 10 月 6 艘次；可追溯原油及成品油轮挂靠从 7 月 100 余艘次跌至 10 月个位数。但卫星图像显示港口并未停摆：大量船舶关闭 AIS 后继续靠泊，沙特外海 AIS 信号中断超 24 小时的艘次从 7 月 28 次升至 9、10 月各逾 230 次，每月 170 余艘船“暗航”（2025 年月均仅 22 艘）。风险口径本周升级：胡塞发言人萨雷亚公布的地图把吉达、吉赞、延布及法赫德国王港列为目标，威胁不再限于船舶归属或贸易史；11 月 25 日晚胡塞宣称对吉达、吉赞两港发动两轮行动“均造成损坏”，沙特联军仅确认吉赞港被一枚投射物击中、造成“轻微损失”且无平民伤亡，并称在吉达港附近拦截一架无人机——双方说法并列，本条不采信单方。风险分析人士提醒，关闭 AIS 几乎起不到保护作用，胡塞仍能识别曾挂靠沙特港口的船舶。",
        "Lloyd's List Intelligence reported on 27 November that traceable foreign cargo-vessel calls at Saudi Arabia's ten Red Sea ports fell 74% year on year in October, down from more than 500 a month in April and May and 420 in July, when the Houthis declared a maritime embargo. The drop was sharpest at energy ports: Jizan recorded just one traceable call in October (31 in June), Yanbu 12 (down 87% year on year), and King Abdullah Port six (from 40 in June); traceable crude and product tanker calls slid from over 100 in July to single digits in October. Satellite imagery, however, shows the ports remain busy — many vessels keep calling with AIS switched off. AIS gaps exceeding 24 hours off Saudi Arabia rose from 28 in July to more than 230 in each of September and October, with over 170 vessels operating dark per month (2025 monthly average: 22). The threat widened this week: Houthi spokesman Yahya Saree published maps naming Jeddah, Jizan, Yanbu and King Fahd Port as targets, no longer tying warnings to vessel ownership or trading history. On the evening of 25 November the Houthis claimed two rounds of attacks on Jeddah and Jizan ports that 'caused damage', while the Saudi-led coalition confirmed only a projectile hitting Jizan with 'minor damage' and no civilian casualties, plus a drone intercepted near Jeddah — both accounts are carried in parallel and neither is endorsed here. Analysts caution that turning off AIS offers little protection, as the Houthis can still identify vessels that have called at Saudi ports.",
        [
            S("Lloyd's List（11-27 原文：可追溯挂靠 -74%、吉赞 1 艘次、延布 -87%、AIS 断档 28→230+）", "https://www.lloydslist.com/LL1159365/Saudi-Red-Sea-port-calls-plunge-as-houthi-threat-drives-shipping-dark"),
            S("Kuehne+Nagel myKN（全文转载 Lloyd's List：170 艘暗航、2025 月均 22 艘、油轮 100+→个位数）", "https://mykn.kuehne-nagel.com/news/article/saudi-red-sea-port-calls-plunge-as-houthi"),
            S("航贸瞭望塔 / 新浪（中文详情：断崖式下跌系“暗船化”而非消失）", "https://k.sina.com.cn/article_5953190046_162d6789e06703ygtb.html"),
            S("As Agents Only（11-25：胡塞威胁地图、联军确认吉赞轻微损失、曾 0 起港口袭击）", "https://asagentsonly.com/briefings/houthi-threat-jeddah-yanbu-red-sea-calls"),
        ],
        True,
    ),
    IT(
        "霍尔木兹海峡新一轮袭船升级：LNG 船触雷起火、三艘油轮与一艘散货船中弹，伊拉克方向净出口降至 750 万桶/日",
        "New wave of Hormuz ship attacks: an LNG carrier hit a mine and burned, three tankers and a bulker were struck, and net transits fell to 7.5 million bpd",
        "新华社德黑兰 11 月 25 日电：伊朗伊斯兰革命卫队海军当天声明，一艘液化天然气运输船在霍尔木兹海峡触雷爆炸起火，称该船关闭定位系统、走未经伊方许可的航道——此为伊方单方口径，尚无独立机构核实。同期海上实际事件有多方佐证：英国海事贸易行动办公室（UKMTO）11 月 24 日把此前一起事件重新分类为三起独立袭击，三艘利比里亚籍油轮 Bahrain Prosperity、Cameroon Prosperity、Romania Prosperity 于 11 月 22 日被不明投射物击中、船员均安全、仍能续航；同日巴拿马籍散货船 CTI Helen 在阿联酋 Khor Fakkan 外锚地被击中起火、无人员伤亡。区域袭击计数升至本轮冲突以来最高。定价端首次与风险同向：据巴克莱口径，经海峡直接过境的净出口已降至约 750 万桶/日，WTI 在两个交易日累涨逾 4% 后于 84 美元附近，布伦特反弹至略低于 95 美元/桶；11 月 24 日美国制裁二十余家兑换所。需要提示口径差异：伊方把触雷归咎于“走未许可航道”，并警告无视通航规定的船只将面临触雷风险；UKMTO 仅确认“被不明投射物击中”，未认定武器类型或责任方。",
        "Xinhua reported from Tehran on 25 November that Iran's Revolutionary Guard Navy said an LNG carrier struck a mine, exploded and caught fire in the Strait of Hormuz, claiming the vessel had switched off its tracking and taken an unauthorised route — an Iranian claim not independently verified. The underlying incidents have wider corroboration: UKMTO on 24 November reclassified one earlier report as three separate attacks, after three Liberia-flagged tankers — Bahrain Prosperity, Cameroon Prosperity and Romania Prosperity — were hit by unidentified projectiles on 22 November, with all crew safe and the ships able to continue. The same day, the Panama-flagged bulk carrier CTI Helen was struck and caught fire at anchor off Khor Fakkan in the UAE, with no casualties. The count of attacks in the waterway is at its highest this conflict. Prices moved with risk for the first time: Barclays puts net direct transits through the strait at about 7.5 million barrels a day, with WTI near US$84 after a two-day gain of over 4% and Brent back just under US$95; the US sanctioned more than 20 exchange houses on 24 November. Note the competing accounts: Iran blames mines on 'unauthorised routes' and warns of further risk, while UKMTO confirms only strikes by unidentified projectiles and attributes neither weapon nor responsibility.",
        [
            S("新华社（德黑兰 11-25：革命卫队称 LNG 船触雷起火、走未许可航道）", "https://www.toutiao.com/article/7712241472107545123/"),
            S("Seatrade Maritime / SMMBD（Vanguard Tech：三艘利比里亚籍油轮、CTI Helen 散货船、UKMTO 三起警告）", "https://www.smmbd.org/houthis-threaten-saudi-ports-as-four-ships-attacked-near-hormuz"),
            S("The Logistic News（11-25：油轮被不明投射物击中、船员安全、损失与环境impact未知）", "https://thelogisticnews.com/houthis-warn-saudi-red-sea-ports-of-potential-retaliation-following-hodeidah-strikes"),
            S("Sembr / 巴克莱（净出口降至 750 万桶/日、WTI 84、布伦特 95 美元下方、伊方口径并列）", "https://sembr.live/digests/hormuz-strait-20261126"),
        ],
        True,
    ),
    IT(
        "商务部再暂停镓、锗、锑、超硬材料对美出口管制两个月：11 月 28 日至 2027 年 1 月 27 日，接续 2025 年第 72 号公告",
        "China extends suspension of gallium, germanium, antimony and superhard-material export controls to the US by two months, to 27 January 2027",
        "商务部 11 月 24 日发布 2026 年第 59 号公告：经批准，自 2026 年 11 月 28 日起至 2027 年 1 月 27 日，继续暂停实施 2024 年第 46 号公告第二款——即原则上不予许可镓、锗、锑、超硬材料相关两用物项对美出口，并对石墨两用物项输美实施更严格的最终用户与最终用途审查。该暂停期接续 2025 年第 72 号公告确定、于 2026 年 11 月 27 日届满的安排；2024 年第 46 号公告第一款“禁止两用物项对美国军事用户或军事用途出口”继续适用。时间点与中美经贸磋商节奏一致：11 月 23—24 日中美贸易理事会项下农业工作组首次会议在北京举行，双方就农产品监管、市场准入与非关税壁垒交流。同一窗口内，美方 301 关税豁免与港口费暂停延至 2027 年 1 月 9—10 日（见前期雷达），但美方 11 月 26 日又放出拟以“结构性产能过剩关税”对部分国家加税、对华补足至 20% 的风声；中方外交部回应称“产能过剩是伪命题”，反对以此进行政治操弄。本条仅陈述已生效的官方公告与双方公开表态，对尚未落地的美方拟议不作既成事实处理。",
        "China's Ministry of Commerce issued Announcement No. 59 on 24 November, extending the suspension of Article 2 of its 2024 Announcement No. 46 from 28 November 2026 to 27 January 2027. Article 2 had in principle denied export licences for gallium, germanium, antimony and superhard materials to the US and imposed stricter end-user and end-use checks on graphite exports. The suspension continues an arrangement set by 2025 Announcement No. 72, which expires on 27 November 2026; Article 1 — banning dual-use exports to US military users or for military use — remains in force. The timing tracks the Sino-US trade calendar: the first meeting of the agriculture working group under the China-US Trade Council was held in Beijing on 23–24 November, covering regulatory issues, market access and non-tariff barriers. In the same window the US extended Section 301 exemptions and port-fee suspensions to 9–10 January 2027 (covered in an earlier issue), while on 26 November Washington floated a 'structural overcapacity tariff' that could lift the rate on Chinese goods to 20%; China's foreign ministry called overcapacity a 'false proposition' and rejected political manipulation. This item states only the official measure in force and public statements, and does not treat the US proposal as enacted.",
        [
            S("商务部 2026 年第 59 号公告（全文：11-28 至 2027-01-27 暂停第二款）", "https://www.toutiao.com/article/7711669237249376822/"),
            S("清华大学 CIFER《2026 年中美贸易争端大事记》（59 号公告 + 11-23/24 农业工作组会议）", "https://cifer.pbcsf.tsinghua.edu.cn/info/1161/3631.htm"),
            S("腾讯新闻（11-24：商务部最新调整，附 46 号公告原文）", "https://news.qq.com/rain/a/20261124A0C8YA00"),
            S("中华网（11-26：美方拟议 20% 关税、中方“产能过剩是伪命题”回应）", "https://military.china.com/news/13004177/20261126/49907804_1.html"),
        ],
        True,
    ),
    IT(
        "四大船公司 12 月集体上调亚欧运价：马士基北欧/地中海 PSS 升至 1,500/2,000 美元，MSC 地中海 FAK 调至 7,500 美元",
        "Four carriers lift Asia-Europe rates in December: Maersk PSS to US$1,500/2,000 and MSC Mediterranean FAK to US$7,500",
        "在跨太平洋运价连跌八周的同时，亚欧线反向涨价。马士基 11 月 25 日官方公告：远东亚洲至北欧旺季附加费（PSS）自 12 月 14 日价格计算日起，20 尺柜 750 美元、40/45 尺柜 1,500 美元；至地中海 20 尺 1,000 美元、40/45 尺 2,000 美元。达飞与赫伯罗特自 12 月 1 日起对亚洲—北欧征收 1,000 美元/40 尺柜 PSS，赫伯罗特另对亚洲—地中海加征 1,500 美元。MSC 不走 PSS 而直接上调 FAK 基础运价：亚洲—北欧从 4,600 升至 5,600 美元、亚洲—地中海从 5,300 升至 7,500 美元，同于 12 月 14 日生效。船公司公开理由为 2027 年中国春节提前。市场并未出现需求爆发：11 月下半月上一轮涨价实际落空、部分船司小幅调降，机构预期 12 月西北欧大柜实际落地价约 3,500—4,000 美元/FEU，低于宣涨幅度——本轮更接近签约季前抬高现货与长约中枢的谈判策略。运力同时在扩张：Linerlytica 预计 12 月周均运力约 40 万 TEU（本月约 35 万），Drewry 记录下周停航 7 个航次（亚欧北欧 3、地中海 4），运力增长与停航并存。",
        "Asia-Europe rates are rising even as Transpacific spot rates fall for an eighth week. Maersk's official notice of 25 November sets peak season surcharges (PSS) effective 14 December: Far East Asia to North Europe US$750 per 20ft and US$1,500 per 40/45ft, and to the Mediterranean US$1,000 and US$2,000. CMA CGM and Hapag-Lloyd apply a US$1,000 per 40ft PSS to Asia-North Europe from 1 December, with Hapag-Lloyd adding US$1,500 on Asia-Mediterranean. MSC is raising FAK base rates instead: Asia-North Europe from US$4,600 to US$5,600 and Asia-Mediterranean from US$5,300 to US$7,500, also effective 14 December. Carriers cite an early Chinese New Year in 2027. Demand has not surged: the previous November hike largely failed to hold and some lines trimmed rates; institutions expect December North European 40ft cargoes to settle around US$3,500–4,000 per FEU, below the announced levels, making this a pre-contract-season negotiation tactic rather than demand strength. Capacity is also expanding: Linerlytica projects about 400,000 TEU of weekly capacity in December (versus roughly 350,000 this month), while Drewry counts seven blanked sailings next week (three Asia-North Europe, four Asia-Mediterranean) — growth and blankings side by side.",
        [
            S("马士基官方公告（11-25：北欧 750/1,500、地中海 1,000/2,000 美元，12-14 生效）", "https://www.maersk.com/news/articles/2026/11/25/revise-peak-season-surcharge-far-east-asia-north-europe"),
            S("FreightWatch（CMA CGM/赫伯罗特 12-01 PSS 1,000/1,500 美元、MSC FAK 调价）", "https://freightwatch.news/article/container-lines-implement-december-surcharges-amid-asia-europe-rate-volatility"),
            S("Container Tracking（Xeneta：地中海现货自 10 月中涨 27%、12 月初再看涨 10—15%；下周停航 7 个）", "https://www.containertracking.ai/blog/carriers-peak-season-surcharges-asia-europe-rates"),
            S("大数跨境（11-26：四大船司分档涨价、落地价低于宣涨、签约季谈判策略）", "https://m.10100.com/article/990741928"),
        ],
        True,
    ),
]


# ---------------- 热门议题 / Hot Topics ----------------
HOT_TOPICS = [
    IT(
        "WCI 五连跌至 4,032 美元、跨太八连跌：上海—纽约 -7% 至 7,615、上海—洛杉矶 -8% 至 6,437，地中海逆势涨 8%",
        "WCI falls for a fifth week to US$4,032 and Transpacific for an eighth: Shanghai-New York -7% to US$7,615, Shanghai-LA -8% to US$6,437, Mediterranean up 8%",
        "Drewry 11 月 26 日世界集装箱指数（WCI）：综合指数下跌 3% 至每 40 尺柜 4,032 美元，为连续第五周下跌，较 10 月 22 日的 4,585 美元累计回落约 12.1%（553 美元）；同比仍高出 123%。跨太平洋航线连续第八周下行——上海—纽约 -7% 至 7,615 美元、上海—洛杉矶 -8% 至 6,437 美元；以 11 月 12 日的 9,020 与 7,416 美元计，两周内美东跌约 16%、美西跌约 13%，感恩节前后淡季是部分原因。欧洲反向：上海—热那亚 +8% 至 4,802 美元，上海—鹿特丹连续两周基本持平于 3,485 美元，热那亚较鹿特丹的溢价扩大至 1,317 美元（一周前为 940）。同一指数内部方向相反，正是“按实际航线预算、而非按综合指数预算”的原因。Freightos 波罗的海指数（FBX）同期为 3,487.20 美元。运力端，下周停航 7 个航次（本周 5 个），注重返程运价的船公司在减班稳价，同时 12 月运力预计升至周均约 40 万 TEU。",
        "Drewry's World Container Index on 26 November fell 3% to US$4,032 per 40ft box, a fifth consecutive weekly decline and about 12.1% (US$553) below the 22 October reading of US$4,585 — though still 123% above a year earlier. Transpacific spot rates fell for an eighth week: Shanghai-New York -7% to US$7,615 and Shanghai-Los Angeles -8% to US$6,437; measured from 12 November (US$9,020 and US$7,416), east coast rates are down about 16% and west coast about 13% in two weeks, partly a quiet Thanksgiving week. Europe moved the other way: Shanghai-Genoa rose 8% to US$4,802 while Shanghai-Rotterdam held broadly flat at US$3,485 for a second week, widening the Genoa premium over Rotterdam to US$1,317 (US$940 a week earlier). Opposite directions inside one composite index are exactly why budgets should be built from the lanes actually booked. The Freightos Baltic Index was US$3,487.20. Carriers announced seven blanked sailings next week (five this week) to support rates, even as December capacity is forecast to rise to about 400,000 TEU a week.",
        [
            S("Capital Times（11-26：WCI -3% 至 4,032、跨太八连跌、两周日落 16%/13%）", "https://capitaltimes.asia/economy/trade/asia-us-container-rates-eighth-weekly-drop-europe-surcharges"),
            S("ShipUniverse（六周走势、上海—热那亚 4,802、鹿特丹 3,485、同比 +123%）", "https://www.shipuniverse.com/news/drewry-wci-falls-to-4032-as-pacific-freight-rates-slide-and-mediterranean-rates-rebound"),
            S("锦茗国际（中文：11-26 WCI 4,032、上海—纽约 7,615、洛杉矶 6,437）", "https://www.jm-trans.com/news/wci-index-drops-3-to-4-032-as-transpacific/"),
            S("Global Container Network（FBX 3,487.20、停航 7 vs 5、上海港等泊时间回升）", "https://www.globalcontainernetwork.com/en/network/container-intelligence/2026-11-26"),
        ],
        True,
    ),
    IT(
        "四大洲港口罢工与拥堵预警：鹿特丹等泊 1.62 天、德班 Pier 2 靠泊 14 天，洛杉矶/长滩罢工暂避但待表决",
        "Strike and congestion alerts across four continents: Rotterdam waits 1.62 days, Durban Pier 2 14 days, LA/Long Beach strike averted but pending ratification",
        "中国贸促会 11 月 24 日汇总的 11—12 月出货预警：欧洲荷德比港口以运营拥堵为主，鹿特丹平均等泊约 1.62 天、安特卫普 1.32 天、汉堡 1.06 天、不来梅哈芬 1.45 天（堆场利用率约 91%）；西班牙 11 月 11 日全国性罢工期间，巴塞罗那 BEST、APMT 及阿尔赫西拉斯 TTIA 码头曾暂停作业或关闭闸口，法国 11 月 17 日全国行动影响勒阿弗尔。美国洛杉矶、长滩港涉约 250 名安保人员的劳资争议，合同谈判延至 11 月 20 日暂时避免罢工；据新浪财经补充，双方 20 日在联邦调解机构协助下恢复谈判、21 日达成临时协议，罢工暂告避免，协议仍待工会会员表决、表决前现行合同继续延期，铁路箱停留时间仍偏长。南美智利圣安东尼奥港周边 10 月底至 11 月上旬发生卡车司机罢工与道路封锁，11 月中旬伊基克、阿里卡港口运输亦受影响。非洲拥堵突出：南非德班 Pier 1 延误约 4—6 天、Pier 2 船舶抵港至靠泊平均约 14 天，几内亚科纳克里约 11.5 天、莫桑比克贝拉约 8.14 天；印度科钦港因卡车司机抵制海关强制扫描，集装箱进出运输受阻。上述数字来自同一份预警通稿的多处转载，未获各港独立核实。",
        "A 24 November advisory compiled by the China Council for the Promotion of International Trade warns of delays into December. European congestion is operational: Rotterdam waits about 1.62 days at anchor, Antwerp 1.32, Hamburg 1.06 and Bremerhaven 1.45 (yard utilisation about 91%); during Spain's 11 November national strike, Barcelona's BEST and APMT terminals and Algeciras' TTIA suspended work or closed gates, and France's 17 November action affected Le Havre. At Los Angeles and Long Beach, a dispute involving about 250 port security officers had a contract deadline extended to 20 November, staving off a strike; according to Sina Finance, the sides resumed federally mediated talks on 20 November and reached a tentative deal on the 21st — ratification is still pending, the existing contract is extended meanwhile, and rail dwell remains long. In South America, truckers struck and blocked roads around Chile's San Antonio port in late October and early November, with knock-on effects at Iquique and Arica in mid-November. African ports are severely congested: Durban Pier 1 runs 4–6 days late and Pier 2 averages about 14 days from arrival to berth, Conakry about 11.5 days and Beira about 8.14; at India's Cochin port, truckers' resistance to mandatory customs scanning disrupted container movement. These figures come from multiple reprints of a single advisory and have not been independently verified by the ports.",
        [
            S("中国贸促会浙江（11-24：四大洲港口等泊/罢工预警原文）", "https://www.ccpitzj.gov.cn/col/col1229557691/art/2026/art_72a15eb9efec43779229e770bcb15f70.html"),
            S("中国国际商会 / 网易（11-29：同一预警通稿转载，勒阿弗尔、德班、贝拉）", "https://www.163.com/dy/article/LCU4A0Q70514AN1F.html"),
            S("同花顺财经（11-25：同一通稿转载，鹿特丹 1.62、安特卫普 1.32 天）", "https://m.10jqka.com.cn/20261125/c682174518.shtml"),
            S("新浪财经（11-29：同一通稿转载，补洛杉矶 21 日临时协议待表决）", "https://cj.sina.com.cn/articles/view/1707450894/65c5a20e01901rhpv"),
        ],
        False,
    ),
    IT(
        "美方放风“结构性产能过剩关税”拟对华补至 20%：纽约联储称关税成本 94% 由美国进口商与消费者承担",
        "US floats 'structural overcapacity tariff' that could lift China rate to 20%; New York Fed says importers and consumers bore 94% of tariff costs",
        "中美关税休战框架仍在计时，边缘却在试探。据中华网 11 月 26 日综述，美方拟以“结构性产能过剩关税”对数十国加税、对华幅度或补足至 20%，钢铁铝汽车大概率不在列；美国财政部长贝森特表示不急于延长 11 月到期的休战协议，贸易代表格里尔称税率超过 20% 会被中方视为违约——20% 是框架内区间、40% 是框架外威胁。中方外交部回应“产能过剩是伪命题”，反对借题政治操弄；同时 11 月 9—10 日中方落实元首会晤成果、继续暂停 24% 对美加征关税并保留 10%（两个月），11 月 24 日再延长镓锗锑出口管制暂停（见重点新闻）。成本归属有量化口径：纽约联储报告显示 2025 年 1—8 月美国进口商与消费者承担新增关税的 94%、到 11 月仍占 86%；无党派智库税收基金会估算每个美国家庭 2025 年因关税多付约 1,000 美元、2026 年约 1,300 美元；制造业回流未如预期，2025 年美国制造业建厂支出萎缩 20%、工业产能利用率低于长期均值。以上美方加税为拟议而非落地，纽约联储与税收基金会数字经单一中文稿转述，未逐条回溯原始报告。",
        "The Sino-US tariff truce is still ticking, but its edges are being probed. According to a 26 November Chinese report, Washington is floating a 'structural overcapacity tariff' on dozens of countries that could lift the rate on Chinese goods to 20%, with steel, aluminium and autos likely exempt. Treasury Secretary Scott Bessent said the administration is in no hurry to extend the November truce, while Trade Representative Jamieson Greer said a rate above 20% would be seen by Beijing as a breach — 20% sits inside the framework, 40% outside it. China's foreign ministry called overcapacity a 'false proposition' and rejected political manipulation; Beijing on 9–10 November suspended 24 percentage points of tariffs on US goods for two months while keeping 10%, and on 24 November extended the gallium/germanium/antimony control suspension (see Key News). On cost incidence, a New York Fed report found US importers and consumers bore 94% of new tariff costs in January–August 2025 and still 86% by November; the non-partisan Tax Foundation estimates US households paid about US$1,000 more per household in 2025 and US$1,300 in 2026, while US manufacturing plant investment shrank 20% in 2025 and capacity utilisation stayed below trend. The US tariff is a proposal, not enacted, and the Fed/Tax Foundation figures reach us through a single Chinese article rather than the original reports.",
        [
            S("中华网军事（11-26：20% 结构性产能过剩关税、贝森特/格里尔表态、纽约联储 94%/86%）", "https://military.china.com/news/13004177/20261126/49907804_1.html"),
            S("界面新闻 / 网易（11-25 盘前：美拟对数十国加税、商务部暂停两用物项管制）", "https://www.163.com/dy/article/LCIOF3RL0534A4SC.html"),
            S("腾讯新闻（11-25：美拟对数十国上调关税、最快本周公布）", "https://news.qq.com/rain/a/20261125A04T4900"),
        ],
        False,
    ),
]


# ---------------- 研究瞭望 / Research ----------------
RESEARCH = [
    IT(
        "德勤《2027 制造业展望》：72% 已在用物理 AI、两年内预计 91%，但超 60% 称数据是落地首要障碍",
        "Deloitte's 2027 Manufacturing Outlook: 72% already use physical AI, seen reaching 91% in two years, yet over 60% cite data as the top barrier",
        "德勤 11 月 17 日发布《2027 制造业展望》：72% 的能源、资源与工业品企业已在某种程度上使用物理 AI（机器人与传感器直接作用于车间），预计两年内升至 91%。70% 以上受访制造商在用生成式 AI，66% 在用或计划用 AI 智能体；但超过 60% 把数据质量与语境化列为 AI 落地首要挑战，卡点从“要不要上 AI”转向“喂什么给 AI”。供应链侧：制造业联盟 2026 年 1 月调研显示 77% 已对供应链做物理层面调整（2025 年 4 月为 56%），报告关税严重中断的比例从 36% 降至 17%，企业应对方式从“等政策”转向“改网络”；NAM 三季度调研中 89.6% 预计未来一年投入成本上升、平均预期涨幅 5%。安全侧：46% 的制造商过去一年遭遇网络事件，企业环境中活跃 AI 智能体数量一年增长 466.7%，攻击面随之扩大。另据 ET CIO 11 月 24 日专栏援引德勤对 140 余家制造商的调研，84% 已看到 AI 的可衡量价值，但仅约五分之一的用例被跨站点稳定规模化——采用率已非难题，规模化与治理才是。",
        "Deloitte's 2027 Manufacturing Outlook, published on 17 November, finds 72% of energy, resources and industrials companies already using physical AI to some degree (robots and sensors acting directly on the shop floor), projected to reach 91% within two years. More than 70% of surveyed manufacturers use generative AI and 66% use or plan AI agents, yet over 60% cite data quality and contextualisation as the leading adoption barrier — the bottleneck has shifted from whether to adopt AI to what to feed it. On supply chains, a January 2026 Manufacturers Alliance survey shows 77% have made physical supply-chain changes (56% in April 2025), while those reporting acute tariff disruption fell from 36% to 17%, as firms move from waiting on policy to redesigning networks; NAM's Q3 survey has 89.6% expecting input costs to rise, averaging 5%. On security, 46% of manufacturers suffered a cyber incident in the past year and active enterprise AI agents grew 466.7% in a year, widening the attack surface. A separate 24 November ET CIO column citing Deloitte's survey of 140-plus manufacturers says 84% already see measurable AI value, but only about one in five use cases is scaled consistently across sites — adoption is no longer the constraint; scale and governance are.",
        [
            S("Deloitte 官方《2027 Manufacturing Industry Outlook》（72%→91%、60%+ 数据障碍、77% 供应链调整、466.7%）", "https://www.deloitte.com/us/en/insights/industry/manufacturing-industrial-products/manufacturing-industry-outlook.html"),
            S("工业工程网（11-27：德勤展望中文解读，三组数字张力）", "https://www.gygc.com/archives/ie-daily-2026-11-27-5"),
            S("ET CIO / The World of AI（11-24：140+ 制造商 84% 见价值、仅 1/5 规模化）", "https://theworldofai.org/ai-news/15582a21"),
        ],
        True,
    ),
    IT(
        "亚马逊机器人在 ICML 用“气体模型”解千台机器人寻路：1,125 台、340 万变量求解从 478 秒压到 67 秒",
        "Amazon Robotics uses a gas model for thousand-robot pathfinding at ICML: 1,125 robots and 3.4 million variables solved in 67s instead of 478s",
        "亚马逊科学（Amazon Science）11 月 24 日发布博文，介绍在 ICML 2026 发表的论文：把数千台仓库机器人的多智能体路径规划（MAPF）重构为多边际最优传输（MMOT）问题——把机器人看作“冷而懒的气体”，粒子以最小能耗抵达目的地，对应最优但耗时的解；再用薛定谔桥（Schrödinger bridge，通过 Sinkhorn 迭代加入熵的“热气体”近似）加速。在 150×150 网格、1,125 台机器人、规划时域 30 步、约 340 万个决策变量的算例中，保持约束矩阵全幺模性（total unimodularity）的精确求解器 478 秒给出最优整数路径，而对照的 NP 难写法常在 12 小时内找不到可行解；加入薛定谔桥后降至 67 秒，路径成本与最优解差距在 6.5% 以内。论文称实际运行时间复杂度约 O(n^1.68)（理论上界约 O(n^3)），近似管线近线性 O(n^1.15)。亚马逊在全球 300 多座仓库运行超过 100 万台机器人。需要克制的边界：这是“匿名 MAPF”（任意机器人可去任意目标），固定目标的标记寻路和持续到来的任务流仍在扩展；作者明确表示两种方法都尚未证明可实时运行，65 秒级结果也不是与商业调度器的正面基准比较。",
        "Amazon Science published a blog on 24 November describing an ICML 2026 paper that reframes multi-agent pathfinding (MAPF) for thousands of warehouse robots as a multimarginal optimal-transport problem: robots are modelled as a 'cold, lazy gas' whose particles spend minimum energy to reach destinations — optimal but slow — and a Schrödinger bridge (an entropic 'hot gas' approximation solved with Sinkhorn iterations) speeds it up. On a 150×150 grid with 1,125 robots, a 30-step horizon and about 3.4 million decision variables, an exact solver preserving total unimodularity produced optimal integer paths in 478 seconds, while an NP-hard baseline often found no feasible solution in 12 hours; the Schrödinger pipeline cut this to 67 seconds, within 6.5% of optimal cost. The paper reports practical runtime scaling of about O(n^1.68) (theoretical bound O(n^3)) and near-linear O(n^1.15) for the approximation. Amazon operates over a million robots across more than 300 warehouses. The limits matter: this is anonymous MAPF, where any robot may take any goal; labelled pathfinding with fixed destinations and lifelong task streams remain under development, and the authors say neither method has been shown to run in real time — the 67-second result is not a head-to-head benchmark against commercial schedulers.",
        [
            S("Amazon Science 官方博客（Lazy gas, hot gas：478→67 秒、6.5%、340 万变量、100 万台机器人）", "https://www.amazon.science/blog/lazy-gas-hot-gas-and-a-thousand-robots"),
            S("Brocker（独立复述：全幺模性、O(n^1.68)/O(n^1.15)、未证实时运行）", "https://www.brocker.org/amazon-robotics-optimal-transport-schrodinger-bridge-warehouse-routing"),
            S("ScopeAI 中文（11-24：ICML 论文方法、精确解与近似解对比）", "https://scopeai.cc/stories/%E4%BA%9A%E9%A9%AC%E9%80%8A%E7%A7%91%E5%AD%A6%E6%8F%90%E5%87%BA%E7%94%A8-%E6%B0%94%E4%BD%93%E6%A8%A1%E5%9E%8B-%E4%BC%98%E5%8C%96%E5%8D%83%E5%8F%B0%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%B7%AF%E5%BE%84-%E8%BF%90%E8%A1%8C%E6%97%B6%E9%97%B4%E4%BB%8E478%E7%A7%92%E9%99%8D%E8%87%B367%E7%A7%92-mwv0nwhk"),
        ],
        True,
    ),
    IT(
        "韧性首次压过降本：DP World 调研 84% 中国供应链高管把韧性列为首要驱动，58% 计划增加供应商",
        "Resilience overtakes cost: DP World survey finds 84% of Chinese supply-chain executives rank resilience first and 58% plan to add suppliers",
        "DP World“全球贸易瞭望台”对 292 位中国供应链与物流高管的调研显示：84% 认为韧性与可选性已超越降本，成为供应链战略首要驱动；在 2026 年计划实施的战略调整中，58% 选择增加供应商以实现采购多元化，38% 近岸外包、36% 友岸外包、32% 增加库存。增长优先级上，50% 把部署 AI 列为未来 1—3 年首要驱动，44% 为数字化、43% 为新市场需求。中物联《全球消费品供应链趋势白皮书（2026）》口径一致：企业正放弃追求极致单体成本，转向网络多元化与缓冲库存，并把代理式 AI 从“辅助洞察”推向“自主执行”。Gartner 预测到 2031 年 60% 的供应链中断将在无人工干预下被解决；落地端，中兴南京工厂 80 多个智能体接入统一调度，供应链端每天消耗约 90 亿词元，月拣选距离从 40 万米压缩到 16 万米。需要注意的是，DP World 原始调研于 2025 年 11 月进行、2026 年 7 月发布，Gartner 与中物联数字经报告聚合站转述、未逐条回溯原始报告，作为方向性信号而非本周新鲜事件呈现。",
        "DP World's Global Trade Observatory survey of 292 Chinese supply-chain and logistics executives finds 84% ranking resilience and optionality above cost-cutting as the primary strategic driver. Among 2026 changes, 58% plan to add suppliers to diversify sourcing, 38% nearshoring, 36% friendshoring and 32% higher inventories. On growth priorities, 50% name AI deployment as the top driver over the next one to three years, 44% digitalisation and 43% new-market demand. The China Federation of Logistics and Purchasing's 2026 white paper aligns: firms are moving away from极致 unit cost toward diversified networks and buffer stock, and pushing agentic AI from insight support toward autonomous execution. Gartner predicts 60% of supply-chain disruptions will be resolved without human intervention by 2031; at ZTE's Nanjing plant, more than 80 agents feed a unified scheduler, consuming about 9 billion tokens a day in supply-chain functions and cutting monthly picking distance from 400 km to 160 km. Caveat: the DP World survey was conducted in November 2025 and published in July 2026, and the Gartner and CFLP figures reach us via report aggregators rather than original documents — presented as directional signals, not fresh weekly events.",
        [
            S("DP World / Media OutReach 新闻稿（292 位高管、58% 多元化、84% 韧性、50% AI）", "https://crweworld.com/article/news-provided-by-media-outreach-/3866253/chinese-companies-prioritise-supply-chain-resilience-ai-and-new-markets-for-growth"),
            S("三个皮匠报告（11-24 更新：Gartner 2031 年 60%、中兴南京 80+ 智能体、90 亿词元）", "https://www.sgpjbg.com.cn/searchtag/27344261.html"),
            S("三个皮匠报告（DP World 292 人调研、中物联白皮书四大趋势）", "https://www.sgpjbg.com.cn/searchtag/26732922.html"),
        ],
        False,
    ),
]


# ---------------- 应用风向 / Apps & Adoption ----------------
APPS = [
    IT(
        "DHL 巴西旺季押注机器人：2,600 名临时工、70 余台辅助机器人冲刺 3,700 万件，分拣环节提效约 14%",
        "DHL bets on robots for Brazil's peak season: 2,600 temps and 70-plus assistant robots to move 37 million items, with a 14% picking gain",
        "DHL Supply Chain 为 2026 年黑五与圣诞旺季在巴西部署“机器人 + 临时工 + 扩建仓库”的组合：预计 11—12 月处理超过 3,700 万件电商商品，较平常月份基准高 19%；新增约 2,600 名临时工（季节性用工增 38%），覆盖 20 多座电商设施。直发消费者（DTC）订单占比从平常月的 15% 升至旺季 28%，订单结构变化把压力集中在拣选、包装、贴标与交接环节。位于大圣保罗地区 Jandira 的分拨中心已投入 70 余台辅助机器人试运行——它们不做工业机械臂，而是横向搬运物料、把货从存储架送到拣选区，让员工留在拣选巷道而非长距离往返，DHL 称该环节生产率提升约 14%（仅限被分析环节，非全公司）。同时上线 OCR 自动面单扫描，识别邮编、订单号与承运商并回传仓库管理系统。DHL Fulfillment Network 的五座分拨中心（Cajamar、Jandira、巴西利亚、Serra、Extrema）合计面积超 3.5 万平方米，较 2025 年扩容 67%。核心数字出自 DHL 自述，Skyline Wire 系转述 CPG Click 同一稿，旺季最终绩效需节后确认。",
        "DHL Supply Chain is combining robots, temporary staff and expanded warehouses for Brazil's 2026 Black Friday and Christmas peak: it expects to handle more than 37 million e-commerce items in November–December, 19% above a typical monthly benchmark, with about 2,600 additional temps (a 38% seasonal increase) across 20-plus facilities. Direct-to-consumer orders rise from 15% of volume in a normal month to 28% at peak, shifting pressure onto picking, packing, labelling and handoff. At the Jandira distribution centre in Greater São Paulo, more than 70 assistant robots are in pilot — not robotic arms, but horizontal transporters that move loads from storage racks to picking areas so staff stay in the aisles; DHL reports a 14% productivity gain in that activity only, not company-wide. Automated OCR label scanning reads postcodes, order numbers and carriers and feeds the warehouse management system. The five DHL Fulfillment Network centres (Cajamar, Jandira, Brasília, Serra, Extrema) total over 35,000 square metres, 67% more than in 2025. The headline figures come from DHL itself, with Skyline Wire reprinting the same CPG Click story; final peak-season performance is due after the holidays.",
        [
            S("CPG Click Oil and Gas（原始报道：3,700 万件、2,600 临时工、70+ 机器人、14% 提效、扩容 67%）", "https://en.clickpetroleoegas.com.br/dhl-bets-on-robots-and-expects-2600-temporary-workers-to-help-move-more-than-37-million-products-in-brazil-during-black-friday-and-christmas-asaf04"),
            S("Skyline Wire（转述同一稿：DTC 15%→28%、五座中心 3.5 万平方米）", "https://skylinewire.com/articles/dhl-supply-chain-2026-peak-season-staffing-and-robotic-ops-1svxb"),
        ],
        False,
    ),
    IT(
        "物流自动化进入“大客户跨站点投资”：Symbotic 首度全年 GAAP 盈利、沃尔玛追加约 60 亿美元",
        "Logistics automation shifts to large multi-site commitments: Symbotic posts first full-year GAAP profit as Walmart adds about US$6 billion",
        "发达网 11 月 26 日《美股主题周报》梳理本周物流自动化焦点：零售与 3PL 扩大仓网级部署，涵盖 AMR、机械臂、AI 视觉与自动分拣，范围从仓内延伸至卸货月台、包裹柜与配送装置；同时 FedEx、UPS 再调涨运价与附加费，促使托运人加快包装、路由与站点效率优化。个股层面：仓储自动化供应商 Symbotic 2026 财年首度实现全年 GAAP 盈利——营收 28 亿美元、同比 +25%，净利 1.33 亿美元，自由现金流 5.96 亿美元，现金 20 亿美元且零负债；并重申与沃尔玛新签主协议，初始追加承诺约 60 亿美元、覆盖 25 座美国区域配送中心，预计 2027 财年一季度新增近 70 亿美元订单储备。GXO 规划 2027 年初起在美国选定站点用 12 个月导入托盘 AMR、卸货与包装机械臂、AI 视觉、免手持扫描与自动分拣；与 Agility Robotics 合作的 Digit 已在乔治亚州搬运逾 10 万个料箱，2027 年初扩至两座设施。外部研究预估亚马逊 2027 年新增约 9,100 万平方英尺履约与配送空间（较 2026 年 +38%），2026—2027 年新供应链设施资本支出约 280 亿美元。Symbotic 核心财务数字以 11 月 23 日官方财报及提交 SEC 的 8-K 文件为准，Yahoo Finance、同花顺等多家财经媒体独立报道；GXO、亚马逊相关数据仍以行业周报转述为主，以各自公告为准。",
        "A 26 November equity theme note from Fadawang highlights a shift toward large, multi-site automation commitments: retailers and 3PLs are expanding network-wide deployments of AMRs, robotic arms, AI vision and automated sorting — from inside warehouses to loading docks, parcel lockers and delivery devices — while FedEx and UPS raise rates and surcharges, pushing shippers to optimise packaging, routing and sites. Company by company: warehouse automation supplier Symbotic posted its first full-year GAAP profit in FY2026 — revenue US$2.8 billion (+25%), net income US$133 million, free cash flow US$596 million, US$2 billion cash and no debt — and reaffirmed a new master agreement with Walmart with an initial added commitment of about US$6 billion across 25 US regional distribution centres, with nearly US$7 billion of backlog expected in Q1 FY2027. GXO plans a 12-month rollout from early 2027 at selected US sites of pallet AMRs, unloading and packing arms, AI vision, hands-free scanning and automated sorting; its Digit units with Agility Robotics have moved over 100,000 totes in Georgia and will expand to two facilities. External estimates put Amazon's 2027 fulfilment and delivery space addition at about 91 million square feet (+38%) and 2026–2027 supply-chain capex at about US$28 billion. Symbotic's core financials are per its official 23 November earnings release and SEC 8-K filing, with independent coverage from Yahoo Finance and 10jqka; the GXO and Amazon figures remain from the industry roundup and should be checked against each company's announcements.",
        [
            S("Symbotic 官方 IR（11-23 FY2026 财报：营收 28 亿/+25%、净利 1.33 亿、EBITDA 3.54 亿美元）", "https://ir.symbotic.com/news-releases/news-release-details/symbotic-reports-fourth-quarter-and-fiscal-year-2026-results"),
            S("SEC 8-K 附件（提交美国证交会的 FY2026 Q4 业绩原文，净利 1.33 亿美元）", "https://www.sec.gov/Archives/edgar/data/1837240/000183724026000047/q4268-k_ex991.htm"),
            S("Yahoo Finance（沃尔玛扩大自动化协议约 60 亿美元、25 座区域配送中心、backlog 增近 70 亿）", "https://finance.yahoo.com/markets/stocks/articles/walmart-robot-warehouse-partner-symbotic-172217612.html"),
            S("同花顺财经（11-29：首度全年 GAAP 盈利、C&S 配送中心 155 台机器人、入库 1215 箱/小时）", "https://m.10jqka.com.cn/20261129/c682330534.shtml"),
            S("发达网《美股主题周报》（11-26：GXO Digit 10 万料箱、亚马逊 2027 新增 9100 万平方英尺）", "https://s8088.com/article/3284361"),
        ],
        True,
    ),
    IT(
        "仓储机器人走向“机器人原生建筑”：菜鸟攀爬机器人四向取物效率提升 15%，亚马逊 220 万平方英尺机器人中心动工",
        "Warehouses go robotics-native: Cainiao's climbing robot picks from four sides for a 15% efficiency gain, and Amazon breaks ground on a 2.2-million-square-foot robotics centre",
        "两则 11 月初的落地案例显示仓储正在从“在传统建筑里加机器人”转向“为机器人设计建筑”。菜鸟在 CeMAT ASIA 2026 发布第五代 ZeeBot 攀爬机器人：支持四向拣选与双深位存储，一个工位可存取 8 个料箱而无需整理库存，采用 S 形路径规划避免急转；菜鸟称相较传统自动化仓库，效率提升 15%、存储密度提高 20%、空间利用率提高 40%。稍早，亚马逊在加拿大新斯科舍省 Dartmouth 为 YHZ2 履约中心动工：面积超过 220 万平方英尺，计划 2029 年开放、创造 1,000 多个全职岗位，采用机器人把库存送到员工面前（goods-to-person）的布局。对采购方的含义是评估口径变化——单纯看面积已不足以判断产能，应按每平方英尺吞吐量、实时 SKU 级库存数据和建筑能否承接机器人而不改造核心流程来比较。菜鸟数字由中国证券网、中国经营报、商业新知等多家媒体在 CeMAT ASIA 2026 现场独立报道、口径一致；“第五代 ZeeBot”“40% 空间利用率”与亚马逊 YHZ2 仅见 Lanta 一家，作趋势参考、以厂商发布为准。",
        "Two early-November cases show warehouses shifting from adding robots to existing buildings toward designing buildings around robots. Cainiao unveiled its fifth-generation ZeeBot rack-climbing robot at CeMAT ASIA 2026: four-way picking and double-deep storage let eight totes be accessed from one position without rearranging inventory, with S-curve path planning to avoid sharp turns; Cainiao claims 15% higher efficiency, 20% greater storage density and 40% better space utilisation than conventional automated warehouses. Separately, Amazon broke ground on YHZ2 in Dartmouth, Nova Scotia — over 2.2 million square feet, slated to open in 2029 with more than 1,000 full-time jobs, using goods-to-person robots to bring inventory to workers. For buyers, the evaluation metric changes: square footage alone no longer signals capacity — compare throughput per square foot, real-time SKU-level storage data, and whether the building can absorb robotics without replatforming core workflows. Cainiao's figures were independently reported on site at CeMAT ASIA 2026 by several outlets (China Securities Network, China Business Journal, Shangyexinzhi) with consistent numbers; the 'fifth-gen ZeeBot' and '40% space utilisation' labels and Amazon's YHZ2 appear only in Lanta and are presented as trend context, with vendor disclosures authoritative.",
        [
            S("中国证券网 / 上证报（11-03：四向取物、双深位、效率 +15%、密度 +20%、海外占比 40%）", "https://www.cnstock.com/commonDetail/823001"),
            S("中国经营报 / 腾讯新闻（11-03：现场报道，S 型拐弯、仓储规划仿真 AI 10 分钟出图）", "https://news.qq.com/rain/a/20261103A0ACGC00"),
            S("商业新知（11-03：CeMAT ASIA 2026 新一代攀爬机器人细节）", "https://www.shangyexinzhi.com/article/34633467.html"),
            S("Lanta（11-04：第五代 ZeeBot、40% 空间利用率、亚马逊 YHZ2 220 万平方英尺、2029 开放）", "https://www.lantallc.com/post/distribution-and-warehousing-services-in-2026-what-counts-as-modern-just-changed"),
        ],
        True,
    ),
]


DATA = {
    "updatedAt": UPDATED_AT,
    "columns": [
        {"cat": {"zh": "重点新闻", "en": "Key News"}, "color": COLORS[0], "items": KEY_NEWS},
        {"cat": {"zh": "热门议题", "en": "Hot Topics"}, "color": COLORS[1], "items": HOT_TOPICS},
        {"cat": {"zh": "研究瞭望", "en": "Research"}, "color": COLORS[2], "items": RESEARCH},
        {"cat": {"zh": "应用风向", "en": "Apps & Adoption"}, "color": COLORS[3], "items": APPS},
    ],
}


def main():
    payload = json.dumps(DATA, ensure_ascii=False, indent=2)

    # 1) 写 JSON
    JSON_PATH.write_text(payload + "\n", encoding="utf-8")

    # 2) 同步 index.html 内嵌快照
    html = HTML_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        r'(<script id="embeddedRadar" type="application/json">)(.*?)(</script>)',
        re.S,
    )
    if not pattern.search(html):
        raise SystemExit("未找到 embeddedRadar 块，请检查 index.html")
    html2, n = pattern.subn(lambda m: m.group(1) + "\n" + payload + "\n" + m.group(3), html, count=1)
    HTML_PATH.write_text(html2, encoding="utf-8")

    total = sum(len(c["items"]) for c in DATA["columns"])
    verified = sum(1 for c in DATA["columns"] for i in c["items"] if i["verified"])
    srcs = {s["label"] for c in DATA["columns"] for i in c["items"] for s in i["sources"]}
    urls = {s["url"] for c in DATA["columns"] for i in c["items"] for s in i["sources"]}
    print(f"written: {JSON_PATH}")
    print(f"synced : {HTML_PATH} (replaced {n} block)")
    print(f"updatedAt: {UPDATED_AT}")
    print(f"items: {total} | verified: {verified} | source labels: {len(srcs)} | unique urls: {len(urls)}")


if __name__ == "__main__":
    main()

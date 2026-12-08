# -*- coding: utf-8 -*-
"""供应链雷达周更脚本（2026-12-07）

标准：ee6be6d —— 权威来源 / 交叉验证 / 来源可溯 / 中英双语
- 四栏固定顺序：重点新闻 → 热门议题 → 研究瞭望 → 应用风向
- verified=True 仅用于 ≥2 家独立媒体（或独立研究机构）佐证的条目
- 同步两处：docs/radar-data.json 与 docs/index.html 内嵌 <script id="embeddedRadar">
幂等：整份重建，重复执行结果一致。

本期收录区间：2026-12-01 ~ 2026-12-07（301 公告 12-03 刊登、机器人管制 11-30 发布本周生效窗口）。
本期单源/口径受限条目（verified=False，如实标注）：
  - 热门议题「欧洲港集中到港」：德迅运营数字由同一份港口周报的多处转述，港口与船期口径不一致。
  - 研究瞭望「港口 AI ROI」：BCG/TIC4.0 样本结果仅见行业聚合站，未回溯原始报告。
  - 应用风向「拉斯维加斯 5,000 台机器人」：现场细节来自单家媒体参访报道。
  - 应用风向「中科智云 X-Brain」：厂商发布通稿，只有中国日报一处落地报道。
选题已避开上期（11-30）重复：沙特红海暗船化、霍尔木兹 LNG 触雷与三油轮、镓锗锑暂停、
四大船司 12 月 PSS、WCI 四连跌 4,032、四大洲罢工拥堵、20% 产能过剩关税风声、
德勤物理 AI、亚马逊气体模型、DP World 韧性、DHL 巴西、Symbotic 全年盈利、菜鸟 ZeeBot。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
JSON_PATH = DOCS / "radar-data.json"
HTML_PATH = DOCS / "index.html"

UPDATED_AT = "2026-12-07T17:40:00+08:00"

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
        "马士基最后三条亚欧航线复航苏伊士：12 月 4 日至次年 1 月 14 日分批切换，11 条亚欧航线全部回归",
        "Maersk moves its last three Asia-Europe loops back to Suez, completing an 11-service return by 14 January",
        "马士基 12 月 2 日《IMEA 市场更新》确认，Gemini 合作网络的 AE2、AE3、AE1 将分批从好望角改走苏伊士：首受影响挂靠分别为宁波 12 月 4 日、上海 12 月 20 日、上海次年 1 月 14 日；此前 ME1 已完成切换。中物联国际货代分会转述马士基向 ShippingWatch 的确认：完成后马士基 11 条亚欧航线将全部恢复苏伊士通行，加上另外三条红海相关服务，共有 14 条服务恢复或正在恢复。更短航程意味着同一运力可释放更多班次：咨询机构 EY 估计全球集装箱船队有效运力因此增加约 9%，叠加 2027 年新船交付，将压低运价中枢；但德路里指出，苏伊士船与好望角船在欧洲港集中到港，反而造成船期错配与短期拥堵。马士基在更新中保留安全例外：航线表仍可能因红海安全局势变化而调整，不能把公告当成无条件复航。",
        "Maersk's 2 December IMEA Market Update confirms that Gemini loops AE2, AE3 and AE1 will move from the Cape of Good Hope to trans-Suez routing, with first affected calls at Ningbo on 4 December, Shanghai on 20 December and Shanghai on 14 January 2027, following ME1's earlier switch. CFLP's international freight division cites Maersk's confirmation to ShippingWatch that all 11 Asia-Europe loops will then be back on Suez, with 14 Maersk/Gemini services restored or restoring in total. Shorter voyages free up capacity: EY estimates about a 9% increase in effective global fleet capacity, compounded by 2027 newbuild deliveries, which could lower the freight-rate centre of gravity. Drewry cautions, however, that Suez and Cape vessels are bunching at European ports, disrupting schedules and tightening space in the short term. Maersk retains a security caveat: schedules may change with Red Sea conditions, so the announcement is not an unconditional all-clear.",
        [
            S("Maersk 官方 IMEA 12 月更新（AE2 12-04 宁波 / AE3 12-20 上海 / AE1 01-14 上海）", "https://www.maersk.com/news/articles/2026/12/02/india-middle-east-and-africa-market-update-december"),
            S("中物联国际货代分会 / 新浪（11 条亚欧线全部复航、14 条服务、EY 有效运力 +9%）", "https://k.sina.cn/article_5952915705_162d248f906703umba.html"),
            S("东方财富 / 瑞达期货（12-07：60% 亚欧运力已回苏伊士，马士基称 2027-03 前全部恢复）", "https://finance.eastmoney.com/a/202612073948740669.html"),
        ],
        True,
    ),
    IT(
        "霍尔木兹通行量骤降至每日 5 艘：伊朗称五艘油轮起火，美联社无法独立核实；UKMTO 另报富查伊拉外海袭船",
        "Hormuz transits collapse to five ships a day as Iran claims five tankers burned; AP cannot verify, UKMTO reports separate attacks",
        "Kpler 船舶追踪数据经路透社引用：12 月 5 日（周六）仅 5 艘货船通过霍尔木兹海峡，前一周同为周末时有 31 艘，周日未见新增通行。伊朗革命卫队海军 12 月 5 日称，五艘油轮在海峡东侧进行船对船转运、关闭 AIS 并走“未经授权航线”时发生爆炸起火；伊朗国家电视台播出画面，但美联社明确表示无法独立核实画面与说法，事故原因也未确认。独立可核的事件来自英国海事贸易行动办公室（UKMTO）：12 月 5 日富查伊拉以东 18 海里一艘油轮被不明投射物击中起火、火已扑灭且船员安全；同日另有 10 海里处一艘锚泊油轮遇袭、3 名船员送医，12 月 4 日 9 海里处事件被重新归类为造成人员受伤的袭击。Rystad Energy 经美联社估算，11 月海湾原油出口约 1,300 万桶/日，为战前 1,500—1,600 万桶/日的八成；约三分之二仍经美国海军护航走廊通过海峡。伊方主张与独立船舶数据并列呈现，本条不采信任一方关于起火原因的定性。",
        "Kpler vessel-tracking data cited by Reuters show only five cargo vessels transited the Strait of Hormuz on Saturday 5 December, against 31 on the previous weekend, with no further transits recorded on Sunday. Iran's Revolutionary Guard Navy said five tankers exploded and burned on 5 December while conducting ship-to-ship transfers east of the strait with AIS off and on 'unauthorised routes'. State television aired footage, but the Associated Press said it could not independently verify the footage or the claim, and the cause remains unclear. The independently corroborated incidents came from UKMTO: a tanker 18 nautical miles east of Fujairah was hit by an unidentified projectile on 5 December, with the fire extinguished and crew safe; another anchored 10 nautical miles east was attacked the same day and three crew were hospitalised; a 4 December incident nine nautical miles east was reclassified as one causing injuries. Rystad Energy, cited by AP, estimates November Gulf crude exports at about 13 million barrels a day, roughly 80% of the 15–16 million bpd pre-war level; about two-thirds still pass the strait through a US Navy-sheltered corridor. Iranian claims and independent vessel data are carried side by side; neither account of the cause is endorsed.",
        [
            S("AP / Newsday（12-05：伊朗称五艘油轮起火、AP 无法独立核实、海峡仍有护航通行）", "https://www.newsday.com/news/nation/saudi-houthis-f16-doha-forum-gaza-december-5-2026-s80739"),
            S("EL7 / Kpler 经路透（12-05 仅 5 艘 vs 前周末 31 艘、Rystad 1,300 万桶/日、UKMTO 三起事件）", "https://el7.ai/en/news/2026-12-06-iranian-naval-commander-says-hormuz-traffic-fell-to-5-or-6-ships-a-day"),
            S("Fakti.bg / AP（IRGC 声明原文要点、UKMTO 富查伊拉 18 海里独立事件、IEA 日均 2,000 万桶口径）", "https://www.fakti.bg/en/world/1108208-iran-reports-explosions-on-five-oil-tankers-in-the-strait-of-hormuz"),
        ],
        True,
    ),
    IT(
        "USTR 301“结构性产能过剩”提案刊登联邦公报：多数中国货拟加征至多 20%、附件 A 10%、谈判失败备选取 40%，仍非既成事实",
        "USTR publishes proposed Section 301 action on China: up to 20% on most goods, 10% on Annex A, 40% fallback if talks fail",
        "美国贸易代表办公室 12 月 3 日在《联邦公报》刊登 91 FR 78284（文件号 2026-24549）：认定中国制造业结构性产能过剩相关做法可依 1974 年《贸易法》301 条采取行动，拟对未列入附件的中国商品加征至多 20%（扣减强迫劳动 301 调查已适用税率），附件 A 至多 10%，附件 B 所列“30 换 30”清单商品豁免；若认定双边接触不足，备选情形为对所有中国商品加征至多 40%。书面意见与听证申请截止 2027 年 1 月 5 日，公开听证 1 月 25 日起，意味着当前仍是提案而非已生效关税。美国贸易代表格里尔 12 月 3 日在福克斯商业频道把框架表述为“现约 25% + 约 20 个百分点 = 45%”，并称约 300 亿美元商品可不加税；另有中文贸促预警把 20% 描述为在既有约 25% 上叠加，口径相互冲突，本条按联邦公报“净减强迫劳动税率”的原文保留差异，不换算成单一到岸税率。中国商务部回应敦促美方纠正做法、保留采取必要措施的权利。",
        "USTR published 91 FR 78284 (document 2026-24549) on 3 December, finding that China's manufacturing overcapacity practices warrant action under Section 301 of the Trade Act of 1974. It proposes up to 20% on Chinese goods outside the annexes (net of duties already applied under the forced-labour Section 301 investigation), up to 10% on Annex A, and exemptions for Annex B goods drawn from the '30-for-30' list. If engagement is judged inadequate, a fallback of up to 40% on all Chinese goods is proposed. Comments and hearing requests are due 5 January 2027, with hearings from 25 January — so these are proposals, not duties in force. Trade Representative Jamieson Greer told Fox Business on 3 December that the framework is 'about 25% now plus about 20 points, or 45%', with about US$30 billion of goods potentially excluded; some Chinese trade advisories instead describe the 20% as additive to an existing ~25% rate. The accounts conflict, so this item preserves the Federal Register's 'net of' wording rather than computing a single landed rate. China's commerce ministry urged Washington to correct course and reserved the right to take necessary measures.",
        [
            S("美国《联邦公报》91 FR 78284 / 2026-24549（20% / 10% / 豁免 / 40% 备选、01-05 意见、01-25 听证）", "https://thefederalregister.org/documents/2026-24549/notice-of-determination-and-request-for-comments-concerning-proposed-action-in-the-section-301-investigation-of-acts-pol"),
            S("俄罗斯卫星通讯社（12-03：格里尔称 25%+20%=45%、300 亿美元商品或豁免、商务部回应）", "https://sputniknews.cn/20261203/1074455615.html"),
            S("四川贸促会（11-26 认定结果：14 个经济体、中国 20%/40% 两档、提案尚未生效）", "https://www.ccpit-sichuan.org/newshow.aspx?id=18287&sid="),
            S("LandedFees（12-03 提案逐项拆解：2,121 条附件 A、77 条附件 B、232 条款豁免）", "https://www.landedfees.com/zh/content/section-301-excess-capacity-china-annex-a-annex-b-proposed-2026"),
        ],
        True,
    ),
    IT(
        "中国对部分腿式机器人实施出口许可：12 月 29 日起生效，四足/轮足按速度、续航与关节扭矩划红线，人形单机不在专项表内",
        "China licenses exports of specified legged robots from 29 December, with thresholds by speed, range and joint torque",
        "商务部、海关总署 11 月 30 日发布 2026 年第 63 号公告，自 12 月 29 日起对部分腿式机器人相关物项实施出口管制，出口经营者须申请两用物项许可。按《科创板日报》对公告的逐条梳理：足式机器人满足额定负载下含电池总重 ≥80 千克、最大速度 ≥20 公里/小时、续航 ≥15 公里、跳跃 ≥60 厘米、攀越 ≥30 厘米、可在 55℃以上或 −30℃以下工作、具备电台或卫星通信等任一条件即受控；轮足机型的速度/续航门槛提高至 25 公里/小时与 25 公里；最大扭矩 >200 牛·米且扭矩密度 >100 牛·米/千克的一体化关节，以及专用于腿式机器人的操作系统、仿真、云边端平台与十类技术同样纳管。公告明确：不能拼接成受控整机的单足、双足机器人不在 2B905.a 专项范围内——与市场把“人形机器人全面受限”的理解不同。商务部称措施针对侦察、排爆等军民两用场景，符合国际通行做法，合规申请将获批准；企业需在报关单标注两用物项编码，参数接近但非受控的也须如实申报。",
        "China's Ministry of Commerce and General Administration of Customs issued Announcement No. 63 on 30 November, requiring export licences for specified legged-robot items from 29 December. Per a clause-by-clause reading by CLS, controlled legged robots include those meeting any threshold such as ≥80 kg loaded weight with battery, ≥20 km/h, ≥15 km range, ≥60 cm jump, ≥30 cm climb, operation above 55°C or below −30°C, or radio/satellite communications; wheel-legged equivalents use 25 km/h and 25 km thresholds. Integrated joints above 200 N·m torque and 100 N·m/kg density, plus dedicated operating systems, simulation and cloud-edge platforms and ten technology categories, are also covered. The announcement explicitly excludes single- and bipedal robots that cannot be assembled into a controlled system — contrary to market readings that all humanoid robots are restricted. Officials say the measures target dual-use reconnaissance and bomb-disposal applications, are consistent with international practice, and compliant licence applications will be approved. Exporters must declare dual-use codes, including for near-threshold models.",
        [
            S("新华社 / 中国网（11-30：商务部与海关总署公告，12-29 起实施、军民两用属性）", "https://big5.china.com.cn/gate/big5/news.china.com.cn/2026-12/01/content_118795325.shtml"),
            S("财联社《科创板日报》（逐条参数：80kg / 20km·h⁻¹ / 200N·m、人形单机不在专项表）", "https://www.cls.cn/detail/2549864"),
            S("咸阳市商务局（转发公告全文与商务部答记者问：合规申请予以批准）", "https://swj.xianyang.gov.cn/swyw_0/dwmy_10686/202612/t20261201_2143367.html"),
        ],
        True,
    ),
]


# ---------------- 热门议题 / Hot Topics ----------------
HOT_TOPICS = [
    IT(
        "WCI 五连跌后反弹 7% 至 4,308 美元：亚欧领涨 15—16%，跨太美西 +4% 美东 −3%",
        "WCI rebounds 7% to US$4,308 after five declines: Asia-Europe up 15–16%, transpacific split",
        "德路里 12 月 3 日世界集装箱指数（WCI）：综合指数上涨 7% 至每 40 尺柜 4,308 美元，终结连续五周下跌；上一期本雷达记录的 4,032 美元一周内回升 276 美元。亚欧/地中海是全部涨幅来源——上海—热那亚 +16% 至 5,577 美元，上海—鹿特丹 +15% 至 3,994 美元；船司在长约续签季与春节前出货窗口落地 PSS 与更高 FAK，欧洲港口拥堵与苏伊士/好望角两线船舶集中到港进一步压缩可用舱位。跨太平洋反向分化：上海—纽约 −3% 至 7,405 美元，上海—洛杉矶 +4% 至 6,696 美元；下周停航减少至 3 个（本周 5 个），有效运力回升，德路里预计跨太下周继续回落，亚欧则仍上行。同一综合指数内方向相反，再次说明预算应按实际航线而非单一指数制定。",
        "Drewry's World Container Index rose 7% to US$4,308 per 40ft container on 3 December, ending five consecutive weekly declines and recovering US$276 from the 4,032 reading in last week's radar. Asia-Europe and the Mediterranean supplied the entire increase: Shanghai-Genoa +16% to US$5,577 and Shanghai-Rotterdam +15% to US$3,994, as carriers implemented peak-season surcharges and higher FAK rates ahead of contract renewals and Lunar New Year, while European congestion and overlapping Suez/Cape arrivals tightened space. Transpacific rates split: Shanghai-New York -3% to US$7,405 and Shanghai-Los Angeles +4% to US$6,696. Blank sailings fall to three next week from five this week, restoring effective capacity; Drewry expects transpacific rates to decline further while Asia-Europe keeps rising. Opposite directions within one composite index again argue for lane-level rather than index-level budgeting.",
        [
            S("Drewry 官方 WCI 12-03（4,308 / +7%、热那亚 5,577、鹿特丹 3,994、停航 3 vs 5）", "http://cpi.drewry.co.uk/wci"),
            S("国际船舶网（12-04：中文全文，亚欧领涨、跨太涨跌互现、原因与预测）", "https://www.eworldship.com/html/2026/container_market_1204/226584.html"),
            S("新浪财经 / Drewry 德路里（12-04：同一指数中文原文）", "https://finance.sina.com.cn/roll/2026-12-04/doc-inkaxnvm1909869.shtml"),
            S("Utopian Express（12-07：五连跌终结、上海—洛杉矶 6,696 / 纽约 7,405 复核）", "https://www.utopianexpress.com/en/news/ocean-rates-wci-rebound-asia-europe-december-2026"),
        ],
        True,
    ),
    IT(
        "苏伊士复航制造“集中到港”：远东—欧洲准班率仅 7%，不来梅堆场 105%、安特卫普 Q913 97%",
        "Suez return creates arrival bunching: Far East-Europe schedule reliability 7%, Bremerhaven yard 105%, Antwerp Q913 97%",
        "《商业日报》12 月 2 日报道与克迅（Kuehne+Nagel）11 月 25 日—12 月 1 日运营更新相互印证：远东—欧洲 10 月准班率仅 7%（平均晚到约 9 天），苏伊士与好望角两种航程的船舶在欧洲同时抵港，把原本 14 天的出发间隔压缩到同一泊位窗口。德迅读数显示：不来梅港堆场占用 105%（相对其工作容量口径，非物理空间超限），安特卫普 Q913 堆场 97% 且空箱容量用尽，鹿特丹平均等泊 1.81 天、ECT 驳船与支线延误扩至 24—72 小时，汉堡 1.5 天、CTH 91%；11 月 30 日费利克斯托平均到港延误 5.61 天、伦敦门户港 4.84 天——“等泊时间”与“到港延误”是不同指标，不能混用。12 月北欧周度计划运力约 36.5 万 TEU、环比 +12%（Linerlytica 口径，是计划舱位而非实际吞吐量）。注意口径边界：7% 为 Xeneta 10 月远东—欧洲数据，其全球值为 24%，Sea-Intelligence 按另一方法给出全球 46.6%，三者不可互换；本条标 false 是因为港口数字主要来自同一份运营周报的转述，未按单港独立核实。",
        "Journal of Commerce reporting on 2 December and Kuehne+Nagel's 25 November–1 December operational update corroborate the mechanism: Far East-Europe on-time arrivals were just 7% in October (about nine days late on average), as Suez and Cape routings converge on the same European berth windows. K+N readings show Bremerhaven yard utilisation at 105% (against its working-capacity reference, not physical space), Antwerp Q913 at 97% with empty-container capacity exhausted, Rotterdam waiting 1.81 days with ECT barge/feeder delays of 24–72 hours, Hamburg at 1.5 days and CTH at 91%; on 30 November Felixstowe averaged 5.61 days late on arrival and London Gateway 4.84 — pre-berth waiting and arrival lateness are different measures. December North Europe scheduled capacity is about 365,000 TEU a week, +12% month on month (Linerlytica; planned slots, not throughput). Caveat: 7% is Xeneta's October Far East-Europe figure; its global reading was 24%, while Sea-Intelligence's global figure was 46.6% under a different method — not interchangeable. Marked false because the port figures mainly trace to one operational update rather than independent port-by-port verification.",
        [
            S("Journal of Commerce / ShipUniverse（12-02：7% 准班率、德迅各港读数、36.5 万 TEU 与口径辨析）", "https://www.shipuniverse.com/news/faster-suez-voyages-are-creating-a-new-container-congestion-problem-in-europe"),
            S("最航运 / 网易（德迅 12-01 港口周报：安特卫普等泊 +73.1% 至 2.06 天、勒阿弗尔 2.33 天）", "https://dy.163.com/article/LDAR5FSA0514HF9T.html"),
            S("AMZ123（德迅四条预警：费利克斯托 5.61 天、伦敦门户 4.84 天、法国拖轮罢工）", "https://www.amz123.com/t/fwMbgFtC"),
        ],
        False,
    ),
    IT(
        "欧盟—印度 FTA 拟 12 月 16 日签署：覆盖 20 亿人，96.6% 欧盟对印出口降税，物流与海运服务入约",
        "EU-India FTA set for 16 December signing: a two-billion-person zone, 96.6% tariff coverage and logistics services",
        "路透社 12 月 1 日报道，印度总理莫迪将于 12 月 16 日赴布鲁塞尔签署欧盟—印度自由贸易协定，谈判已于 2026 年 1 月 27 日结束，文本仍需法律校订、签署与双方议会批准，预计 2027 年生效。欧盟委员会口径：协定覆盖约 20 亿人口、当前每年货物与服务贸易逾 1,800 亿欧元；印度将取消或降低对 96.6% 欧盟出口商品的关税，每年约省 40 亿欧元关税，欧盟对印商品出口预计到 2032 年翻倍；橄榄油税率五年内从 45% 降至零，最高 50% 的植物性加工食品关税取消。对供应链更直接的是服务条款：欧盟企业获得与物流、海运和运输便利化相关的印度服务市场准入，同时原产地规则、海关程序与知识产权执行将重塑采购与库存布局。路透同时提示执行风险：印度—英国协定中散装苏格兰威士忌适用 162.5% 有效税率的分类争议，欧方正在提前处理，避免同类海关归类问题在 EU—印度协定复制。",
        "Reuters reported on 1 December that Prime Minister Narendra Modi will travel to Brussels on 16 December to sign the EU-India free trade agreement, whose negotiations concluded on 27 January 2026; the text still requires legal scrubbing, signature and parliamentary ratification, with entry into force expected in 2027. The European Commission says the accord covers roughly two billion people and more than €180 billion of annual goods and services trade; India will eliminate or reduce tariffs on 96.6% of EU exports, saving about €4 billion in duties a year, with EU goods exports projected to double by 2032. Olive-oil duties fall from 45% to zero over five years and tariffs of up to 50% on plant-based processed foods are removed. For supply chains, the services chapter grants EU firms access to Indian markets linked to logistics, maritime transport and trade facilitation, while rules of origin and customs procedures will affect sourcing and inventory. Reuters also flags an implementation risk: the EU is proactively addressing a bulk Scotch classification dispute under the India-UK pact to avoid similar customs problems after signature.",
        [
            S("Reuters / AOL（12-01：12-16 签署、烈酒归类争议、欧方提前介入海关执行）", "https://www.aol.com/articles/exclusive-eu-proactively-addressing-uk-094415000.html"),
            S("FreshPlaza / 欧盟委员会（96.6% 税目、每年 40 亿欧元、物流与海运服务准入）", "https://www.freshplaza.com/africa/article/9805619/eu-and-india-conclude-landmark-free-trade-agreement/"),
            S("中国驻印度使馆经商处 / 证券之星（12-04：01-27 结束谈判、2027 生效、93% 印度货物免税入欧）", "https://finance.stockstar.com/IG2026120400000192.shtml"),
        ],
        True,
    ),
]


# ---------------- 研究瞭望 / Research ----------------
RESEARCH = [
    IT(
        "亚马逊发布 FAR-1 机器人基础模型：620 亿参数、已在约 500 台机器人运行，感知先行但尚未证明动作收益",
        "Amazon releases FAR-1 robot foundation model: 62B parameters on about 500 robots, perception first with action gains unproven",
        "亚马逊前沿 AI 与机器人实验室（Amazon FAR）12 月 4 日发布首个模型 FAR-1：620 亿参数，包含一个约 10 亿参数视觉编码器、约 10 亿参数视觉解码器与 600 亿参数混合专家 Transformer，把文本、图像、分割掩码、深度图和机器人动作都作为离散 token 处理。三档推理预算中快速模式仅调用 20 亿参数视觉部分，思考模式加入大模型；亚马逊称从新相机图像到 34-token 回答低于 200 毫秒，在开放词汇分割、多视角深度与相机位姿上优于常用机器人动作模型所依托的视觉主干。公司称模型已在约 500 台生产机器人上运行，并计划下一年扩大十倍；训练约 10 万亿 token，压缩后可在单张工作站级 GPU 上运行。必须克制：这些是亚马逊自报基准与部署数，未公布机器人任务成功率、错误率；FAR 明确本次没有动作基准，500 台也仅占其全球逾百万台机器人极小份额；模型尚未公开提供。它是“先解决看不清，再解决做不好”的路线押注，不是已证实的仓储效率提升。",
        "Amazon Frontier AI & Robotics released FAR-1 on 4 December: a 62-billion-parameter model combining a roughly 1B vision encoder, 1B of vision decoders and a 60B mixture-of-experts transformer, treating text, images, segmentation masks, depth maps and robot actions as discrete tokens. Fast mode uses only the 2B vision stack; thinking mode adds the large core. Amazon reports under 200 ms from a fresh camera frame to a 34-token answer and better open-vocabulary segmentation, multi-view depth and camera-pose results than vision backbones used by popular robot action models. It says the model already runs on about 500 production robots, with a tenfold scale-up planned next year; pretraining used about 10 trillion tokens and the compressed model fits on one workstation-class GPU. The limits matter: these are company-reported benchmarks and deployment figures, with no robot task-success or error rates published. FAR explicitly offers no action benchmark, and 500 machines are a tiny share of Amazon's million-plus robots; the model is not publicly available. This is a bet on fixing perception before action, not a demonstrated warehouse productivity gain.",
        [
            S("Amazon FAR 官方发布（12-04：62B、约 500 台、<200ms、次年十倍；报告基准为公司自测）", "https://robrief.com/en/articles/amazon-far-1-62b-perception-model-500-robots"),
            S("Daily AI Brief / Amazon FAR（快速 / 思考 / harness 三档、世界模型能力与无公开发布时间表）", "https://dailyaibrief.com/news/amazon-introduces-far-1-robotics-model-500-robots-lHBS5hIJ"),
            S("Servospace（12-06：10 万亿 token、NVFP4 单卡、500 台约占百万机队 0.05%、无任务成功率）", "https://servospace.io/news/amazon-far-1-robotics-model-62b-500-production-robots"),
        ],
        True,
    ),
    IT(
        "AI 支出翻倍、利润转化未跟上：BCG 称占营收 3.3%，麦肯锡 80% 个人提效仅 37% 反映到 EBIT",
        "AI spending doubles to 3.3% of revenue while profit conversion lags: McKinsey finds 80% individual gains, 37% EBIT impact",
        "12 月 1 日发布的行业综述汇总三家独立研究：BCG 调查显示企业 AI 支出一年近乎翻倍，已达营收的 3.3%，但仅约一半称获得有意义价值；麦肯锡《2026 年 AI 发展现状》（1,719 名受访者、97 国）显示 80% 报告个人生产力提升、44% 已在企业范围规模化，却只有 37% 认为对营业利润（EBIT）有正向贡献，达到“AI 高绩效”标准的仅 6%；德勤 10 月研究显示 81% 的决策与执行变快，但只有 25% 用 AI 深度改造业务、15% 的决策权发生实质变化。成本最常下降的环节恰是供应链、服务运营与制造，但节约尚未稳定进入损益表；麦肯锡高绩效企业中约四分之三重构了端到端工作流，而其他企业约四分之一。需要注意来源差别：3.3% 与“近一半有价值”来自 BCG 对 AI 价值公式的研究，经新闻稿转述；80/44/37/6 有麦肯锡原始调查页可追，德勤 81/25/15 有官方研究页；三组样本与“价值”定义不同，不能相减或直接比较。",
        "An industry roundup published on 1 December aggregates three independent studies. BCG finds surveyed companies' AI spending nearly doubled in a year to 3.3% of revenue, yet only about half report meaningful value. McKinsey's State of AI 2026 (1,719 respondents across 97 countries) reports 80% individual productivity gains and 44% enterprise-wide scaling, but only 37% see a positive EBIT contribution and just 6% qualify as AI high performers. Deloitte's October research finds 81% reporting faster decisions and execution, but only 25% deeply transforming their business and 15% with significant changes in decision rights. Cost savings are most often reported in supply chain, service operations and manufacturing, yet have not consistently reached the P&L; about three-quarters of McKinsey's high performers redesigned end-to-end workflows, versus about a quarter of others. Source boundaries matter: the 3.3% and 'almost half' figures come from BCG research via a press release; 80/44/37/6 are traceable to McKinsey's original survey page and 81/25/15 to Deloitte's. Samples and value definitions differ and should not be subtracted or directly compared.",
        [
            S("PR Newswire（12-01：BCG 支出 3.3% 营收、麦肯锡 80/37/6、德勤 81/25/15，附三家原始研究链接）", "https://www.prnewswire.com/news-releases/ai-spending-doubles-yet-returns-lag-new-book-calls-for-organizational-redesign-302953771.html"),
            S("McKinsey 官方《The State of AI》（1,719 人 / 97 国原始调查口径）", "https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai"),
            S("BCG 官方《The Formula for Agentic AI Value》（支出与价值原始研究页）", "https://www.bcg.com/publications/2026/the-formula-for-agentic-ai-value"),
        ],
        True,
    ),
    IT(
        "港口 AI 进入“看得到、算不出”阶段：BCG/TIC4.0 称 44% 已规模化，仅 4% 能展示可测收益",
        "Port AI scales without measured returns: BCG/TIC4.0 finds 44% scaling but only 4% showing measurable gains",
        "AI Port Center 12 月 2 日汇总 11 月 23—30 日新增的 11 个港口 AI 项目，并援引 BCG/TIC4.0 对 103 位业内专家的 11 月调查：44% 已进入规模化阶段，但仅 11% 系统追踪 AI 对效率或利润的贡献，只有 4% 能展示可衡量的盈利改善；最大障碍是 ROI 不清晰（41%）、数据质量（32%）与系统集成（30%）。最常见用例是单证数据提取（62%）与岸桥/正面吊预测性维护（48%）。同期落地案例多数是“在既有设备上加软件”：天津港第二集装箱码头近 100 台自主运输机器人由自研调度算法协调，公司称机器人效率 +19.8%、某船次空载返程率 29%；岘港港 eCPS 用工业相机与视觉识别引导卡车对位，每次吊装省 10—15 秒、每百万 TEU 约省 3,000 小时。行业侧还出现治理信号：国际码头工人委员会 600 余名代表通过 2026—2030 年六项 AI 谈判底线。以上 KPI 均为运营方或厂商自报、未经独立审计；BCG/TIC4.0 数字仅见行业聚合站转述、未回溯原始报告，故标 false 作为方向性信号。",
        "AI Port Center's 2 December roundup identifies 11 port AI implementations announced in the week of 23–30 November and cites a November BCG/TIC4.0 survey of 103 experts: 44% are at scaling stage, but only 11% systematically track AI's contribution to efficiency or margins and just 4% can show measurable earnings gains. Top barriers are unclear ROI (41%), data quality (32%) and integration (30%); leading use cases are document extraction (62%) and predictive maintenance for cranes and straddles (48%). Most deployments layer software over existing equipment: Tianjin Port's second container terminal uses an in-house scheduler for nearly 100 autonomous transport robots, claiming +19.8% robot efficiency and a 29% loaded-return rate on one vessel call; Da Nang Port's eCPS camera-and-vision system guides truck positioning, saving 10–15 seconds per lift and about 3,000 hours per million TEU. Labour governance is also moving: the International Dockworkers Council adopted six AI bargaining minimums for 2026–2030. All KPIs operator- or vendor-reported and not independently audited; the BCG/TIC4.0 figures reach us via an industry aggregator rather than the original report, so this is marked false and presented as a directional signal.",
        [
            S("AI Port Center（12-02：11 个新项目、BCG/TIC4.0 103 人 44%/11%/4%、天津港与岘港 KPI）", "https://aiportcenter.nl/index.php/2026/12/02/port-ai-weekly-11-new-implementations-4-with-proven-returns"),
            S("Sea Gate Logistics（12-04：BCG 30 家物流企业 97% 视为战略优先、仅 13% 有可测财务影响）", "https://seagatelogistics.org/news/agentic-ai-freight-forwarding-2027"),
            S("跨境物流数智化变革白皮书（BCG/Alpega 180 余家：约四成走出试点、约一成嵌入核心运营）", "https://itfangan.com/document/608a4df3115da08a"),
        ],
        False,
    ),
]


# ---------------- 应用风向 / Apps & Adoption ----------------
APPS = [
    IT(
        "交通运输部首批 354 项“AI+交通”场景落地：企业牵头 263 项，安全监管与养护运维占比超 44%",
        "China's first 354 AI-plus-transport scenarios: 263 enterprise-led, over 44% in safety and maintenance",
        "交通运输部在 11 月例行发布会公布首批 354 项“人工智能+交通运输”典型应用场景项目清单，从累计 1,000 余项申报中评出：交通运输企业牵头 263 项（超七成）；应用推广类 243 项、创新示范类 69 项、攻关突破类 42 项，前两类合计近九成；安全监管和养护运维两个方向合计占比超 44%，覆盖 30 个省级行政区。方向包括智能驾驶、智能航运、智慧货运、智能建养与智慧出行服务；下一步将把验证成熟的技术方案纳入部级成果库，向全行业批量复制。落地样本中，福佑卡车货运 AI 智能体在数秒内比对线路、货型、载重与时效并发单找车；中国交通广播“车路云·听”车载用户已超 137 万辆、日均发布交通管制与突发事件等信息逾 1,000 条。要区分“入选场景”与“已验证收益”：清单提供真实试验空间，不等于 354 项均已有量化 ROI；部门下一步才组织标杆场景培育与可核验实效跟踪。",
        "China's Ministry of Transport published its first list of 354 'AI plus transport' typical application scenarios at a November press conference, selected from more than 1,000 submissions. Transport enterprises lead 263 projects (over 70%); 243 are application-promotion, 69 innovation-demonstration and 42 breakthrough-research projects, with the first two nearing 90%; safety supervision and maintenance together exceed 44%, spanning 30 provincial-level regions. Directions include intelligent driving, smart shipping, smart freight, smart maintenance and smart mobility. Validated solutions will enter a ministry results library for cross-region replication. Examples include Fuyou Truck's freight AI agent matching routes, cargo type, load and delivery time within seconds, and China Traffic Radio's 'Vehicle-Road-Cloud Listen' service, with over 1.37 million in-vehicle users and more than 1,000 daily traffic alerts. The distinction matters: selection provides a real testing ground, not proof that all 354 projects have quantified ROI; benchmark cultivation and verifiable outcome tracking come next.",
        [
            S("新华社（12-03：354 项清单、福佑货运智能体秒级匹配线路/货型/载重/时效）", "https://news.qq.com/rain/a/20261203A0DCAT00"),
            S("交通运输部 11 月例行发布会实录（263 项企业牵头、243/69/42 分档、30 个省级行政区）", "https://jtys.foshan.gov.cn/jtdt/glgjjtdt/content/post_7363553.html"),
            S("央广网（12-01：“车路云·听”137 万车载用户、日均 1,000+ 条风险信息）", "https://www.cnr.cn/yggg/ygdt/20261201/t20261201_527889104.shtml"),
        ],
        True,
    ),
    IT(
        "拉斯维加斯履约中心 5,000 台机器人对标 2,100 名员工：AI 同时管路径、库存格位与纸箱尺寸",
        "Las Vegas fulfilment centre runs 5,000 robots alongside 2,100 staff, with AI handling routes, slots and carton size",
        "亚马逊在 re:Invent 2026 期间向国际记者开放拉斯维加斯北部履约中心：约 5,000 台机器人与 2,100 名员工的处理能力为每小时 22,000—25,000 件，机器人数量约为人的 2.4 倍。三层 AI 同时工作：Hercules 搬运机器人可举约 570 千克、用地面二维码与 3D 相机识别人/货架/其他机器人；计算机视觉系统“Nike”通过摄像头判断商品实际进入货架的哪个格位，让员工双手上架而无需扫描格位码；DeepFleet 基于全球数十万台机器人的位置、目的地与交互数据规划路线，亚马逊称行走时间可降约 10%。系统还按商品尺寸自动选择纸箱、在淡季只亮货架中间格位以减少弯腰与踮脚。机器人区域用围栏与人工作业区隔开，人员进入须穿定位背心，未穿背心时传感器会让所有 Hercules 停机。现场数据来自单一媒体参访报道与亚马逊口径，无独立吞吐审计，故标 false；可复用的启示是指标要从“机器人台数”转向每小时件数、库存准确率与安全停机机制。",
        "During re:Invent 2026 Amazon opened a fulfilment centre north of Las Vegas to international journalists: about 5,000 robots work alongside 2,100 employees processing 22,000–25,000 items an hour, a robot-to-human ratio near 2.4. Three AI layers coordinate the site: Hercules robots lift about 570 kg and navigate using floor markers plus 3D cameras that distinguish people, pods and other robots; a computer-vision system called 'Nike' watches workers put items into pods and infers which compartment received each item, so staff can use both hands instead of scanning slot barcodes; DeepFleet, trained on locations, destinations and interactions of hundreds of thousands of robots worldwide, plans routes and is said by Amazon to cut travel time about 10%. The system also selects carton sizes and lights middle compartments in quiet periods to avoid bending and reaching. Robot zones are fenced off; staff entering wear location vests, and all Hercules units stop if a person without a vest is detected. The site figures come from a single media visit and Amazon's own account, with no independent throughput audit, so this is marked false. The transferable lesson is to measure items per hour, inventory accuracy and safety stops rather than robot counts.",
        [
            S("Chosun Biz（12-06 现场参访：5,000 台 / 2,100 人 / 22,000—25,000 件每小时、Nike 与 DeepFleet 细节）", "https://biz.chosun.com/en/en-it/2026/12/06/FYLXLIQPTBDIXMZ4RJE7VECVNI"),
            S("中央社（re:Invent 2026：AWS 称亚马逊已部署逾 100 万台机器人，亚洲实体 AI 落地最活跃）", "https://www.cna.com.tw/news/ait/202612030129.aspx"),
        ],
        False,
    ),
    IT(
        "干散货码头试水工业具身智能：X-Brain 让卸船机、斗轮机与清仓机器人共享同一世界模型",
        "Dry-bulk ports try industrial embodied AI: X-Brain lets unloaders, stacker-reclaimers and hold-cleaning robots share one world model",
        "中科智云在 12 月 2 日工信部专精特新大会发布面向干散货码头的 X-Brain 工业具身智能方案：以自研工业世界模型为核心，联动 AI 智能卸船机、AI 智能堆取料机（斗轮机）与 AI 智能清仓机器人，覆盖卸船、清仓、堆取料多装备协同，试图解决传统散货码头智能化改造碎片化、多机协同弱、船舱清仓依赖人工的问题。技术路线强调“不大规模换硬件”：用不同设备与场景数据集适配同一算法，让运动方式各异的重工业装备复用环境理解与状态预测能力；世界模型根据现场环境、设备姿态和控制指令预测后续状态，提前规划路径、速度与制动，在接近安全边界时平稳减速，减少不必要的限速。公司称在某港口实测中，船舱料堆中部取料的单斗速度已接近人工操纵水平，并可通过连续作业减少交接班中断；但未公布吞吐、成本或安全事件的量化对照。干散货与集装箱自动化不同：货堆形态不规则、工况粉尘高，机器人原生方案能否复制仍待更多港口验证。本条核心数字来自厂商发布通稿与中国日报单篇报道，未获第二家独立信源，标 false。",
        "Zhongke Zhiyun unveiled X-Brain, an industrial embodied-AI solution for dry-bulk terminals, at a Ministry of Industry and IT conference on 2 December. Built around an industrial world model, it coordinates AI ship unloaders, stacker-reclaimers and hold-cleaning robots across unloading, cleaning and stockpiling — addressing fragmented retrofits, weak multi-machine coordination and manual hold cleaning. The approach avoids large-scale hardware replacement: one algorithm is adapted with data from different machines and scenes, so heavy equipment with very different motion profiles can reuse environment understanding and state prediction. The model predicts subsequent states from site conditions, equipment posture and control commands, planning path, speed and braking to slow smoothly near safety boundaries rather than imposing blanket speed limits. The company says single-bucket digging speed at the middle of a hold is close to manual operation in one port trial and that continuous operation reduces shift-change interruptions, but publishes no controlled throughput, cost or safety figures. Dry bulk differs from containers: irregular piles and dusty conditions make replication uncertain. The core claims come from a vendor release carried by one outlet, so this is marked false pending independent corroboration.",
        [
            S("中国日报网（12-03：X-Brain 发布、三机协同、世界模型与“某港口”未量化实测）", "https://cn.chinadaily.com.cn/a/202612/03/WS6b10f0f3e4b0e14252fcf14c.html"),
            S("投资界 / 新浪财经（12-02：同一通稿，注明供图与数据均来自中科智云）", "https://finance.sina.com.cn/jjxw/2026-12-02/doc-inkatvvc2606503.shtml"),
            S("艾媒网（12-04：行业观察，指后续效果取决于复杂工况适应与现场流程融合）", "https://www.iimedia.cn/c1088/121218.html"),
        ],
        False,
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

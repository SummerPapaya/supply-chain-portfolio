# -*- coding: utf-8 -*-
"""供应链雷达周更脚本（2026-11-23）

标准：ee6be6d —— 权威来源 / 交叉验证 / 来源可溯 / 中英双语
- 四栏固定顺序：重点新闻 → 热门议题 → 研究瞭望 → 应用风向
- verified=True 仅用于 ≥2 家独立媒体（或独立研究机构）佐证的条目
- 同步两处：docs/radar-data.json 与 docs/index.html 内嵌 <script id="embeddedRadar">
幂等：整份重建，重复执行结果一致。

本期收录区间：2026-11-17 ~ 2026-11-23
本期单源条目（verified=False，如实标注）：
  - 热门议题「2026 世界航商大会」：三条链接同属新华社通稿（中国网 / 中联办均为转载）
  - 研究瞭望「麦肯锡智能体重做业务计划」：四家媒体同属 ANI 一篇稿件转载
  - 研究瞭望「安永 × 中物联双报告」：仅见发布方自述与转载，未见独立第三方复核
  - 应用风向「中国移动仓储调度大模型」：仅见《证券日报》现场报道一家
  - 应用风向「天津港 ART 重去重回」：新华社通稿，腾讯「央媒看滨城」为转载
选题已避开上期重复（霍尔木兹袭船、西班牙/法国罢工、WCI 4,305、CBP IOR、HMM Platinum 共同海损、
智利卡车罢工、麦肯锡贸易阿喀琉斯之踵、凯捷智能体试点、Gartner 电力约束、智能体 AI 元分析、
菜鸟双 11 增城仓、科捷捷小果、中兴滨江数字员工）。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
JSON_PATH = DOCS / "radar-data.json"
HTML_PATH = DOCS / "index.html"

UPDATED_AT = "2026-11-23T16:50:00+08:00"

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
        "洛杉矶/长滩罢工在最后一刻叫停：11 月 21 日凌晨达成临时协议，250 名守望员覆盖两大港 85%/33% 货量，条款未公布、批准投票尚无日期",
        "LA/Long Beach strike called off at the wire: a tentative deal was reached early on 21 November for 250 watchmen who cover 85% of Long Beach and 33% of LA cargo, with terms undisclosed and no ratification date set",
        "雇主方太平洋海事协会（PMA）11 月 21 日（周六）凌晨发布两段声明：已与代表约 250 名守望员（watchmen）的国际码头与仓库工会（ILWU）第 26 分会就新合同达成临时协议，协议须经会员批准，现有合同在投票期间继续有效。据《Daily Breeze》，公告发出时已过 12:01 的合同截止点约三小时——此前双方于 11 月 20 日（周五）在联邦调解与和解局介入下重返谈判。这场争议自 2025 年 7 月首份合同到期后已四次延期（11 月 1 日、4 日、6 日、20 日）。为什么 2% 的人能卡住美国最大港口群：第 26 分会只占两港 ILWU 人力的约 2%，但其驻守 13 个集装箱码头中的 6 个，PMA 称这些码头承担长滩约 85%、洛杉矶约 33% 的货量，且不发生纠纷的岸桥工、理货员与工头预期会遵守警戒线。金额口径须并列：PMA 披露的方案为每人一次性 3,200 美元奖金、把全职守望员年均收入从 17 万美元以上提高到 19.8 万美元、维持雇主全额承担的在职与退休人员医保（每年价值超 6.2 万美元）、最长工龄者养老金提高至每年 9.32 万美元；第 26 分会主席 Luisa Gratz 对 PMA 的数字不予认可（“照 PMA 手册，连岸桥工都挣不到这个数”），并称工会提出反建议后对方拒绝回应——条款细节双方均未公开，本条不采信单方叙述。遗留风险：协议未触及内陆铁路滞留，两港铁路箱在码头上的停留时间本周仍未恢复；洛杉矶港今年前 10 个月处理 910 万 TEU、同比增长约 5%，执行董事 Gene Seroka 11 月 12 日预计后续月份同样繁忙。",
        "The employer group, the Pacific Maritime Association (PMA), said in a two-paragraph statement early on Saturday 21 November that it had reached a tentative agreement with International Longshore and Warehouse Union Local 26, which represents about 250 watchmen, that the deal is subject to ratification by members and that the current contract remains in effect while they vote. According to the Daily Breeze, the announcement came roughly three hours after the 12:01 a.m. deadline, after the two sides returned to federally mediated talks on Friday 20 November. The dispute has run through four extensions since the first contract expired in July 2025 — 1, 4, 6 and 20 November. Why 2% of the workforce can stall the largest US port complex: Local 26 is about 2% of ILWU labour at the two ports, but its members guard six of the complex’s 13 container terminals, which the PMA says handle roughly 85% of Long Beach and 33% of Los Angeles cargo, and longshore workers, marine clerks and foremen — not party to the dispute — were expected to honour a picket line. The money is carried in parallel: the PMA’s disclosed offer was a US$3,200 one-time bonus per member, a wage proposal lifting average annual earnings for full-time watchmen from more than US$170,000 to US$198,000, fully employer-paid healthcare for active workers and retirees valued at more than US$62,000 a year, and pension benefits up to US$93,200 a year for the longest-serving; Local 26 president Luisa Gratz disputed those figures (“even the longshoremen don’t make that kind of money”) and said the employers refused to respond to the union’s counter — neither side has published terms, and this issue endorses no single account. Residual risk: the deal does not address inland rail, and rail-bound boxes are still sitting longer on the terminals; the Port of Los Angeles handled 9.1 million TEU through October, about 5% ahead of 2025, and executive director Gene Seroka said on 12 November he expects the coming months to be just as busy.",
        [
            S("Flexport（11-21 更新：PMA 与 ILWU Local 26 达成临时协议、须批准、内陆铁路滞留未解）", "https://flexport.com/blog/potential-strike-250-port-watchmen-could-stall-la-and-long-beach"),
            S("Transport Topics（PMA 11-18 声明全文：3,200 美元奖金、17 万→19.8 万美元、6 个码头 85%/33%、2025 年 620 万箱）", "https://ttnews.com/articles/strike-risk-los-angeles-ports"),
            S("Baird Maritime（引路透：11-17 谈判“几乎没有进展”、11-21 零点截止）", "https://www.bairdmaritime.com/shipping/ports/union-talks-stall-at-los-angeles-and-long-beach-ports-strike-looms"),
            S("Seatrade Maritime / Shipping Now（工会主席 Gratz 反驳 PMA 数字、“我们提了反建议对方拒绝回应”）", "https://www.shipping-now.com/article/225203/lalong-beach-port-complex-braces-for-strike"),
            S("Kurums（引 Daily Breeze：公告晚于截止点约 3 小时、条款/投票日期均未公布、无人回应置评）", "https://kurums.com/la-long-beach-tentative-port-deal-ratification-risk-q1-2027-contracts"),
        ],
        True,
    ),
    IT(
        "北欧港口被“同时到”挤爆：第 47 周到港运力达正常水平 131%（鹿特丹 145%、安特卫普—布鲁日 151%），经苏伊士 31 艘与绕好望角 61 艘在同一窗口撞车",
        "North European ports swamped by simultaneous arrivals: Week 47 inbound capacity hit 131% of normal, with Rotterdam at 145% and Antwerp-Bruges at 151%, as 31 Suez-arriving ships collided with 61 Cape-routing ones",
        "按 Flexport 周度到港模型，11 月 16—22 日（第 47 周）北欧港口预计接卸的集装箱船运力为正常水平的 131%，其中约 40% 经苏伊士运河抵达；这家数字货代把超过 120% 定义为拥堵风险线。港别：鹿特丹预计 145%，安特卫普—布鲁日 151%，伦敦门户、费利克斯托、不来梅哈芬、勒阿弗尔四港均在 150% 以上——欧洲最忙的两个港这周要按平时的 1.5 倍排泊位。机制不是“总量多”，而是“同时到”：同一周经苏伊士抵达北欧的集装箱船 31 艘，仍绕好望角 61 艘；苏伊士比绕行缩短约 7—10 天，同一条 loop 上前一条绕非洲、后一条走运河，原本错开的班期被压到同一个港口窗口。船公司并未放量：10 月至 11 月亚欧周运力约 35 万 TEU 为历史纪录，但第 44—48 周亚欧停航比例约 9%、亚地中海约 6.2%（Flexport），撤掉的是航次，撤不掉“同周抵达同一港”。堆场与驳船实况：第 42 周鹿特丹平均堆存 3.37 天、堆场利用率 80%—90%；安特卫普 Q913 占用 87%、空箱超 100%；鹿特丹驳船延误 24—72 小时、ECT 80%、MVII 约 90%。外溢：DHL 统计超过 10% 的全球集装箱船队、约 360 万 TEU 仍被港口拥堵占用；Xeneta 记录 9 月远东—欧洲到港准班率仅 4%、平均延误 9.9 天；北欧拥堵正延误空箱回亚洲，德路里已提示后续箱源紧张风险。",
        "Flexport’s weekly arrival model puts containership capacity due at North European ports in 16–22 November (Week 47) at 131% of normal, with about 40% of that arriving via Suez; the digital forwarder treats anything above 120% as a congestion-risk line. By port: Rotterdam is forecast at 145% and Antwerp-Bruges at 151%, with London Gateway, Felixstowe, Bremerhaven and Le Havre all above 150% — the two busiest ports have to sequence berths at roughly 1.5 times their usual pace. The mechanism is not volume but simultaneity: 31 boxships arrived in North Europe via Suez that week against 61 still routing round the Cape; Suez saves about 7–10 days, so on a single loop one ship that rounded Africa and the next that took the canal land in the same port window, compressing schedules that were designed to be staggered. Carriers have not added capacity: Asia-Europe weekly capacity of about 350,000 TEU in October-November is a record, yet blank sailings run about 9% on Asia-Europe and 6.2% on Asia-Med in Weeks 44–48 (Flexport) — the blanked units remove voyages, not the fact that two routings arrive in the same week. Yards and barges: Rotterdam averaged 3.37 days of container storage in Week 42 with yard utilisation at 80–90%; Antwerp’s Q913 is 87% occupied with empties above 100%; Rotterdam barge delays run 24–72 hours, with ECT at 80% and MVII around 90%. The spillover: DHL counts more than 10% of the global container fleet, some 3.6 million TEU, still tied up in port congestion; Xeneta recorded September Far East-Europe on-time arrival at just 4% with average delays of 9.9 days; and congestion in the north is delaying empty boxes returning to Asia, with Drewry already flagging future equipment shortages.",
        [
            S("友通国际（引 Flexport 周度模型：131%、鹿特丹 145%、安特卫普 151%、苏伊士 31 vs 好望角 61、停航 9%/6.2%）", "http://www.pdon.com.cn/article/2216"),
            S("物流123（11-17 壹流融媒：到港运力超常态、拥堵风险升高、Flexport 口径）", "https://www.wl123.com/wu-liu-zi-xun/27800.html"),
            S("今日头条（引 Cyprus Shipping News / Sogese 月报：第 45 周起 129%、9 月准班率 4%、平均延误 9.9 天）", "https://www.toutiao.com/article/7709433751482286632"),
            S("VesselTrackr（11-22 情况快照：第 47 周 131%、鹿特丹 145%、安特卫普 151%、DHL 360 万 TEU 被困）", "https://www.vesseltrackr.com/red-sea-shipping-update"),
            S("Carpamann（堆场/驳船实况与“满舱部分是人为收紧”的解读：安特卫普 Q913 87%、空箱 >100%、驳船 24—72 小时）", "https://www.cpm-scm.com/supply-chain-review/article-1848-zh.html"),
        ],
        True,
    ),
    IT(
        "胡塞武装夺下曼德海峡沿岸高地后警告沙特红海港口：11 月 20 日吉赞港遭袭、HOCC 向吉达港船公司发撤离预警，红海战争险费率升至船价 0.3%—1%",
        "After seizing the high ground above Bab el-Mandeb, the Houthis warn Saudi Red Sea ports: Jizan was struck on 20 November, the HOCC issued an evacuation warning for Jeddah, and Red Sea war-risk premiums have risen to 0.3%–1% of hull value",
        "11 月 15—16 日，沙特支持的也门政府军承认从祖巴卜（Dhubab）机场与曼德海峡周边阵地撤出，理由为“加强亚丁防线”；胡塞武装已巩固对海峡及周边要地的控制，前锋距亚丁约 70 公里。11 月 17 日胡塞军事发言人萨雷亚称已夺取塔伊兹与拉赫季两省 10 个地区、约 7,100 平方公里、击败政府军 12 个师。11 月 20 日晚胡塞称对沙特吉赞省舒盖格电站与吉赞港实施打击并造成重大损失，警告若沙特继续袭击荷台达港或也门电站，将直接打击沙特港口与电站；其人道主义行动协调中心（HOCC）已向吉达港相关船公司、在泊船舶与港口发出撤离警告，称吉达港可能成为军事行动区域。同日沙特领导的联军打击荷台达港；也门新闻部长称荷台达港仍在运营、货物流转预计继续——是否构成商业航运关闭，现有报道未予确认。须并列的相反信号：UKMTO 周报称截至 11 月 18 日的七天内走廊袭击为零，但对“最后一次确认袭船”的时间口径不一（一说 8 月 24 日、一说 10 月 4 日），本条不采信任一单方。流量与成本：截至 11 月 15 日当周曼德海峡日均 25.6 艘（含集装箱船 4.4 艘），苏伊士运河日均 46.1 艘（含 13.9 艘）；10 月曼德海峡过境量比危机前低约 46%（Lloyd’s List Intelligence）。保险端（经纪商报价口径）：红海船舶战争险费率约为船价的 0.3%—1%，一个月前还在 0.1% 及以下；波斯湾 3%—6%，和平时期常规水平约 0.25%。",
        "On 15–16 November the Saudi-backed Yemeni government acknowledged withdrawing from Dhubab airfield and positions around Bab el-Mandeb, citing the need to reinforce Aden’s defences; the Houthis have consolidated control of the strait and nearby high ground, with their forward units about 70 km from Aden. On 17 November Houthi military spokesman Yahya Saree said the group had taken 10 districts across Taiz and Lahj, some 7,100 square kilometres, defeating 12 government divisions. On the evening of 20 November the Houthis said they struck the Shuqaiq power station and Jizan port in Saudi Arabia with significant damage, warning that further Saudi strikes on Hodeidah port or Yemeni power stations would bring direct attacks on Saudi ports and plants; their Humanitarian Operations Coordination Center (HOCC) issued an evacuation warning to carriers, berthed vessels and the port of Jeddah, saying it could become a military operations area. The Saudi-led coalition struck Hodeidah the same day, and Yemen’s information minister described Hodeidah as operational with goods flows expected to continue — available reporting does not confirm a commercial shipping closure. Counter-signals are carried alongside: UKMTO’s weekly report logged zero corridor attacks in the seven days to 18 November, though sources disagree on the date of the last confirmed attack on shipping (24 August in one account, 4 October in another), and this issue endorses neither. Flows and costs: in the week to 15 November Bab el-Mandeb averaged 25.6 vessels a day including 4.4 boxships, against 46.1 a day through Suez including 13.9 boxships; October transits at Bab el-Mandeb ran about 46% below pre-crisis levels (Lloyd’s List Intelligence). On insurance, per broker quotes, Red Sea war-risk premiums are running at 0.3%–1% of hull value against 0.1% or less a month earlier, and 3%–6% in the Persian Gulf against a peacetime norm of about 0.25%.",
        [
            S("Maritime News（11-10—21：政府军撤离祖巴卜、联军 11-20 打击荷台达、HOCC 要求船舶远离沙特红海港口、海峡日均 25.6 艘）", "https://www.maritimenews.com/red-sea/red-sea-shipping-traffic-constrained"),
            S("航运界（经网易转载，11-21：胡塞称打击吉赞电站与吉赞港、警告沙特港口、HOCC 向吉达港发撤离警告）", "https://www.163.com/dy/article/LC93QDLP051985LJ.html"),
            S("今日头条（11-17 萨雷亚称夺取 10 个地区 7,100 平方公里、政府军距亚丁 70 公里、苏伊士周通行 57 艘 +73%）", "https://www.toutiao.com/article/7709526344278819347"),
            S("鑫宸国际物流（保险口径：红海战争险 0.3%—1%、上月 ≤0.1%、波斯湾 3%—6% vs 和平时期 0.25%）", "https://www.xinchenkd.com/?p=7707"),
            S("VesselTrackr（11-22：UKMTO 七日至 11-18 零袭击、10 月曼德海峡 -46%、吉达陆侧延误 10—12 天）", "https://www.vesseltrackr.com/red-sea-shipping-update"),
        ],
        True,
    ),
    IT(
        "双子星把 AE1—AE3 三条亚欧线改回苏伊士：12 月至 2027 年 1 月分批实施，成为首个“完全”恢复红海通行的联盟；ONE 三年来首次过运河",
        "Gemini shifts AE1–AE3 back to Suez from December into January 2027, becoming the first alliance to “fully” restore Red Sea routings, while ONE transits the canal for the first time in three years",
        "11 月 16 日，马士基与赫伯罗特宣布对“双子星”合作框架下的 NE1/NE2/NE3（即 AE1—AE3）三条亚洲—北欧主力航线作结构性调整，改经苏伊士运河而非绕行好望角，12 月至 2027 年 1 月陆续实施——至此双子星率先“完全”恢复亚欧航线经红海、苏伊士通行。同期其他回归动作：11 月 15 日 ONE 旗下“ONE Continuity”轮通过苏伊士运河，为该司近三年来首次；11 月 16 日长荣“Ever Gifted”过运河，行业机构据此判断所有主要班轮公司均已完成至少一个航次的苏伊士回归。流量：截至 11 月 15 日当周双向共 57 艘集装箱船通过苏伊士运河、同比增长 73%（德路里口径）；10 月共 1,338 次过境、为危机后连续第五个月创纪录（Lloyd’s List Intelligence）；11 月 1—8 日日均 14.8 艘集装箱船，为 2023 年 11 月以来最高（AIM Desk）。运力占比：德路里测算亚欧航线约 60% 运力已改走苏伊士、40% 仍绕好望角；Xeneta 口径 10 月投入红海的周运力为 46.73 万 TEU，约为 2023 年 8 月的一半；以星航运是全球前十中唯一尚未恢复、持续绕行的班轮公司。船型结构值得注意：10 月有 24 艘 2 万 TEU 以上巨轮过境、几乎是 9 月的两倍，另有 65 艘 1.6 万—2 万 TEU 船创单月纪录——回归由最大船型领跑，这也是北欧“同时到”压力的来源之一。反面口径：赫伯罗特的完整回归要到 2027 年初才完成，复航不等于复顺。",
        "On 16 November Maersk and Hapag-Lloyd announced a structural change to three Asia-North Europe services under the Gemini Cooperation — NE1, NE2 and NE3, equivalent to AE1–AE3 — routing them via Suez instead of round the Cape, phased from December 2026 into January 2027; Gemini thus becomes the first alliance to “fully” restore Asia-Europe transits through the Red Sea and Suez. Other returns in the same window: ONE’s ONE Continuity transited the canal on 15 November, the carrier’s first in nearly three years, and Evergreen’s Ever Gifted followed on 16 November, which industry trackers read as every major line having completed at least one Suez return voyage. Volumes: 57 boxships transited Suez in both directions in the week to 15 November, up 73% year on year on Drewry’s count; October recorded 1,338 transits, a fifth consecutive post-crisis monthly record (Lloyd’s List Intelligence); and 1–8 November averaged 14.8 containerships a day, the highest since November 2023 (AIM Desk). On capacity shares, Drewry estimates about 60% of Asia-Europe capacity is back on Suez with 40% still round the Cape, while Xeneta puts October Red Sea weekly capacity at 467,300 TEU, roughly half the August 2023 level; Zim is the only top-10 carrier still routing entirely round the Cape. The fleet mix matters: 24 megamax vessels above 20,000 TEU transited in October, almost double September, plus a monthly record of 65 ships in the 16,000–19,999 TEU band — the return is being led by the largest ships, which is part of why North European arrivals are bunching. The other side of the ledger: Hapag-Lloyd says its full return will only complete in early 2027, and a return to the canal is not the same as a return to reliability.",
        [
            S("航运界（经网易转载，11-21：11-16 双子星 NE1/NE2/NE3 改经苏伊士、12 月—2027 年 1 月实施）", "https://www.163.com/dy/article/LC93QDLP051985LJ.html"),
            S("今日头条（11-17：ONE Continuity 11-15 首次过运河、双子星 7 条航线已回归、德路里 60%/40%、以星唯一绕行）", "https://www.toutiao.com/article/7709526344278819347"),
            S("VesselTrackr（11-22：10 月 1,338 次过境、11-01—08 日均 14.8 艘、24 艘巨轮/65 艘 1.6—2 万 TEU 创纪录、赫伯罗特 2027 年初完成回归）", "https://www.vesseltrackr.com/red-sea-shipping-update"),
            S("德路里 WCI 周评（11-19：苏伊士上周 57 艘、亚欧 60% 运力回归）", "https://www.eworldship.com/html/2026/container_market_1120/226195.html"),
        ],
        True,
    ),
]

# ---------------- 热门议题 / Hot Topics ----------------
HOT_TOPICS = [
    IT(
        "WCI 四连跌 3% 至 4,176 美元、跨太平洋第七周下行：上海—纽约 -9% 至 8,194、上海—洛杉矶 -5% 至 7,026，上海—热那亚逆势 +6% 至 4,436；SCFI 三连跌至 3,503.78",
        "WCI falls a fourth week, down 3% to US$4,176, with the transpacific easing for a seventh week: Shanghai-New York -9% to 8,194 and Shanghai-Los Angeles -5% to 7,026, while Shanghai-Genoa bucked the trend at +6% to 4,436; SCFI down a third week to 3,503.78",
        "德路里 11 月 19 日世界集装箱运价指数（WCI）综合值 4,176.22 美元/FEU，环比 -3.0%，为连续第四周下滑，但仍较去年同期高 126%。分航线：上海—纽约 8,194 美元（-9%，近 15 周最低）、上海—洛杉矶 7,026 美元（-5%，近 12 周最低），跨太平洋东行已连续第七周下行；上海—热那亚在连续三周企稳后上涨 6% 至 4,436 美元，上海—鹿特丹持平于 3,496 美元。运力管理：下周跨太平洋已宣布 10 个停航航次（本周 4 个），亚欧/地中海 4 个（本周 5 个）；德路里仍预计跨太平洋下周继续下跌、亚欧因 12 月新合约季与春节前需求走强而获得支撑，部分船公司已宣布 12 月起加收旺季附加费 1,000—1,600 美元/FEU。上海航交所口径：11 月 20 日 SCFI 3,503.78 点、环比 -1.9%，为连续第三周回落（前两周分别 -1.7%、-1.5%），但同比仍高 141.4%；上海—欧洲基本港 3,356 美元/FEU（-1.4%）、20 尺 2,253 美元/TEU（-1.7%）；上海—地中海 4,871 美元/FEU（+2.6%）；上海—美西 6,711 美元/FEU（-5.6%）、美东 8,776 美元/FEU（-6.5%），两者价差 2,065 美元；上海—波斯湾 6,670 美元/TEU（+1.3%），中东地缘风险仍在高位。另一条下月起生效的成本项：马士基公告自 11 月 23 日起，对远东至地中海航线 VGM 超过 25 吨的 20 尺箱加收 400 美元/柜重箱附加费，覆盖合同与 SPOT 产品。须标注的口径差：德路里“亚欧 60%”指的是去程重载段运力占比，不等于六成航次或六成投放运力，引用时须区分。",
        "Drewry’s World Container Index came in at US$4,176.22 per 40ft container on 19 November, down 3.0% week on week, a fourth consecutive decline, though still 126% above a year earlier. By lane: Shanghai-New York at US$8,194 (-9%, a 15-week low) and Shanghai-Los Angeles at US$7,026 (-5%, a 12-week low), with the transpacific eastbound easing for a seventh straight week; Shanghai-Genoa rose 6% to US$4,436 after three flat weeks, while Shanghai-Rotterdam held at US$3,496. On capacity: 10 blank sailings are announced on the transpacific for next week against four this week, and four on Asia-Europe/Mediterranean against five; Drewry still expects the transpacific to fall further while Asia-Europe finds support from December contract season and pre-Lunar New Year demand, with several carriers having announced peak-season surcharges of US$1,000–1,600 per 40ft from December. On the Shanghai Shipping Exchange measure, SCFI closed at 3,503.78 on 20 November, down 1.9% for a third weekly fall (-1.7% and -1.5% in the prior two weeks) yet still 141.4% above a year earlier: Shanghai-Europe base ports at US$3,356 per FEU (-1.4%) and US$2,253 per TEU (-1.7%); Shanghai-Mediterranean at US$4,871 per FEU (+2.6%); Shanghai-US west coast at US$6,711 (-5.6%) and east coast at US$8,776 (-6.5%), a spread of US$2,065; Shanghai-Persian Gulf at US$6,670 per TEU (+1.3%) with geopolitical risk still elevated. One more cost item takes effect next month: Maersk will charge US$400 per 20ft box on Far East-Mediterranean cargo with a verified gross mass above 25 tonnes from 23 November, covering both contract and spot products. A definitional caveat: Drewry’s “60% of Asia-Europe” refers to capacity on the loaded westbound leg, not 60% of voyages or of deployed capacity, and the distinction matters when quoting it.",
        [
            S("德路里中国（11-19 WCI 4,176 美元 -3%、纽约 -9%、洛杉矶 -5%、热那亚 +6%、下周停航 10 班、12 月 PSS 1,000—1,600 美元）", "https://www.eworldship.com/html/2026/container_market_1120/226195.html"),
            S("新浪财经（德路里原文转载：连续第四周下行、同比 +126%、苏伊士上周 57 艘/霍尔木兹 4 艘）", "https://k.sina.cn/article_5952915705_162d248f906703tua6.html"),
            S("网易/航贸瞭望塔（11-22：SCFI 3,503.78 -1.9% 三连跌、同比 +141.4%、WCI 4,176.22 -3.0%）", "https://www.163.com/dy/article/LCB04L6K05568W0A.html"),
            S("信德海事/航运界（11-21：上海—欧洲 3,356、地中海 4,871 +2.6%、美西 6,711 -5.6%、美东 8,776 -6.5%、波斯湾 6,670 +1.3%）", "https://k.sina.com.cn/article_5953189932_162d6782c067054w30.html"),
            S("物流123（11-17：马士基 11-23 起远东—地中海 VGM >25 吨 20 尺箱加收 400 美元）", "https://www.wl123.com/wu-liu-zi-xun/27800.html"),
        ],
        True,
    ),
    IT(
        "一台路由器让全美停飞 4 小时 25 分：11 月 13 日空管通信数据洪水致 22 个航路管制中心中 17 个失稳，1.94 万班取消、安克雷奇在地货机翻四倍",
        "One router grounded the entire US for 4 hours 25 minutes: data flooding on 13 November destabilised 17 of 22 en-route control centres, cancelling 19,400 flights and quadrupling freighters on the ground at Anchorage",
        "美国联邦航空局（FAA）11 月 13 日 15:30—20:15（美东）下令全美所有离港航班停飞，仅豁免医疗、紧急与执法任务，历时 4 小时 25 分，为该机构近三年来首次、也是“9·11”之后规模最大的全国性停摆，已升空的约 3,500 架航班继续落地。原因不是风暴、恐袭或黑客：FAA 称一台新装在阿肯色州埃尔多拉多无线电站点、由承包商 L3Harris 施工的路由器（铜线换光纤工程中的第 69 台）开始向 FTI 通信网络灌入数据，速率约每 4—5 秒 1,000 次连接尝试，导致 22 个航路交通管制中心中 17 个的话音与雷达链路失稳；FAA 关闭涉事设备的相关功能、并在 11 月 17 日暂停同型 60 余台路由器的安装，已排除网络攻击。后果：11 月 13—16 日约 1.94 万个航班取消、近 2.8 万个延误；安克雷奇国际机场在地货机数量在峰值时翻四倍达 26 架；UPS 表示全美离港航班按令暂停，其路易斯维尔世界港周五取消 53 班、至周六上午再取消 41 班；联邦快递称已准备备份方案。空运为何敏感：美国航司日均承运约 6.1 万吨货物，其中大量走客机腹舱——客机停飞，货就停；康捷（Expeditors）提示客户预期漏装、货物被顺延与积压延续到周末，UPS 明确其准时退款保证不覆盖本次停飞导致的延误。损失与政治账：伯恩斯坦测算美国航空、达美、美联航、西南四家直接损失合计超 3.45 亿美元；雷蒙德—詹姆斯把行业运营、旅客赔偿与物流延误一并计入，总量级上看 10 亿美元；交通部长达菲在航班恢复数小时后把空管现代化追加预算请求从约 300 亿美元提高到 500 亿美元。反面口径：Xeneta 认为对航空货运的实际冲击有限、恢复很快，远轻于 3 月中东枢纽长时间关闭。",
        "The FAA ordered every departing flight at every US airport to stay on the ground from 15:30 to 20:15 ET on 13 November, exempting only medical, emergency and law-enforcement missions. The 4 hour 25 minute stop was the agency’s first in nearly three years and the largest nationwide grounding since 9/11, with about 3,500 airborne flights allowed to land. The cause was not a storm, an attack or a hacker: the FAA says a newly installed router at a radio site in El Dorado, Arkansas — the 69th such installation in contractor L3Harris’s copper-to-fibre programme — began flooding its FTI communications network with data at roughly 1,000 connection attempts every four to five seconds, destabilising voice and radar links at 17 of its 22 air route traffic control centres. The agency disabled the offending feature, paused installation of more than 60 routers of the same type on 17 November, and ruled out a cyberattack. The fallout: about 19,400 flights cancelled and nearly 28,000 delayed from 13 to 16 November; cargo aircraft on the ground at Ted Stevens Anchorage peaked at 26, four times normal; UPS paused all US departures under the order and cancelled 53 flights at its Louisville Worldport on Friday plus 41 more by Saturday morning, while FedEx said it was ready to activate backup plans. Why air cargo is exposed: US airlines move about 61,000 tonnes of goods on a typical day, much of it in the bellyholds of passenger jets — when the passenger fleet stops, the freight stops. Expeditors warned of missed connections and backlogs running past the weekend, and UPS said its money-back guarantee does not cover delays caused by the ground stop. On the bill, Bernstein puts direct losses at American, Delta, United and Southwest above US$345 million combined, while Raymond James, counting industry operations, passenger compensation and logistics delays, sees a total that could reach US$1 billion; Transportation Secretary Sean Duffy raised his request for additional air traffic modernisation funding from about US$30 billion to US$50 billion hours after flights resumed. The counter-view: Xeneta told Sourcing Journal the air freight impact was minimal with a fast recovery, far milder than March’s extended shutdown of major Middle East hubs.",
        [
            S("Freight Wire（根因与全过程：埃尔拉多路由器、17/22 个中心、UPS 世界港 53+41 班、日均 6.1 万吨、500 亿美元追加请求）", "https://freightwire.news/content/2366260"),
            S("Logipedia / Air Cargo News（11-13 停飞约 4 小时、安克雷奇在地货机 26 架、达美限制特殊服务、18 日恢复常态）", "https://logipedia.shipeedy.com/en/news/u-s-air-cargo-operations-return-to-normal-after-system-outage"),
            S("US Cargo Link（FTI 每秒 1,000 次连接、4,600 个站点、Expeditors 提示、9·11 后最长）", "https://uscargolink.com/blog/ground-stop-impact-air-cargo"),
            S("民用航空网（11-23 复盘：1.94 万班取消/2.8 万延误、伯恩斯坦 3.45 亿美元、雷蒙德-詹姆斯 10 亿美元级）", "https://www.ccaonline.cn/yunshu/yshot/1256875.html"),
            S("Vantage Logistics（11-18 官方口径：4 小时 25 分、3,500 架空中航班落地、关闭 60 余台同型路由器）", "https://vantage-logistics.com.vn/u-s-air-traffic-update-following-nationwide-ground-stop-impacts-international-air-freight-solutions-bv1105.htm"),
        ],
        True,
    ),
    IT(
        "中美 301 措施再延两月：美方 11 月 6 日把 178 项排除与海事/物流/造船暂停延至 2027 年 1 月 9 日，中方 11 月 9 日对等延至 1 月 10 日；232 机器人调查转入谈判",
        "Washington and Beijing extend the Section 301 pause by two months: the US moved 178 exclusions and the maritime/logistics/shipbuilding suspension to 9 January 2027 on 6 November, China reciprocated to 10 January, and the Section 232 robotics case shifts to negotiation",
        "美东时间 11 月 6 日（截止前最后一个工作日），USTR 同时发布两项公告：把 178 项 301 关税产品排除延长至 2027 年 1 月 9 日 23:59，把针对中国海事、物流与造船业的 301 措施暂停期同样延长至该时点——暂停期内，相关方不就海运服务港口费、以及中国岸桥与货物装卸设备关税产生或缴纳任何责任。程序上有一处不寻常：178 项排除此前既未按惯例发布联邦公报通知、也未启动新一轮公众意见征集，业界普遍判断豁免将如期失效；港口费一项则走了《1974 年贸易法》第 307(a)(2) 条程序（FR Doc 2026-21755，10 月 26 日发布、10 月 30 日截止、收到约 60 份意见）。中方对等：11 月 9 日国务院关税税则委员会与交通运输部同步公告，2 个月内继续暂停 24% 对美加征关税（保留 10%）、暂停对美船舶收取船舶特别港务费延至 2027 年 1 月 10 日；同日 BIS 关于 50% 穿透规则的最终规则在联邦公报刊载，暂停期延至 2027 年 1 月 10 日。若恢复，费率结构需要提前核算（USTR 2025-04-23 通知附件，2026-10-16 修订）：中国船东/运营商按净吨 50→80→110→140 美元（2025-10-14、2026-04-17、2027-04-17、2028-04-17 起）；使用中国建造船舶的非中国运营商按 18→23→28→33 美元/净吨或每卸箱 120 美元取高；外国建造车辆运输船 46 美元/净吨（每年最多计征 5 次）。另一条正在转向的线：10 月 28 日第 11077 号总统公告认定机器人、工业机械及零部件进口可能损害国家安全，但暂不征税，而要求商务部与 USTR 在 180 天内与贸易伙伴谈协议，谈不成再考虑关税、配额与费用——律所判断“没有立刻加税”不等于终局。",
        "On 6 November, the last business day before expiry, USTR issued two notices at once: extending 178 Section 301 product exclusions to 11:59 p.m. ET on 9 January 2027, and extending the suspension of Section 301 actions on China’s maritime, logistics and shipbuilding sectors to the same moment. While the suspension is in effect, no party accrues liability for or pays the port fees on maritime transport services, or the duties on Chinese ship-to-shore cranes and cargo-handling equipment. The procedure was unusual: the 178 exclusions came without the customary Federal Register notice or a fresh comment round, and industry had broadly expected the exclusions to lapse; the port-fee track instead ran under Section 307(a)(2) of the Trade Act of 1974 (FR Doc 2026-21755, published 26 October, comments closed 30 October with about 60 received). China reciprocated on 9 November: the Tariff Commission and the Ministry of Transport extended, for two months, the suspension of the additional 24% tariff on US goods (keeping 10%) and of the special port fees on US-linked vessels, the latter to 10 January 2027; the same day a BIS final rule published in the Federal Register pushed the affiliates (50% ownership) rule suspension to 10 January 2027. Should the measures return, the fee structure needs modelling in advance (USTR annex of 23 April 2025, revised 16 October 2026): Chinese-owned or -operated vessels at US$50, then 80, 110 and 140 per net ton from 14 October 2025, 17 April 2026, 17 April 2027 and 17 April 2028; operators of Chinese-built ships at US$18, 23, 28 and 33 per net ton or US$120 per container discharged, whichever is higher; and foreign-built vehicle carriers at US$46 per net ton, capped at five calls a year. A second track is pivoting: Proclamation 11077 of 28 October found that imports of robotics, industrial machinery and parts may impair national security but imposed no tariffs for now, directing Commerce and USTR to negotiate agreements with trading partners within 180 days, with tariffs, quotas and fees possible if talks fail — as counsel notes, the absence of tariffs is not the final word.",
        [
            S("ArentFox Schiff（11-09 生效：301 海事暂停延至 2027-01-09 23:59、暂停期内不产生港口费与岸桥关税责任、232 机器人公告 11077 转谈判）", "https://www.afslaw.com/perspectives/customs-import-compliance-blog/the-customs-and-trade-world-turns-november-2026"),
            S("绵阳市贸促会（11-06 USTR 两项公告压线发布、178 项未走征求意见、11-09 BIS 50% 穿透规则延至 2027-01-10、中方同步延期）", "https://ccpit.mianyang.cn/mysmch/c100003/202611/d92fbb177c184a159a2ed49ad26d1a55.shtml"),
            S("浙江省对外贸易公共服务平台（第 307(a)(2) 条程序、FR Doc 2026-21755、约 60 份意见、费率附件 I/II/III）", "http://www.zjmade.cn/ecloud/plat/site/detail.html?newsId=78D3A71826B840A6A3CC9D1CC1DF5006"),
            S("交通运输部公告（2026-11-09：继续暂停对美船舶收取特别港务费至 2027-01-10，含 400/640/880/1120 元每净吨阶梯）", "https://baike.baidu.com/item/%E7%89%B9%E5%88%AB%E6%B8%AF%E5%8A%A1%E8%B4%B9/66826400"),
            S("West World Trade（11-19 WCI 同期记录：USTR 延期与 301 暂停的进口方含义）", "https://westworldtrade.com/en/blog/container-rates-fall-transpacific-november-2026"),
        ],
        True,
    ),
    IT(
        "2026 世界航商大会在香港举行：交通运输部表态支持香港稳定箱量，香港与洋浦、湛江、比雷埃夫斯分别签下伙伴港与首条绿色走廊",
        "The 2026 World Maritime Merchants Forum opens in Hong Kong: the Ministry of Transport backs stable box volumes for the city, which signs partner-port and first green-corridor deals with Yangpu, Zhanjiang and Piraeus",
        "2026 世界航商大会 11 月 16 日起在香港举办，主题“畅航通链 驭变致远”，汇聚航运、港口、贸易、金融与科技界。全国政协副主席梁振英致辞：受地缘政治影响，供应链韧性遭遇挑战，数字智能化与绿色化转型全面来临，航运业正处于转折点；建议发挥香港“一国两制”下的法律、商业生态与航运服务优势，提升枢纽功能，形成香港港口设施、制度优势与大湾区集群协同效应。香港特区行政长官李家超：面对地缘政治变局与供应链重塑，全球航运业比以往任何时候都更需要确定性和战略协同，香港是国际航运界可靠的“避风港”；航运贸易的未来取决于保持航道畅通、维护国际海事法与标准。交通运输部副部长李兴湖：将支持香港稳定箱量、大湾区港口协同以及绿色燃料加注，巩固提升香港国际航运中心地位。招商局集团董事长缪建民倡议：健全多元化、强韧性的国际运输通道体系，推动技术共研共享、标准互认互通，探索建立智慧航运联盟，深化国际绿色燃料联盟合作，推动制定全球统一的减排框架——以生态共建代替规模竞赛。国际海事组织秘书长多明格斯视频致辞：航运是国际贸易基石，但当下安全形势严峻（呼应本期红海与霍尔木兹条目），行业需依托信任构筑韧性、保障海员安全。会上落地三项具体安排：香港与海南洋浦港建立伙伴港口关系；与广东湛江共建香港首条“绿色能源走廊”；与希腊比雷埃夫斯港共建香港首条“绿色航运走廊”并建立伙伴港口关系；香港船东互保协会签发首张保赔险保单。",
        "The 2026 World Maritime Merchants Forum opened in Hong Kong on 16 November under the theme “connecting routes, navigating change”, drawing shipping, port, trade, finance and technology participants. Vice-chairman of the CPPCC Leung Chun-ying said geopolitical pressure is testing supply chain resilience while digital-intelligent and green transitions arrive in full, putting shipping at a turning point, and argued Hong Kong should leverage its legal, commercial and maritime-services advantages under “one country, two systems” to lift its hub function and build cluster synergies with Greater Bay Area ports. Chief Executive John Lee said that amid geopolitical shifts and supply chain reshaping the industry needs certainty and strategic alignment more than ever, and that Hong Kong is a reliable “safe harbour” for international shipping, with the future depending on keeping lanes open and upholding international maritime law and standards. Vice-minister of transport Li Xinghu said the ministry will support Hong Kong in stabilising container volumes, coordinating Greater Bay Area ports and developing green fuel bunkering. China Merchants Group chairman Miao Jianmin proposed a diversified, resilient international transport corridor system, shared technology and mutual recognition of standards, a smart shipping alliance, deeper cooperation in the International Green Fuel Alliance and a globally harmonised emissions framework — replacing scale competition with ecosystem building. IMO Secretary-General Arsenio Dominguez, speaking by video, called shipping the cornerstone of trade while noting the severity of the current security situation — echoing this issue’s Red Sea and Hormuz items — and urged the industry to build resilience on trust and protect seafarers. Three concrete arrangements were signed: a partner-port relationship between Hong Kong and Hainan’s Yangpu port; Hong Kong’s first “green energy corridor” with Zhanjiang in Guangdong; and Hong Kong’s first “green shipping corridor” plus a partner-port relationship with Greece’s Piraeus; the Hong Kong Shipowners P&I Association also issued its first protection-and-indemnity policy.",
        [
            S("新华社（经中国网转载，11-16 大会开幕：梁振英/李家超/李兴湖/缪建民/多明格斯致辞、三项签约）", "https://www.china.com.cn/txt/2026-11/17/content_118777106.shtml"),
            S("中央政府驻港联络办（同一通稿繁体版：洋浦伙伴港、湛江绿色能源走廊、比雷埃夫斯绿色航运走廊、首张保赔险保单）", "http://big5.locpg.gov.cn/gate/big5/www.locpg.gov.cn/20261117/373b72383bf94a2186331a2b151fd279/c.html"),
        ],
        False,
    ),
]

# ---------------- 研究瞭望 / Research ----------------
RESEARCH = [
    IT(
        "Gartner 调研 303 位供应链负责人：47% 过去两年平均减员 10.5%，其中 66% 集中在初级岗——中高级岗反增 9%、64% 称高管层未变",
        "Gartner’s survey of 303 supply chain leaders: 47% cut headcount by an average 10.5% over two years, 66% of that at entry level, while mid/senior roles grew 9% and 64% report no change at executive level",
        "Gartner 于 2026 年 5 月 5 日至 6 月 11 日调研北美、西欧、亚太与拉美 303 位供应链负责人，受访者均对所在组织 AI 战略有可见度或影响力、且组织已在某种程度上把 AI 嵌入工作流。核心数字：47% 的供应链在過去两年平均减员 10.5%，主因是 AI 的影响；在有减员的组织中，66% 表示削减集中在初级岗，是其他层级的两倍以上；与此同时中高级岗人数平均增加 9%，64% 的负责人称高管层人数未变。Gartner 供应链实践总监分析师 Tess Frenzel 的判断是：AI 正在比多数首席供应链官重设人才梯队更快地削薄初级队伍，由此形成的未来能力缺口反而会削弱组织自身的 AI 表现；把“初级岗被智能体接手”当成省钱，等于切断资深人才的来源。高绩效企业（按 AI 集成度、AI 驱动自动化与业务结果取前 25%）的做法不是简单裁人，而是抬高初级岗门槛——相比两年前要求更多领域知识与分析技能、更高供应链经验，并让初级员工参与更少重复、更有分量的决策。Gartner 给 CSCO 的三条建议：把技术型初级员工与中高级员工配对，培养业务判断力并支撑 AI 部署与监督；建立对 AI 使用的可见性、定期检验模型假设与数据、为结果指定明确责任人；采用交叉流动的团队结构以对齐 KPI、分散知识。须标注：样本 303 人且全部已引入 AI，属“已采用者”自选样本，不能外推为全行业减员率；减员与 AI 的因果由受访者自评，非企业财务数据核验。",
        "Gartner surveyed 303 supply chain leaders across North America, Western Europe, Asia-Pacific and Latin America between 5 May and 11 June 2026; all respondents had visibility into or influence over their organisation’s AI strategy and all represented organisations that had integrated AI into workflows to some degree. The findings: 47% of supply chains cut headcount by an average of 10.5% over the past two years, primarily because of AI; among those reporting reductions, 66% say the cuts were concentrated at entry level, more than double the share reporting reductions at other levels; mid- and senior-level headcount rose 9% on average, and 64% of leaders say executive-level numbers are unchanged. Tess Frenzel, director analyst in Gartner’s supply chain practice, argues that AI is thinning the entry-level workforce faster than most chief supply chain officers are redesigning the talent pipeline, creating a future capability gap that will actually weaken organisations’ AI performance — treating agent-handled entry work as a saving cuts off the source of future senior talent. High performers (the top 25% on AI integration, AI-enabled automation and business outcomes) respond not by cutting but by elevating entry-level roles: more domain-specific and analytics skills, more supply chain experience than two years ago, and less repetitive, more consequential work. Gartner’s three recommendations for CSCOs: pair technically skilled entry-level employees with mid- and senior-level staff to build business acumen and support AI deployment and oversight; establish visibility into AI use, regularly test model assumptions and data, and assign clear accountability for outcomes; and adopt cross-pollinated team structures to align KPIs and disperse knowledge. Caveats: the sample is 303 leaders who have already adopted AI, a self-selected population that cannot be extrapolated to an industry-wide reduction rate, and the AI-to-headcount link is self-reported rather than verified against company financials.",
        [
            S("IT-Online（Gartner 原文要点：303 人、5-05—6-11、47%/10.5%、66% 初级岗、中高级 +9%、高管 64% 不变）", "https://it-online.co.za/?p=324063"),
            S("Supply Chain Digital（引 Tess Frenzel 原话与高绩效企业“抬高初级岗”做法）", "https://supplychaindigital.com/news/gartner-explores-the-impact-of-ai-on-supply-chain-headcounts"),
            S("Inside Logistics（独立成稿：47% 减员 10.5%、66% 集中初级岗、样本期 2026 年 5—6 月）", "https://www.insidelogistics.ca/artificial-intelligence-ai/ai-linked-to-supply-chain-headcount-reductions"),
            S("MHL News（47%/10.5%、66%、配对与治理建议全文）", "https://www.mhlnews.com/labor-management/news/55415072/47-of-supply-chains-reduced-headcount-by-10-due-to-ai"),
        ],
        True,
    ),
    IT(
        "麦肯锡：智能体重做业务计划，某生命科学企业预测会从近 100 场压到流程重构，人力工时 -83%、预测误差 -50%；化工试点库存 -20%—30%",
        "McKinsey: rebuilding planning around agents cut person-hours by 83% and forecast errors by about 50% at one life sciences firm, after a monthly cycle that had run nearly 100 meetings; chemicals pilots saw inventory fall 20%–30%",
        "麦肯锡报告《Reinventing Business Planning With Agentic AI》（用智能体重做业务计划）给出的核心案例：一家生命科学企业原来的月度预测流程涉及近 100 场会议、多轮修订，部分环节要做 8—10 轮手工修改，计划团队依赖表格与反复复核来对齐预测并纳入外部因素；用 AI 预测加自动化重构流程后，预测误差下降约 50%、所需人力工时下降 83%。机制上，预测模型用历史与外部数据生成预测，智能体负责收集整理信息、追查异常结果、检验假设、解释预测为何变化并给出建议，还能在既定权限内执行已批准的决策、把复杂或高风险事项上交人工。可迁移的比例关系：麦肯锡研究发现预测准确率每提升 1 个百分点，成品库存约减少 2.7 个百分点（跨行业、跨企业差异较大）；在其跟踪的化工企业计划转型中，预测准确率提升 15—20 个百分点，第一阶段在手库存下降 20%—30%。克制口径（须与标题数字并列）：完全自主的 S&OP 仍处早期，多数部署仍是“AI 出建议、人工批准”；“多数计划活动人力工时最多降 50%”是重构后的目标值，而非已确立的跨行业结果；报告原话是“稀缺能力不再是把数字算出来，而是监督一个 AI 驱动的决策系统、并知道它什么时候错了”。须标注：83%/50% 来自单一企业案例，2.7 倍为关联关系而非因果，本条四家链接同属 ANI 一篇稿件转载，未见麦肯锡原文独立复核。",
        "McKinsey’s report, Reinventing Business Planning With Agentic AI, centres on one case: a life sciences company whose monthly forecasting process involved nearly 100 meetings, multiple revision cycles and, in some areas, eight to ten rounds of manual changes, with planning teams leaning on spreadsheets and repeated reviews to reconcile forecasts and fold in external factors. After redesigning the process around AI-based forecasting and automation, forecast errors fell by roughly 50% and the person-hours required dropped 83%. Mechanically, predictive models generate forecasts from historical and external data while agents collect and organise information, investigate unusual results, test assumptions, explain why a forecast moved and recommend actions; within defined limits they can execute already-approved decisions and escalate complex or high-risk cases to people. The transferable relationships: McKinsey finds each one-percentage-point gain in forecast accuracy associated with roughly 2.7 percentage points less finished-goods inventory, with wide variation across industries and companies; in chemicals transformations it tracked, accuracy improved 15–20 points and on-hand inventory fell 20%–30% in the first phase. The restraint, which belongs beside the headline numbers: fully agentic S&OP remains early, with most deployments still having AI recommend and humans approve; the “up to 50% fewer person-hours” figure is a post-redesign target rather than an established cross-industry result; and the report’s own line is that “the scarce capability is no longer producing a number — it is supervising an AI-enabled decision system and knowing when that system is wrong”. Caveats: the 83% and 50% come from a single company case, the 2.7-point link is an association rather than causation, and all four links are syndicated from one ANI story — McKinsey’s original was not independently checked for this issue.",
        [
            S("The Economic Times / ANI（11-18：近 100 场会议、8—10 轮手工修改、误差 -50%、工时 -83%、2.7 倍关系、化工 15—20pp 与库存 -20%—30%）", "https://widget.economictimes.indiatimes.com/tech/artificial-intelligence/agentic-ai-can-reduce-business-planning-workload-by-83-forecast-errors-by-50-mckinsey/articleshow/135955270.cms"),
            S("BW Businessworld（含报告全名 Reinventing Business Planning With Agentic AI 与流程重构细节）", "https://www.businessworld.in/article/agentic-ai-can-cut-forecast-errors-by-50-planning-workload-by-83-mckinsey-634206"),
            S("NewKerala（ANI 稿全文：单案例口径、“最多 50%”为目标值而非既有结果）", "https://www.newkerala.com/news/a/agentic-ai-can-reduce-business-planning-workload-83-846.htm"),
            S("We Are The Frontier（独立评述：指出 83% 来自单一生命科学案例、2.7 点为跨企业关联、50% 为预测值）", "https://wearethefrontier.org/world/2026/11/18/agentic-ai-cuts-planning-hours-forecast-errors"),
        ],
        False,
    ),
    IT(
        "安永联合中物联发布双报告：物流供应链 AI 渗透率超 37%、运输环节 78%，智能采购让效率升 30% 以上、采购周期缩短 50% 以上",
        "EY and CFLP release twin reports: AI penetration in logistics and supply chains tops 37%, reaching 78% in transport, while smart procurement lifts efficiency by over 30% and cuts cycle time by more than 50%",
        "在第九届中国国际进口博览会服务贸易展区，安永联合中国物流与采购联合会发布《中国供应链发展报告（2025—2026）》与《全球供应链发展趋势蓝皮书（2026）》。硬数字：物流供应链领域人工智能应用渗透率超过 37%，其中运输环节以 78% 居首，安全合规 52.73%、智能仓储 47.27%；采购领域，采用智能采购供应链的企业相较传统模式采购效率可提升 30% 以上、采购周期可缩短 50% 以上。技术形态上，报告称以生成式大模型为引领，机器视觉、智能体、具身智能协同演进，已在采购管理、需求预测、库存优化、智能调度、风险管理等核心环节深度应用。定位判断：中国正从“世界工厂”向整合研发、生产、物流、服务的“全球供应链枢纽”演进，供应链出海已从产品输出、产能合作进入产业链供应链系统性出海阶段。蓝皮书对 2027 年的五大趋势：技术智能化（从“人找数据、人做判断”转向系统感知、模型分析、智能决策、自动执行）、网络韧性化（在效率与冗余之间建立动态平衡）、绿色可持续化（碳排进入产品/采购/生产/贸易决策，绿色能力成为参与全球产业链竞争的基础能力）、地缘战略化（在哪采购、在哪生产、如何布局供应商成为战略核心）、治理人本化（人的价值集中在战略判断、复杂决策、跨组织协同与责任治理）。三股结构性力量被点名为底层变量：AI 推动供应链从“自动化”到“自主化”、地缘变化把风险从外部变量转为经营成本、绿色规则让碳足迹从披露指标变为商业约束。须标注：渗透率与效率提升均为报告方基于调研的自述口径，未见独立第三方复核； “30%/50%” 是采用智能采购企业相对传统模式的对比值，不是全行业平均改善。",
        "At the service trade exhibition of the ninth China International Import Expo, EY and the China Federation of Logistics & Purchasing released two reports: the China Supply Chain Development Report 2025–2026 and the Global Supply Chain Trends Blue Book 2026. The hard numbers: AI application penetration in logistics and supply chains exceeds 37%, led by transport at 78%, with security and compliance at 52.73% and smart warehousing at 47.27%; in procurement, companies using intelligent procurement report efficiency gains above 30% and cycle times more than 50% shorter than conventional models. On technology, the report describes generative models leading a co-evolution with machine vision, agents and embodied intelligence, already deeply applied in procurement, demand forecasting, inventory optimisation, scheduling and risk management. On positioning, it argues China is moving from “world factory” towards a “global supply chain hub” integrating R&D, production, logistics and services, with outbound supply chains shifting from product exports and capacity cooperation to systemic chain-level expansion. The blue book’s five trends for 2027: technology intelligence, moving from people finding data and making judgements to system sensing, model analysis, intelligent decisions and automated execution; network resilience, balancing efficiency against redundancy in supplier mix, footprint, inventory and critical materials; green sustainability, with carbon entering product, procurement, production and trade decisions as a baseline competitive capability; geopolitical strategy, making where to buy, where to make and how to structure suppliers a board-level question; and human-centric governance, with human value concentrated in strategic judgement, complex decisions, cross-organisational coordination and accountability. Three structural forces are named as the underlying variables: AI pushing supply chains from automation to autonomy, geopolitics converting risk from an external variable into an operating cost, and green rules turning carbon footprints from disclosure metrics into commercial constraints. Caveats: the penetration and efficiency figures are the publishers’ own survey-based claims without independent third-party verification, and the 30%/50% figures compare smart-procurement adopters with conventional models rather than representing an industry-wide average improvement.",
        [
            S("安永 EY（经新浪财经发布，11-08：37%/78%/52.73%/47.27%、效率 +30%、周期 -50%、五大趋势、陈啸风五能力）", "https://finance.sina.com.cn/wm/2026-11-08/doc-inixxutq4392408.shtml"),
            S("管理咨询网（《全球供应链发展趋势蓝皮书(2026)》27 页摘要与目录：四重目标并行、CBAM 硬门槛、中国+其他基地）", "https://hy.chnmc.com/hyjj/hysj/2026-11-08/17176.html"),
            S("东方财富（同一发布稿转载：五大趋势全文与中国企业战略应对段）", "https://caifuhao.eastmoney.com/news/20261108002057069631640"),
        ],
        False,
    ),
]

# ---------------- 应用风向 / Apps & Adoption ----------------
APPS = [
    IT(
        "DHL 供应链把 AI 编排搬进在运仓库：9,000 台机器人、15 亿次拣选、1,400 次 AI 部署（2026 年 500 次），95% 仓库完成数字化",
        "DHL Supply Chain moves AI orchestration into live warehouses: 9,000 robots, 1.5 billion picks, 1,400 AI deployments including 500 in 2026, and 95% of sites digitally equipped",
        "DHL 供应链 11 月 9 日发布：在“智能供应链”（Intelligent Supply Chain）框架下，把 AI 驱动的自适应机器人从概念验证推进到在运仓库，并把 AI 编排（AI orchestration）引入实际运营。两者分工：自适应机器人不再只走预定路径或按预定指令动作，而是围绕既定目标解读环境变化、在遇到未预期状况时自行选择替代动作；AI 编排是一层数字控制中枢，把数据、智能体、机器人、人与其他机械连成一个统一作业团队，帮助现场主管应对需求波动、实时调配资源、提升客户满意度与员工留存。正在测试的一条工作流把自主移动机器人、包装自动化与仓库管理系统串联，依据实时订单信息动态分配人力与设备。存量底盘：全球已部署超过 9,000 台机器人、完成逾 15 亿次机器人拣选；使用波士顿动力 Stretch 完成 1,000 万次机器人卸箱；高级分析与 AI 解决方案部署逾 1,400 次，其中仅 2026 年就超过 500 次；对话式 AI 交互时长累计超过 250 万分钟；先进数字化方案已覆盖全球 95% 以上仓库。全球数字化转型负责人 Tim Tetzlaff 的两句定调：“当前首要任务是把已验证的机器人铺到更多站点，同时把下一代 AI 自适应机器人从试点推进到实际运营”；“数字 AI 优化信息流、物理 AI 优化物料流，二者与人力结合才能得到最高效、灵活、有韧性的端到端供应链”，并称“最成功的供应链不会是完全自动化的”。须标注：全部数字来自 DHL 自述，公告未披露编排试点的具体站点、推广时间表，也未提供吞吐或留存改善的独立测量。",
        "DHL Supply Chain said on 9 November that, under its Intelligent Supply Chain framework, it is moving AI-powered adaptive robotics from proof of concept into live warehouses and bringing AI orchestration into actual operations. The division of labour: adaptive robots work toward a goal rather than following only predefined routes or instructions, interpreting their surroundings and choosing alternative actions when conditions differ from plan; AI orchestration is a digital control layer that connects data, agents, robotics, people and other machinery into a unified operating team, helping site leaders manage demand fluctuations, allocate resources in real time, improve customer satisfaction and support retention. One workflow in testing links autonomous mobile robots, packaging automation and warehouse-management systems so resources are allocated from real-time order information. The installed base: more than 9,000 robots deployed worldwide with over 1.5 billion robotic picks, 10 million robotic case unloads using Boston Dynamics’ Stretch, advanced analytics and AI solutions deployed more than 1,400 times including more than 500 in 2026 alone, more than 2.5 million minutes of conversational AI interactions, and advanced digitalisation in more than 95% of its global warehouses. Tim Tetzlaff, global head of digital transformation, framed it in two lines: the immediate priority is “to continue scaling our proven robotics across more sites while moving the next generation of adaptive AI-powered robotics from pilots into live operations”, and “digital AI optimises how information flows, while physical AI optimises how material flows — when combined with our human workforce, they create the most efficient, flexible and resilient end-to-end supply chain”, adding that “the most successful supply chains will not be fully automated”. Caveats: every figure is DHL’s own; the release does not name the live sites in the orchestration pilot, gives no timetable for broader rollout, and reports no independent measurement of throughput or retention effects.",
        [
            S("DHL 官方新闻稿（11-09：9,000 台机器人、15 亿次拣选、1,000 万次 Stretch 卸箱、1,400 次 AI 部署含 500 次在 2026、95% 仓库、Tetzlaff 原话）", "https://www.dhl.com/us-en/home/press/press-archive/2026/dhl-supply-chain-doubles-down-on-digitalization-strategy-pilots-adaptive-robotics-and-ai-orchestration.html"),
            S("Aspire Navigators（独立成稿：自适应机器人定义、AI 编排 PoC 后进在运、2030 年营收 +50% 目标）", "https://aspirenavigators.com/dhl-tests-ai-powered-robotics-to-transform-warehouse-operations/"),
            S("Statadventure（引 Robotics & Automation News：明确“未披露试点站点与推广时间表、无独立吞吐测量”）", "https://statadventure.com/?p=2336"),
            S("腾讯新闻（11-17 中文报道：物理 AI 与数字 AI 分工、Stretch 1,000 万次卸货、95% 仓库数字化）", "https://news.qq.com/rain/a/20261117A0353Y00"),
        ],
        True,
    ),
    IT(
        "郑州物流博览会现场：中国移动仓储调度大模型把货量预测准确率做到 85% 以上，贯通货位推荐、装车配载与多式联运",
        "At the Zhengzhou logistics expo, China Mobile’s warehouse-scheduling model claims volume-forecast accuracy above 85%, linking slot recommendation, load planning and multimodal transport",
        "《证券日报》11 月 21 日现场报道：11 月 19—21 日第二十三届中国国际运输与物流博览会在郑州举办，AI 大模型赋能仓储调度、新能源重卡补能网络、公铁及铁海联运方案集中亮相。中国移动展台的可核查细节：针对仓储物流运营中的货量预测、资源调配、装车配载等痛点，以“仓储调度大模型”贯通货量预测、货位推荐、装车配载、多式联运等关键环节；其中针对波动型仓库货量预测难、资源调配不及时，自研结构化数据大模型，结合中国物流集团仓储数据构建货量预测、趋势分析与辅助决策能力，目前在酒类、快消品、大宗商品等场景，周级与月级出入库货量预测趋势准确率不低于 85%——现场工作人员的解释是，预测能力提升有助于提前安排仓储空间、人力与运输资源，减少资源闲置与调配不及时带来的额外成本。同一展馆的另一条路径在“感知层”而非“模型层”：通过部署无源感知设备并与商品无源标签结合，替代传统繁重的人工信息采集，提高出入库与在库管理效率。末端与配套：特来电展示三层无人车运营生态，已在青岛落地，实现无物流车自动泊车、自动补能与自动清洗检修的全程无人化运营。须标注：85% 为“趋势准确率”而非单点绝对误差，且为企业现场自述、口径未公开（样本周期、SKU 粒度、基线均未说明），不构成可复现的第三方评测；本条仅见《证券日报》一家现场报道。",
        "Securities Daily reported from the floor on 21 November: the 23rd China International Transport and Logistics Expo ran in Zhengzhou from 19 to 21 November, with large-model-enabled warehouse scheduling, new-energy heavy-truck charging networks and road-rail and rail-sea intermodal schemes on show. The checkable detail at China Mobile’s stand: to address volume forecasting, resource allocation and load planning pain points, a warehouse-scheduling model links volume forecasting, slot recommendation, load planning and multimodal transport; for volatile warehouses where forecasting is hard and resources are allocated late, the company built a structured-data model on China Logistics Group’s warehouse data to deliver volume forecasting, trend analysis and decision support, and says weekly and monthly inbound/outbound trend accuracy is no lower than 85% in liquor, fast-moving consumer goods and bulk commodities — its staff argument being that better forecasts let the operator pre-arrange space, labour and transport capacity and avoid idle resources and late reallocation. A second path in the same hall sits at the sensing layer rather than the model layer: passive sensing devices combined with passive tags on goods replace heavy manual data collection and speed up inbound, outbound and in-warehouse management. At the last mile, TELD showed a three-layer unmanned-vehicle operating ecosystem already live in Qingdao covering automatic parking, automatic charging and automatic cleaning and inspection for logistics vehicles. Caveats: the 85% is trend accuracy rather than point-level absolute error, it is the company’s on-site claim with no published definition (sample period, SKU granularity and baseline are all unstated), and it is not a reproducible third-party benchmark; this item rests on a single on-site report by Securities Daily.",
        [
            S("证券日报（11-21 现场：郑州物博会、仓储调度大模型贯通货量预测/货位推荐/装车配载/多式联运、周月级趋势准确率 ≥85%、无源感知、特来电青岛无人化）", "http://www.zqrb.cn/finance/hangyedongtai/2026-11-21/A1795160991700.html"),
            S("国际在线河南（11-20 展会背景，非该方案独立佐证：第 23 届物博会首次落户河南、4 万余平米、20 余国数百家展商、1.5 万人次）", "https://hn.cri.cn/20261120/b96e6eac-902a-463d-8c74-1ebe4a471894.html"),
        ],
        False,
    ),
    IT(
        "新华社走笔天津港第二集装箱码头：ART 学会“重去重回”，双重运行比例 29%、设备利用率提升 19.8%，近百台机器人由算法派车",
        "Xinhua tours Tianjin Port’s second container terminal: its ART robots learned “loaded-out, loaded-back” runs, hitting a 29% dual-operation ratio and lifting equipment utilisation 19.8%, with nearly 100 robots dispatched by algorithm",
        "新华社天津 11 月 19 日电：天津港第二集装箱码头岸桥吊具起落，一辆辆人工智能运输机器人（ART）往返于船边与堆场，无需司机操控。今年这批机器人练出的新本领是“少跑空趟”，即“重去重回”——船舶装卸货时，机器人可以运出口箱去装船，再接进口箱回堆场，减少空驶；今年“长征”轮靠泊作业当天，机器人双重运行比例达到 29%，设备利用率提升 19.8%。难点不在单车自主，而在近百台机器人紧密衔接：最初版 ART 车辆调度算法过于简单、耗时预测误差大，导致机器人无法精准衔接作业环节；团队把码头道路网络与高清地图拼接、反复修正耗时预测，再用历史数据模拟上百种作业情况，今年 4 月完成最新版调度算法，“五一”假期实船测试跑通“重去重回”。码头背景：2021 年 10 月 17 日投运，为全球首个“智慧零碳”码头；2025 年“地中海阿林娜”号在此完成 23,534 标准箱单航次装卸，创下当时中国自动化集装箱码头单航次作业量纪录；今年获中国土木工程詹天佑奖。绿色配套：生产及辅助设备全部电动化，风电、光伏年发电量约 6,000 万千瓦时，三个泊位具备高压岸电接入能力。须标注：29% 与 19.8% 为单船单日作业口径，非年度平均；两个数字均来自新华社通稿中的企业介绍，无第三方核验，另一条链接为“央媒看滨城”对该通稿的转载。",
        "Xinhua’s Tianjin dispatch of 19 November: at Tianjin Port’s second container terminal, quay cranes work as artificial-intelligence transport robots (ARTs) shuttle between ship and yard without drivers. This year the fleet learned to cut empty runs — “loaded out, loaded back” — so that during cargo operations a robot can carry an export box to the ship and bring an import box back to the yard; on the day the vessel Chang Zheng called, the dual-operation ratio reached 29% and equipment utilisation rose 19.8%. The hard part is not a single autonomous vehicle but choreographing nearly 100 of them: the first dispatch algorithm was too simple, its time estimates too error-prone for the robots to hand off precisely, so the team stitched the terminal road network onto high-definition maps, repeatedly corrected travel-time prediction and simulated hundreds of operating scenarios against historical data, completing the latest scheduling algorithm in April this year and proving “loaded out, loaded back” in live operations over the May Day holiday. Terminal background: commissioned on 17 October 2021 as the world’s first “smart zero-carbon” terminal; in 2025 MSC Arina completed a 23,534 TEU single-call discharge there, then a record for a Chinese automated container terminal; this year it won the Tien-yow Jeme Civil Engineering Prize. On the green side, production and auxiliary equipment is fully electric, wind and solar generate about 60 million kWh a year, and three berths have high-voltage shore power. Caveats: the 29% and 19.8% figures are single-vessel, single-day operating measures rather than annual averages, both come from company information in the Xinhua dispatch with no third-party verification, and the second link is a “central media on Binhai” republication of the same story.",
        [
            S("新华社天津（11-19：ART 重去重回、长征轮 29%、利用率 +19.8%、4 月完成调度算法、6,000 万千瓦时、三泊位岸电）", "http://www.tj.news.cn/20261119/a2ca3dfe36484c59945c6ca05d631907/c.html"),
            S("腾讯新闻「央媒看滨城」（11-23 转载同一通稿，含 2021-10-17 投运与詹天佑奖背景）", "https://news.qq.com/rain/a/20261123A03SP400"),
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

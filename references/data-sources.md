# Data Sources — 来源目录、合规核查、平台矩阵、检索式

本文件是 `market-analysis` 的数据采集手册。原则：**先找官方与一手，再找行业报告，最后用社媒做质感**；每条数据留 URL + 日期。

---

## 1. 证据层级（决定置信度）

| 层级 | 类型 | 例子 |
|---|---|---|
| L1 | 一手商业数据 | CRM、成交价、转化率、留存、渠道报价单 |
| L2 | 观察到的市场行为 | 在投广告、平台销量榜、评价数、门店数、招聘岗位、认证公示 |
| L3 | 搜索/需求代理 | 关键词量、CPC、Google Trends、平台联想词 |
| L4 | 第三方报告 | 咨询机构、政府统计、行业协会、平台报告 |
| L5 | 专家意见 | 从业者访谈、行业媒体观点 |
| L6 | 弱代理（**不可单独作结论**） | 无来源的"市场规模"文章、趋势博客、AI 摘要 |

---

## 2. 来源目录（按区域）

> 二手转引会失真：**尽量找到原始机构页面**再引用。

### 全球 / 跨区域
- 统计与宏观：World Bank Open Data、IMF WEO、WTO、OECD、ILO
- 贸易：UN Comtrade、ITC Trade Map（按 HS 编码查进出口）
- 行业：Euromonitor、Statista、Mintel、Kantar、Nielsen、Grand View / MarketsandMarkets（口径常偏大，只作交叉参考）
- 咨询：McKinsey、BCG、Bain、Kearney、Deloitte、PwC（注意发布年份与利益相关方）
- 搜索：Google Trends、Google Keyword Planner、DataForSEO（若已接入）
- 社媒：TikTok / Instagram / YouTube / X / Reddit / LinkedIn 公开数据

### 美国
- 人口与经济：Census Bureau、BLS、BEA、FRED
- 监管：FDA、FTC、CPSC、FCC、EPA；州级（如加州 Prop 65 / OEHHA）
- 公司披露：SEC EDGAR（10-K / S-1）
- 零售：Census 零售销售、NPD/Circana、平台类目榜（Amazon Best Sellers）

### 欧盟 / 英国
- 统计：Eurostat；各国统计局
- 监管：ECHA、EFSA、EC（CPNP / CosIng）、UK FSA、UK OPSS
- 合规：GPSR、REACH、EPR、CE 标识（品类相关）
- 公司：各国公司注册处（UK Companies House、德国 Handelsregister）

### 中国（含出口侧）
- 国家统计局、海关总署（进出口 HS 数据）、商务部、工信部、央行
- 行业协会（如中国造纸协会、中国香料香精化妆品工业协会等，品类对应）
- 上市公司：巨潮资讯 / 交易所公告 / Wind / 年报
- 平台数据：阿里指数（如可得）、京东/天猫品类榜、抖音电商、小红书
- 跨境：海关 HS 数据、跨境电商综试区公开信息

### 中东
- 沙特：GASTAT、SASO / SABER、SFDA（食品/药品/化妆品/器械）
- 阿联酋：FCSC、MoIAT（ESMA）、MOHAP、GCC 标准
- 埃及：CAPMAS、EDA
- 以色列/土耳其（广义 MENA）：TÜİK、TİTÇK
- 零售：Amazon.ae / Amazon.sa、noon、Carrefour、Trendyol、Hepsiburada

### 东南亚
- 印尼：BPS、BPOM、Kemenperin、SNI；Tokopedia / Shopee / TikTok Shop ID
- 泰国：NSO Thailand、Thai FDA、TISI；Shopee TH / TikTok Shop TH / Lazada
- 越南：GSO、MOH / DAV、MoIT；Shopee VN / TikTok Shop VN
- 马来西亚：DOSM、NPRA、KKM；Shopee MY / TikTok Shop MY
- 菲律宾：PSA、FDA Philippines；新加坡：SingStat、HSA

### 拉美
- 巴西：IBGE、ANVISA、INMETRO；Mercado Libre、Amazon.com.br
- 墨西哥：INEGI、COFEPRIS；阿根廷：INDEC、ANMAT；哥伦比亚：DANE、INVIMA；智利：INE、ISP
- 支付/渠道：Mercado Pago、OXXO、赊销习惯（COT）

### 印度
- 统计：MoSPI、RBI
- 监管：CDSCO（药品/器械）、FSSAI（食品）、BIS、Legal Metrology、DPIIT（FDI）
- 平台：Amazon.in、Flipkart、Myntra、Nykaa、Blinkit/Zepto

### 非洲
- 尼日利亚：NBS、NAFDAC；肯尼亚：KNBS、KEBS / PPB；南非：Statistics SA、SAHPRA / NRCS
- 平台：Jumia、Takealot、Konga；支付：M-Pesa

---

## 3. 合规一票否决核查清单（G4 用）

**检查方法**：先搜 `[country] [category] import requirements regulation [year]` + 本地语言；再找官方监管机构页面；拿不准就写"需当地律师/代理确认"。

| 区域 | 常见需核实事项（以官方最新为准） |
|---|---|
| 美国 | FDA 分类与注册（食品/药品/化妆品/器械）；CPSC 儿童用品；FTC 广告宣称；标签（英文、成分、原产地）；关税与 301 关税 |
| 欧盟 / 英国 | CE / UKCA；REACH；化妆品 CPNP / 安全评估报告（CPSR）/ 责任人；GPSR；EPR 注册；食品接触材料；标签语言；UKCA / UK 注册 |
| 中东 | 沙特 SASO / SABER 认证 + SFDA 注册；阿联酋 MoIAT 合格评定；HALAL 认证（食品/化妆品/接触用品）；阿拉伯语标签；GCC 符合性标志 |
| 东南亚 | 印尼 BPOM 注册 + SNI；马来 NPRA / KKM 注册；泰国 FDA 注册 + TISI；越南产品备案；标签语言；进口商/本地持证人 |
| 拉美 | 巴西 ANVISA 注册 + INMETRO；墨西哥 COFEPRIS + NOM；哥伦比亚 INVIMA；阿根廷 ANMAT；智利 ISP；西语标签；本地进口商 |
| 印度 | BIS（部分产品强制认证）、CDSCO、FSSAI、Legal Metrology 标签；FDI 路径（自动路径 vs 政府审批）；GST |
| 非洲 | 尼日利亚 NAFDAC 注册；肯尼亚 KEBS 标准标志 / PPB（药品/化妆品）；南非 SAHPRA / NRCS；埃及 EDA |
| 通用 | 关税（HS 编码 + 税率 + 增值税）、原产地规则、反倾销、制裁/出口管制、外汇管制、本地成分要求、平台规则（佣金/禁售/资质） |

**每项记录格式**：
`要求 | 监管机构 | 是否需要本地主体/代理 | 周期 | 费用 | 我方是否满足 | 官方链接 | 核查日期`

---

## 4. 平台矩阵（渠道数据去哪看）

| 市场 | 电商平台 | 内容/社媒 | 搜索 |
|---|---|---|---|
| 美国 | Amazon、Walmart、Target、TikTok Shop US、Shopify DTC | TikTok、Instagram、YouTube、Reddit、X | Google |
| 欧盟/英国 | Amazon、Otto、Zalando、Bol.com、Shopify | Instagram、TikTok、YouTube | Google |
| 中东 | Amazon.sa/ae、noon、Carrefour、Trendyol | Snapchat、TikTok、Instagram、WhatsApp | Google、eWOM 论坛 |
| 东南亚 | Shopee、Lazada、TikTok Shop、Tokopedia | TikTok、Instagram、Facebook、LINE | Google、平台站内搜索 |
| 拉美 | Mercado Libre、Amazon.com.br、Magazine Luiza、Americanas、Falabella | TikTok、Instagram、Facebook、WhatsApp | Google、Mercado Libre 站内 |
| 印度 | Amazon.in、Flipkart、Myntra、Nykaa、Quick Commerce | Instagram、YouTube、WhatsApp、ShareChat | Google、平台站内 |
| 非洲 | Jumia、Takealot、Konga、KILIMALL | WhatsApp、Instagram、TikTok、Facebook | Google |
| 中国 | 天猫、京东、拼多多、抖音电商、小红书 | 小红书、抖音、B站、微博 | 百度、小红书站内 |

> 表中"平台名"会变、会开/关站点：**用前先在搜索里确认该平台在该市场是否仍运营**。

---

## 5. 检索式模板（按 Gate）

**通用**：把 `[品类]` 换成英文品类词 + 本地语言品类词，各跑一轮。

### G1 规模与增速
```
"[品类] market size [country] [year]"
"[品类] market size [country] 2020 2025 CAGR"
"[品类] industry revenue [country]"
"[品类] 市场规模 [国家] [年份]"
"[品类 本地语言]市场规模 [国家]"
"[品类] import HS code [country] [year]"  → 用 ITC Trade Map / Comtrade 查 HS 编码
"[品类] household penetration [country]"
"[品类] 渗透率 [国家]"
site:statista.com "[品类]" "[country]"
```

### G2 支付意愿 / 获客
```
"[品类] price [country]"   → 看平台价格带
"[品类] best seller [platform]" / "畅销 [品类]" / "ranking [品类] [market]"
"[品类] 客单价" / "average order value [品类] [country]"
"[品类] CAC" / "customer acquisition cost [品类]"
"[品类] 退货率" / "[品类] return rate"
```

### G3 竞争
```
"[品类] brands [country]" / "[品类] top brands ranking"
"[品类] 品牌排名" / "best [品类] [country]"
"[品类] startup [country] funding" / "[品类] 新品牌 融资"
"[品类] 破产 退出 失败" / "[品类] brand shut down"
"[品类] 市场份额 头部"
```

### G4 合规
```
"[country] [category] import regulation [year]"
"[country] [category] registration requirement"
"[country] [category] label requirement"
"site:[regulator domain] [category]"
"[country] foreign ownership [industry]" / "[country] local content requirement"
```

### G5 成本
```
"[品类] 代工 报价" / "[品类] OEM manufacturer MOQ"
"[品类] 认证 费用 周期"
"warehouse rent [city]" / "ecommerce platform commission [country]"
```

---

## 6. 社媒/口碑数据（只作需求信号，不作规模）

| 目的 | 渠道 | 工具 |
|---|---|---|
| 真实痛点、差评、替代方案 | Reddit、X、TikTok 评论、YouTube 评论 | `rdt search`、`twitter search`、ScrapeCreators comments endpoints |
| 中文市场洞察 | 小红书、抖音、微博、B 站 | `xhs search`、Agent-Reach references/social.md |
| 竞品在投广告 / 素材 | Meta Ad Library、Google Ads、LinkedIn Ads | ScrapeCreators `/v1/facebook/adLibrary/...`、`/v1/google/company/ads`、`/v1/linkedin/ads/search` |
| 社媒内容强弱 | 各平台账号帖文与互动 | ScrapeCreators profile/posts endpoints |

**常见 ScrapeCreators 端点（示例；参数以 `scrapecreators-api` skill 为准）**

```bash
# 平台资料 / 帖文
/v1/tiktok/profile            /v3/tiktok/profile/videos
/v1/instagram/profile        /v2/instagram/user/posts
/v1/youtube/channel          /v1/youtube/channel/videos
/v1/twitter/profile          /v1/twitter/user-tweets
/v1/reddit/subreddit/details

# 评论
/v1/tiktok/video/comments    /v1/youtube/video/comments
/v2/instagram/post/comments  /v1/reddit/post/comments

# 广告库
/v1/facebook/adLibrary/search/ads    /v1/facebook/adLibrary/company/ads
/v1/facebook/adLibrary/ad/transcript
/v1/google/adLibrary/advertisers/search  /v1/google/company/ads
/v1/linkedin/ads/search

# 调用方式
curl -s "https://api.scrapecreators.com/v1/..." -H "x-api-key: $SCRAPECREATORS_API_KEY"
```

---

## 7. 数据记录模板（raw-notes.md 里每条这样记）

```
[数据点] 印尼婴儿纸尿裤市场 2024 年零售额 ~ US$1.2B
[来源] Euromonitor, "Baby Care in Indonesia", 2025-03, https://...
[口径] retail value, incl. offline, 不含跨境
[标签] [确认]    [置信] 中（仅一类来源，未找到官方统计）
[用于] G1
```

---

## 8. 提示

- 每个市场的官方统计更新有滞后（常见 1–2 年）：标明年份，不假装是最新。
- 汇率：用报告期平均汇率或最新汇率并标明；跨年对比用不变价。
- 找不到数据是正常结果：写 `[数据缺口]` + "已检索：关键词 × 3、来源 × 2、语言 × 2"。
- 任何"咨询报告说 TAM 是 X" → 回查它的假设（渗透率、单价、人口），把假设拿出来自己算一遍。

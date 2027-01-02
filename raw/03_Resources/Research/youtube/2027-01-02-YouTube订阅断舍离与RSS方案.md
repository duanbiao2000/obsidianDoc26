---
type: reference
status: active
created: 2027-01-02
updated: 2027-01-02
tags: [youtube, pkm, rss, curation, handheld, ielts, ai]
source: "https://www.youtube.com/feed/channels"
---

# YouTube 订阅断舍离、细分深挖与 RSS 精简方案

> 基于 2027-01-02 从 `https://www.youtube.com/feed/channels` 只读提取的全部 **423** 个订阅频道整理。  
> 策略：**先备份，再分层清理**；对**掌机/复古游戏**板块按要求全量保留作为后续扩充底盘；核心高频内容收口到 **RSS**，减少被推荐流打断。

---

## 一、同人/同品牌多号去重表（直接合并清理）

| 创作者 / 品牌 | 保留主号 | 建议取关的副号 / 切片号 | 原因 |
| --- | --- | --- | --- |
| The Cherno | `The Cherno` (`@TheCherno`) | `More Cherno` (`@MoreCherno`)、`Cherno Unplugged` (`@ChernoUnplugged`)、`Yan Chernikov` (`@yanchernikov9086`) | 同一个人开了 4 个号，保留主号即可 |
| James Scholz | `James Scholz` (`@JamesScholz`) | `james vinh scholz` (`@jamesvinhscholz`)、`jvscholz` (`@jvscholz`) | 3 个号内容高度重叠 |
| ThePrimeagen | `ThePrimeagen` (`@ThePrimeagen`) | `ThePrimeagenHighlights` (`@ThePrimeagenHighlights`) | 保留主号或只留切片二选一 |
| Kevin Powell | `Kevin Powell` (`@KevinPowell`) | `General Musings with Kevin Powell` (`@GeneralMusings`) | 保留 CSS/Web 主号即可 |
| The Ramsey Show | `The Ramsey Show Highlights` (`@TheRamseyShow`) | `The Ramsey Show` (`@TheRamseyShowEpisodes`) | 听精华切片比全集更省时间 |
| Cambridge English | `English with Cambridge` (`@cambridgeenglishtv`) | `Learn English with Cambridge` (`@LearnEnglishwithCambridge`) | 官方矩阵重复 |
| 日本語の森 | `日本語の森` (`@nihongonomori2013`) | `Nihongonomori` (`@nihongonomorienglish`) | 英文讲解版与主号重叠，按需留一个 |
| Clear English with Eric | `Clear English with Eric` (`@clear-english-with-eric`) | `Teacher Eric Reads the Internet` (`@teacherericreads`) | 同一位老师的双号 |
| フェルミ (Fermi) | `フェルミ漫画大学` (`@ferumi`) | `フェルミ研究所` (`@fermi_lab`) | 同品牌内容高度相似 |

---

## 二、断舍离分层清单

### A. 核心保留（Core，约 60 个）

#### 1. 英语学习与雅思（8 个主力，其余见 Prune/Watch）
- `Luke's English Podcast` (`@LukesEnglishPodcast`) — 长播客标杆，语料最扎实
- `Listening Time` (`@listeningtimepodcast`) — 可理解输入（自然语速）
- `Rachel's English` (`@rachelsenglish`) — 美音发音与连读底层规则
- `AccurateEnglish` (`@AccurateEnglish`) — 职场与自然表达纠正
- `Crack IELTS with Rob` (`@CrackIELTSwithRob`) — 雅思专项（直接对接 [[raw/01_Projects/IELTS-Prep]]）
- `The IELTS Listening Test` (`@TheIELTSListeningTest`) — 备考刷题工具型（考完可退）
- `Easy Languages` (`@easylanguages`) — 真实街头语境
- `Write to the Top` (`@WritetotheTop`) — 写作表达提升

#### 2. 日语与多语种方法论（4 个）
- `日本語の森` (`@nihongonomori2013`) — 系统日语语法
- `Japanese Ammo with Misa` (`@JapaneseAmmowithMisa`) — 细颗粒度讲解
- `Game Gengo ゲーム言語` (`@GameGengo`) — 游戏学日语，兼顾兴趣
- `Alexander Arguelles` (`@ProfASAr`) — 多语种学习法源头

#### 3. AI / 大模型 / Agentic Coding（11 个，重“造轮子与底层”）
- `Andrej Karpathy` (`@AndrejKarpathy`) — 顶层第一性原理
- `AI Engineer` (`@aiDotEngineer`) — 一线工程师大会高质量分享
- `Hugging Face` (`@HuggingFace`) — 开源生态一手动态
- `Claude` (`@claude`) — 官方工作流与更新
- `Zachary Huang` (`@ZacharyLLM`) — LLM Agents Post-Training 一线视角
- `gdymind` (`@gdymind7021`) — LLM Infra / TPU 推理（中英双语）
- `No Hype AI` (`@NoHypeAI`) — 剑桥博士视角去泡沫解读
- `Ray Amjad` (`@RAmjad`) — 进阶 Agentic Coding
- `Matt Pocock` (`@mattpocockuk`) — 工程化 AI 使用（非纯粹 vibe coding）
- `Cole Medin` (`@ColeMedin`) — 实操 AI Agent 工作流
- `No place like localhost` (`@NoPlaceLikeLocalhost`) — 本地模型部署

#### 4. 软件工程 / Linux / CS 底层（10 个）
- `CS50` (`@cs50`) — 经典计算机科学基础
- `Missing Semester` (`@MissingSemester`) — 工程师必备工具链
- `Core Dumped` (`@CoreDumpped`) — CS 底层机制可视化
- `LaurieWired` (`@lauriewired`) — 逆向/底层硬核科普
- `ArjanCodes` (`@ArjanCodes`) — 软件架构与 Python 设计
- `NeetCode` (`@NeetCode`) — 算法与数据结构
- `The Cherno` (`@TheCherno`) — C++ 与引擎开发
- `Ben Dicken` (`@benjdicken`) — 数据库与分布式系统
- `SavvyNik` (`@SavvyNik`) — Linux 与系统折腾
- `No Boilerplate` (`@NoBoilerplate`) — 高密度技术短片

#### 5. 深度人文 / 经典名著 / 哲学 / 科普（10 个）
- `Dwarkesh Patel` (`@DwarkeshPatel`) — 深度研究型长访谈
- `Lex Fridman` (`@lexfridman`) — 跨领域长对话
- `The Economist` (`@TheEconomist`) — 全球政治经济视角
- `Domain of Science` (`@DomainofScience`) — 人类知识图谱
- `Great Books Explained` (`@greatbooksexplained371`) — 经典文学精讲
- `Theory & Philosophy` (`@TheoryPhilosophy`) — 哲学与理论拆解
- `Odysseas` (`@odysseas__`) — 文艺复兴式自我教育
- `Johnny Harris` (`@johnnyharris`) — 视觉化地缘与历史叙事
- `InGenius by Veritasium` (`@InGeniusOfficial`) — 创新与全球系统
- `TED-Ed` (`@TEDEd`) — 短篇高质量通识

#### 6. PKM / Obsidian / 学习方法 / 商业（7 个）
- `Justin Sung` (`@JustinSung`) — 高阶学习法与思维结构
- `Scott Young` (`@ScottHYoungVid`) — Ultralearning 作者
- `Cal Newport` (`@CalNewportMedia`) — 深度工作与数字极简
- `Tiago Forte` (`@TiagoForte`) — 第二大脑方法论
- `Zsolt's Visual PKM` (`@VisualPKM`) — 可视化知识管理（Obsidian）
- `Karlos Obsidian Tutorials` (`@TimeGardenObsidian`) — Obsidian 工作流
- `Founders Podcast` (`@founderspodcast1`) — 企业家传记精读

#### 7. 🎮 掌机与复古游戏专项（按要求全量保留，后续扩充底盘）
- `Mr Gameboy` (`@掌机堂`) — 中文掌机垂直频道
- `TechDweeb` (`@TechDweeb`) — 复古游戏与掌机核心
- `Digital Realm Archive` (`@DigitalRealmArchive`) — 游戏史与复古档案
- `Dash Star Games` (`@itsDashStar`) — 经典与新游重温
- `Halt and Catch Fire` (`@HaltandCatchFireDocumentaries`) — 德语游戏纪录片
- `Hey Nurd!` (`@heynurd`) — 科技、游戏与怀旧叙事
- `CANDLE Type 1a` (`@CandleType1a`) — 游戏内容
- `Joseph Bergen` (`@jbergen1`) — 咖啡 + 放松向游戏与科技
- `Think on Games` (`@ThinkOnGames`) — 游戏文化评论
- `domicreah` (`@domicreah`) — 游戏长视频论文
- `TinyToxicTofu` (`@DrToxicTofu`) — 游戏与社区视角
- `Kneecap Jake` (`@kneecapjake`) — 游戏与情感随笔

#### 8. 音乐与古典交响（3 个，呼应库内合奏交响笔记）
- `hr-Sinfonieorchester` (`@hrSinfonieorchester`) — 法兰克福广播交响乐团
- `Sony Classical` (`@sonyclassical`) — 古典音乐厂牌
- `Jacob Collier` (`@jacobcollier`) — 现代音乐与和声天花板

---

### B. 观察待定（Watch，建议保留 30 天看是否常点）

适合“不急着退，但也不放进 RSS”的兴趣/中腰部池：
- **旅行/沉浸式/生活**：`Travel For Phoebe`、`Dots on a Map`、`Allan Su`、`Lost in Shanghai`、`Firebox Stove`、`Let's Walk!`、`Tired Salaryman in Osaka`、`NHKWORLDJAPAN`、`CNA Insider`、`60 Minutes`、`BBC Earth`、`South China Morning Post`
- **美食烹饪**：`Food Wishes`、`Jamie Oliver`、`Chef JA Cooks`、`Wok&Fork`、`Japanese Cooking Ichie`、`Hao To Cook`、`My Midnight Japanese Recipes`
- **设计与视频创作**：`Ben Marriott`、`Juxtopposed`、`Satori Graphics`、`Will Paterson`、`Herman Huang`、`Deltahedra`
- **喜剧/休闲**：`Dropout`、`Taskmaster`、`WeTalkFootball`、`England`
- **AI/技术补充**：`Nate Herk`、`Jason Ku`、`Alex Finn`、`The AI Daily Brief`、`Y Combinator`、`GitHub`、`Visual Studio Code`、`ForrestKnight`、`Better Stack`、`typecraft`、`mCoding`、`Word-Smith`、`Santi Younger`、`老周横眉`
- **日语与阅读补充**：`三本塾 -Sambon Juku-`、`あかね的日本語教室`、`WAKU WAKU JAPANESE`、`山田五郎 オトナの教養講座`、`世界をわかりやすく – Kurzgesagt`、`Crizzybooks`、`phil got books`、`* e m m i e *`、`EJ Borg`、`Great Books Prof`、`Duncan Clarke`

---

### C. 建议取关（Prune）

1. **所有第一节列出的重复副号 / 切片号**（共 12 个）。
2. **极小体量 / 无简介 / 疑似停更或误点（< 500 订阅或 N/A）**：
   - `Toaztrr` (38)、`Oli Podcast` (40)、`PaulMusic` (61)、`FocusForge AI` (62)、`The IELTS Grader` (68)、`Not Just Pushing Pixels` (72)、`BetterClaw` (180)、`WowITNews` (194)、`Marcin Jasiukowicz` (197)、`Convos Dot Dev` (234)、`Digital Saucepan` (377)、`Emily’s Quiet Travel` (439)、`Mimi Yu` (443)。
3. **高度同质化的英语播客/口语切片**（留上面 Core 的 8 个足够覆盖听力/发音/雅思/写作）：
   - 如 `CTM English Podcast`、`Suh English`、`English with Ralph`、`English Mindset Academy`、`Cloud English`、`30-minute everyday`、`Riventel English`、`Fluency English`、`Simple Spoken English`、`Catch That Clip`、`The British English Podcast`、`Learn American English: The Podcast`、`V2X-English Learning Academy`、`Daily American English`、`i-Speak English`、`Improved English With Jay`、`Emily US English`、`Advanced learners Studio`、`Mastering English Communication`、`English Speaking Bestie`、`LEP - Learn English Podcast`、`Elephant English Podcasts` 等约 40–50 个。
4. **低信噪比 AI 快讯 / 泛成功学 / 重复工具教程**：
   - 泛 AI 资讯搬运与同质化工具教学（如 `WorldofAI`、`The 10x Stack`、`AI LABS`、`Kacper Rutkiewicz`、`Ash Automates`、`FocusForge AI` 等）。
   - 与自己当前阶段无关的频道（如 `DSE Celestial`、`ToyFactory`、`Crimson Education`、`The IO PREP`、`Living Simply Australia` 等）。

---

## 三、最值得深挖的 4 个细分板块

1. **AI 工程与 Agentic Coding（从“工具尝鲜”转向“系统工程”）**
   - **现状问题**：你同时订了 Karpathy 和一堆“每日 AI 工具”快讯，后者会不断制造 FOMO。
   - **深挖主线**：聚焦 `模型原理/训练`（`Andrej Karpathy`、`Zachary Huang`）+ `推理/本地部署`（`gdymind`、`No place like localhost`）+ `工程化 Agentic 工作流`（`Matt Pocock`、`Ray Amjad`、`AI Engineer`）。
   - **可补方向**：RAG/Eval 评测工程、MCP/Agent 架构复盘、开源推理框架实测。

2. **IELTS 与高阶自然英语输出（打通“输入 → 复述/纠错”闭环）**
   - **现状问题**：英语频道过多导致“挑视频花时间、真正开口时间少”。
   - **深挖主线**：严格按功能留 4 个槽位——**考试规则**（`Crack IELTS with Rob`）、**语音纠正**（`Rachel's English` / `AccurateEnglish`）、**自然听力输入**（`Luke's English Podcast` / `Listening Time`）、**写作逻辑**（`Write to the Top`）。
   - **可补方向**：结合你库里的口语错题本与 Shadowing 流程，每个频道只固定跟 1 个系列。

3. **古典名著 / 哲学 / 慢知识（对抗碎片化，沉淀进 `30_WIKI`）**
   - **现状问题**：这是你订阅里审美和含金量最高的隐形资产，但容易被高频科技视频挤掉。
   - **深挖主线**：`Dwarkesh Patel` + `Great Books Explained` + `Theory & Philosophy` + `Odysseas`。
   - **可补方向**：每次只精听/精看 1 期，用一句话主张提炼进 Vault，而不是追更。

4. **掌机与复古游戏（你的预留扩充板块）**
   - **现有种子**：`Mr Gameboy`（中文掌机）+ `TechDweeb`（复古掌机/模拟器）+ `Digital Realm Archive`（游戏史）。
   - **后续扩充建议三条子线**：
     - **开源掌机与硬件评测**（关注 Linux/Android 开源掌机、屏幕/摇杆/续航对比）
     - **固件与模拟器调优**（RetroArch、OnionOS/muOS/ES-DE、Shader 复古滤镜）
     - **游戏史与设计剖析**（纪录片、关卡设计、老游戏冷知识）

---

## 四、核心频道 RSS / OPML 精简方案

> **重要技术限制**：YouTube 官方 RSS 格式为 `https://www.youtube.com/feeds/videos.xml?channel_id=UC...`，**只认 `channel_id`（`UC` 开头），不认 `@handle`**。  
> 因此生成可直接导入 Folo / NetNewsWire / FreshRSS / Inoreader 的真实 OPML 时，推荐直接用 **Google Takeout 导出的 `subscriptions.csv`**（里面自带精确的 `Channel Id`）。

### 建议接入 RSS 的 4 个文件夹（精选 30 个）

- **01-英语与雅思**：`Luke's English Podcast`、`Listening Time`、`Rachel's English`、`Crack IELTS with Rob`、`Write to the Top`
- **02-AI与工程**：`Andrej Karpathy`、`AI Engineer`、`Hugging Face`、`Zachary Huang`、`gdymind`、`No Hype AI`、`Ray Amjad`、`Matt Pocock`、`No place like localhost`、`Core Dumped`、`LaurieWired`、`ArjanCodes`、`No Boilerplate`
- **03-深度人文与PKM**：`Dwarkesh Patel`、`The Economist`、`Domain of Science`、`Great Books Explained`、`Theory & Philosophy`、`Justin Sung`、`Cal Newport`、`Zsolt's Visual PKM`、`Karlos Obsidian Tutorials`
- **04-掌机与音乐**：`Mr Gameboy`、`TechDweeb`、`Digital Realm Archive`、`hr-Sinfonieorchester`

### 一键从 `subscriptions.csv` 生成 OPML 的 Python 脚本

```python
import csv
import xml.etree.ElementTree as ET

# 把你想放进 RSS 的频道标题关键词放这里（匹配 Takeout 的 Channel Title）
CORE_FOLDERS = {
    "01-英语与雅思": [
        "Luke's English Podcast", "Listening Time", "Rachel's English",
        "Crack IELTS with Rob", "Write to the Top",
    ],
    "02-AI与工程": [
        "Andrej Karpathy", "AI Engineer", "Hugging Face", "Zachary Huang",
        "gdymind", "No Hype AI", "Ray Amjad", "Matt Pocock",
        "No place like localhost", "Core Dumped", "LaurieWired",
        "ArjanCodes", "No Boilerplate",
    ],
    "03-深度人文与PKM": [
        "Dwarkesh Patel", "The Economist", "Domain of Science",
        "Great Books Explained", "Theory & Philosophy", "Justin Sung",
        "Cal Newport", "Zsolt's Visual Personal Knowledge Management",
        "Karlos Obsidian Tutorials",
    ],
    "04-掌机与音乐": [
        "Mr Gameboy", "TechDweeb", "Digital Realm Archive", "hr-Sinfonieorchester",
    ],
}

def main(csv_path="subscriptions.csv", out_path="youtube-core.opml"):
    # 读取 Takeout 的 subscriptions.csv (Channel Id, Channel Url, Channel Title)
    title_to_id = {}
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            title_to_id[row["Channel Title"].strip().lower()] = (
                row["Channel Title"].strip(), row["Channel Id"].strip()
            )

    opml = ET.Element("opml", version="2.0")
    head = ET.SubElement(opml, "head")
    ET.SubElement(head, "title").text = "YouTube Core Subscriptions"
    body = ET.SubElement(opml, "body")

    for folder, names in CORE_FOLDERS.items():
        grp = ET.SubElement(body, "outline", text=folder, title=folder)
        for name in names:
            hit = title_to_id.get(name.lower())
            if not hit:
                print(f"[MISS] {name}")
                continue
            real_title, cid = hit
            ET.SubElement(
                grp, "outline",
                type="rss",
                text=real_title,
                title=real_title,
                xmlUrl=f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",
                htmlUrl=f"https://www.youtube.com/channel/{cid}",
            )

    ET.ElementTree(opml).write(out_path, encoding="utf-8", xml_declaration=True)
    print(f"Done -> {out_path}")

if __name__ == "__main__":
    main()
```

---

## 五、自动批量清理与备份/恢复添加的方法

### 第 0 步：必须先做的全量备份（时光机）
1. 打开 **Google Takeout**（`takeout.google.com`）。
2. 取消全选，只勾选 **YouTube and YouTube Music** → 点击 “All YouTube data included” → 只保留 **subscriptions**。
3. 导出下载解压，拿到 **`subscriptions.csv`**（包含每个频道的 `Channel Id`、`Channel Url`、`Channel Title`）。
4. 把这份 CSV 加密/妥善保存（它是你所有 423 个订阅的完整快照，任何时候都能恢复）。

---

### 方案 1（零风险、最推荐）：新建“品牌账号（Brand Account）”做精简号
如果你不想真的把 423 个旧订阅删掉：
1. 在 YouTube 右上角头像 → Settings → Add or manage your channel(s) → **Create a new channel**。
2. 原账号 423 个订阅**原封不动留作备份仓库**。
3. 用下面的 **YouTube Data API** 脚本读取精简后的 CSV，只往新频道里批量 `insert` 60 个核心订阅（60 × 50 = 3,000 units，**一天内一次性搞定**）。
4. 随时可以在右上角一键切换新/旧频道，**彻底零误删风险**。

---

### 方案 2（官方 API 批量清理 & 恢复）：YouTube Data API v3

- **配额硬限制（官方规则）**：Google Cloud 项目默认每天 **10,000 units**；`subscriptions.insert`（添加）和 `subscriptions.delete`（取关）各耗 **50 units/次** → **每天最多约 200 次订阅/取关操作**。423 删到 60（约 360 次操作）需要分 **2 天** 执行。
- **使用步骤**：
  1. 在 Google Cloud Console 新建项目，启用 **YouTube Data API v3**。
  2. 创建 **OAuth 2.0 桌面应用凭据**，下载 `client_secret.json`（**注意：不要放进 Obsidian Git 公开仓库！**）。
  3. 安装依赖：`pip install google-api-python-client google-auth-oauthlib`。
  4. **核心逻辑**（务必先 `DRY_RUN = True` 跑一遍核对名单）：
     - **批量导出当前映射**：调用 `youtube.subscriptions().list(part="snippet", mine=True, maxResults=50)` 拿到每个频道的 `subscriptionId` 与 `channelId`。
     - **批量取关**：对不在保留白名单内的 `subscriptionId` 调用 `youtube.subscriptions().delete(id=sub_id)`。
     - **批量恢复添加**：读取备份的 `subscriptions.csv`，对想恢复的 `channelId` 调用：
       ```python
       youtube.subscriptions().insert(
           part="snippet",
           body={"snippet": {"resourceId": {"kind": "youtube#channel", "channelId": cid}}}
       ).execute()
       ```

---

### 方案 3（免 API 配置，半自动）：浏览器 DevTools Console

适合一次性清理几十个指定频道（在 `https://www.youtube.com/feed/channels` 页面打开 F12 → Console）：
- **安全原则**：
  1. **绝不要**用网上的“无差别一键全退订”脚本（容易误删掌机等保留频道）。
  2. 一定要用 **“明确目标名单 + `dryRun` 预览 + 2～4 秒随机延迟”**，避免触发 YouTube 频控风控。
  3. 操作前必须已有 `subscriptions.csv` 备份。

```js
// 示例：只打印或取关「指定名单」内的频道（安全模式默认 dryRun = true）
const TARGET_NAMES = [
  "More Cherno",
  "Cherno Unplugged",
  "Yan Chernikov",
  "james vinh scholz",
  "jvscholz",
  "ThePrimeagenHighlights",
  "General Musings with Kevin Powell",
  "The Ramsey Show",
  "Learn English with Cambridge",
  "Nihongonomori",
  "Teacher Eric Reads the Internet",
  "フェルミ研究所",
  "Toaztrr",
  "Oli Podcast",
  "PaulMusic",
  "FocusForge AI",
  "The IELTS Grader",
  "Not Just Pushing Pixels",
  "BetterClaw",
  "WowITNews",
  "Marcin Jasiukowicz",
  "Convos Dot Dev",
  "Digital Saucepan",
  "Emily’s Quiet Travel",
  "Mimi Yu",
];

const DRY_RUN = true; // 确认 console 打印的名单无误后，再改为 false

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
(async () => {
  const rows = [...document.querySelectorAll("ytd-channel-renderer")];
  for (const row of rows) {
    const title = row.querySelector("#channel-title #text, #text.ytd-channel-name")?.textContent?.trim();
    if (!title || !TARGET_NAMES.includes(title)) continue;
    const btn = row.querySelector("ytd-subscribe-button-renderer button");
    if (!btn) continue;
    if (DRY_RUN) {
      console.log("[DRY RUN] Will unsubscribe:", title);
    } else {
      console.log("Unsubscribing:", title);
      btn.click();
      await sleep(700);
      const confirm = document.querySelector("yt-confirm-dialog-renderer #confirm-button button");
      if (confirm) confirm.click();
      await sleep(2200 + Math.random() * 1500);
    }
  }
  console.log("Finished.");
})();
```

> **提示**：YouTube 前端 DOM 选择器偶尔改版，运行前务必先保持 `DRY_RUN = true` 检查 console 是否准确命中目标频道。

---

## 关联文件
- [[Youtbe频道转Rss链接]]
- [[2026-09-02-合奏交响搜索关键词]]

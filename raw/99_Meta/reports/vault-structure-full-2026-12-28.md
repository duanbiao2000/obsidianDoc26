# 仓库目录：结构报告

- 生成：2026-12-28
- 脚本：`gen_vault_tree.py`（只读，可重复运行）
- 范围：Vault 根目录；排除 `.git`、`.obsidian` 及 agent/工具状态目录（`.claude*`、`.agents`、`.opencode`、`.omo`、`.sisyphus`、`.agent-state`、`.copilot`）；.trash 单列附录
- 内容文件：**2262** 个（含 `.md`、附件、脚本、zip 等）
- 概览深度：4（root=0），该深度目录下的直接文件均列出
- 排序：目录在前、文件在后，各组按名称不区分大小写排序
- 格式：`├──` / `└──`；目录后 `[N files]` 为该目录及其子目录的文件总数

## 0. 给审批模型的提示（可整段粘贴）

请审查这份仓库结构：(1) 是否存在职责重叠/重复层级；(2) 哪些目录应合并、拆分或改名；(3) 哪些文件看起来是失效/空文件/临时文件；(4) 命名是否一致；(5) 提出按优先级排序的修改建议（每条注明路径与理由）。请先给结论（可按现状使用 / 需小修改 / 需重构），再给建议。

---

## 1. 结构概览（目录深度 4；直接文件均列出）

```text
├── 01_Inbox/  [48 files]
│   ├── 朱墨/  [6 files]
│   │   ├── 2026-09-02-意义建构的三维心智模型：符号学、语义学与语用学.md
│   │   ├── ai-writing-prompt.md
│   │   ├── SKILL-oil-tone.md
│   │   ├── 国乒成长系统研究与认知升级笔记-朱墨.md
│   │   ├── 国乒成长系统认知升级：25核心理论双语韵律口诀.md
│   │   └── 当体育成为学校的名片.md
│   ├── 2026-08-27-通用型12核心问题.md
│   ├── 2026-08-29-AP English与IELTS比较.md
│   ├── 2026-09-02-合奏交响搜索关键词.md
│   ├── 2026-09-02-哲学史前置基础.md
│   ├── 2026-09-02-当代的塞壬之歌.md
│   ├── 2026-09-03-ASD-STE100 对写作和口语的主要好处（按优先级）.md
│   ├── 2026-09-03-理工科的哲学起步：90 个必须先弄懂的概念.md
│   ├── 2026-09-13-何谓史诗.md
│   ├── 2026-09-13-日记.md
│   ├── 2026-09-14-Vim中必要的记忆.md
│   ├── 2026-09-14-口语构词.md
│   ├── 2026-09-15-elegant的核心感觉.md
│   ├── 2026-09-15-复杂性隔离.md
│   ├── 2026-09-15-故障笔记.md
│   ├── 2026-09-15-故障笔记评审.md
│   ├── 2026-09-16-去AI味.md
│   ├── 2026-09-16-日记与写作中的逐层下探.md
│   ├── 2026-11-04-Ai学习过程中的隐形曲线.md
│   ├── 2026-11-04-人人都能快速建造的时代如何脱颖而出.md
│   ├── 2026-11-04-沟通是分水岭.md
│   ├── 2026-11-04.md
│   ├── _Index_of_01_Inbox.md
│   ├── code review.md
│   ├── Github Live Trending.md
│   ├── How to read a book 1.md
│   ├── How to read a book.md
│   ├── Intellectual history 思想史.md
│   ├── Sales_New_Hire_Handbook_EN_Complete_V1.md
│   ├── SP优质范文 1.md
│   ├── SP优质范文.md
│   ├── The Economist 精读提示词.md
│   ├── 元小说.md
│   ├── 卡片式.md
│   ├── 合集命名与内容流转规范.md
│   ├── 复合词和固定搭配.md
│   ├── 外贸行业前景分析.md
│   ├── 我在X时犯过的7个愚蠢错误.md
│   ├── 手抄三篇对话 1.md
│   ├── 手抄三篇对话.md
│   ├── 株洲科能外贸销售准备.md
│   ├── 短交传训练材料.md
│   └── 通用型12核心问题AI示范.md
├── copilot/  [310 files]
│   ├── copilot-conversations/  [36 files]
│   │   ├── 20260614_112358_IELTS_Speaking_Note_Optimization.md
│   │   ├── 20260614_121701_```json___title_提示词设计评估与迭代建议,_summary_用户希望对其.md
│   │   ├── 20260617_151556_Failed_Quiz_Generation.md
│   │   ├── 20260618_130309_Convert_the_following_Obsidian_Markdown_note_into_a_single_Open.md
│   │   ├── 20260619_095423_A-level_Note_Metadata_Generation.md
│   │   ├── 20260624_133440_Cognitive_Seed_Phrases_in_Knowledge.md
│   │   ├── 20260626_151231_记忆、行动与沟通价值.md
│   │   ├── 20260626_175657_钢铸论点应用与好处.md
│   │   ├── 20260629_231732_Sparring_and_Peer_Feedback.md
│   │   ├── 20260630_113005_Bilingual_Wiki_Concept_Teaching.md
│   │   ├── 20260702_125838_50音图练习教材.md
│   │   ├── 20260708_102815_Graduate_Shorthand_Lecture_Notes.md
│   │   ├── 20260708_155718_Connected_Emotion_Note.md
│   │   ├── 20260708_163433_Systematization_Wiki_Concept_Note.md
│   │   ├── 20260708_165502___title_北美研究生论文风格建议,_summary_用户希望根据现有笔记.md
│   │   ├── 20260708_181745_英文口语训练朗读稿.md
│   │   ├── 20260709_004449_笔记优化：精炼与深度.md
│   │   ├── 20260709_165325_低成本品味提升指南.md
│   │   ├── 20260710_131755_Bibliography构词解释.md
│   │   ├── 20260711_135156_信息素养.md
│   │   ├── 20260713_103628_意象概念解析与主题关联.md
│   │   ├── 20260715_162256_代码笔记标注规范.md
│   │   ├── 20260719_234540_Optimizing_Workflows_with_Claude.md
│   │   ├── 20260721_122344_笔记提示词创作.md
│   │   ├── 20260724_190238_西方经典名著核心解读.md
│   │   ├── 20260725_204715_语篇分析Wiki概念笔记.md
│   │   ├── 20260728_140624_高价值快捷调用.md
│   │   ├── 20260728_145548_API_Quota_Exceeded_Error.md
│   │   ├── 20260728_153247_```json___title_了解个人现状,_summary_用户希望将其个人助理了解.md
│   │   ├── 20260729_151045_询问当前模型.md
│   │   ├── 20260730_202114_Status_Update_and_Reusable_Expressions.md
│   │   ├── 20260731_154330_Persona擅长与不足分析.md
│   │   ├── 20260806_202432_Common_Mispronounced_Words_for_Foreigners.md
│   │   ├── 20260826_220949_Clearer_Direct_Version_Request.md
│   │   ├── agent__20260827_001536_最近半个月的笔记进行总结性回顾._给出下一步的指导意.md
│   │   └── agent__20260827_115121_第_1_步_·_单元_2_Part_2_复述（Bilibili_创作者题）.md
│   ├── copilot-custom-prompts/  [230 files]
│   │   ├── Data-Analysis/  [3 files]
│   │   │   ├── DA-manictime今日活动日志分析.md
│   │   │   ├── DA-NPL语义分析.md
│   │   │   └── DA-对文件夹进行语义分析.md
│   │   ├── Knowledge/  [39 files]
│   │   │   ├── KM-10%核心要素识别.md
│   │   │   ├── KM-200字卡片笔记.md
│   │   │   ├── KM-4D笔记重构助手.md
│   │   │   ├── KM-Canvas笔记生成器.md
│   │   │   ├── KM-For-High-IQ-one-screen-summary.md
│   │   │   ├── KM-TL;DR-summary.md
│   │   │   ├── KM-Zettelkasten卡片生成器.md
│   │   │   ├── KM-Zettelkasten洞见笔记.md
│   │   │   ├── KM-Zettelkasten英文卡片生成器.md
│   │   │   ├── KM-万能笔记重构引擎.md
│   │   │   ├── KM-专业笔记优化助手.md
│   │   │   ├── KM-作者认知与方法论审阅者.md
│   │   │   ├── KM-全能知识精炼大师.md
│   │   │   ├── KM-关键概念提取与应用路径分析.md
│   │   │   ├── KM-可复用的知识单元风格改写.md
│   │   │   ├── KM-大纲格式结构化笔记.md
│   │   │   ├── KM-学术情报分析师.md
│   │   │   ├── KM-心智模型原子笔记.md
│   │   │   ├── KM-快速内容价值评估.md
│   │   │   ├── KM-思维导图大纲.md
│   │   │   ├── KM-深度研读与学术分析助手.md
│   │   │   ├── KM-独立理解重构.md
│   │   │   ├── KM-知识产品设计师.md
│   │   │   ├── KM-知识图谱构建分析师.md
│   │   │   ├── KM-知识探索蓝图生成器.md
│   │   │   ├── KM-知识爆破手.md
│   │   │   ├── KM-知识解构.md
│   │   │   ├── KM-笔记反向工程分析师.md
│   │   │   ├── KM-笔记核心要点速览.md
│   │   │   ├── KM-笔记模块化正交设计原则.md
│   │   │   ├── KM-笔记结构化处理器.md
│   │   │   ├── KM-笔记降熵重构.md
│   │   │   ├── KM-语义建模与知识工程专家.md
│   │   │   ├── KM-费曼与第一性原理笔记精简.md
│   │   │   ├── KM-资深文本挖掘与知识管理专家.md
│   │   │   ├── KM-跨学科审核校对.md
│   │   │   ├── KM-长青笔记重构器.md
│   │   │   ├── KM-高效学习卡片生成器.md
│   │   │   └── KM-高级学术研究与分析系统.md
│   │   ├── Learning/  [13 files]
│   │   │   ├── LR-Anki闪卡生成器和知识萃取专家_Flashcards插件版.md
│   │   │   ├── LR-FQA反复提问选择题.md
│   │   │   ├── LR-FQA反复提问间隔复习版.md
│   │   │   ├── LR-Obsidian2Anki题目生成.md
│   │   │   ├── LR-个体发展刻意练习理论.md
│   │   │   ├── LR-南科大每日三技能点.md
│   │   │   ├── LR-如何有效地学习和传授知识.md
│   │   │   ├── LR-案例驱动学习系统.md
│   │   │   ├── LR-深度复盘私人教练.md
│   │   │   ├── LR-科学记忆阅读法助手.md
│   │   │   ├── LR-记忆增强专家.md
│   │   │   ├── LR-记忆测验选择与论述.md
│   │   │   └── LR-费曼学习法教学专家.md
│   │   ├── Meta/  [6 files]
│   │   │   ├── META-Cheat-Sheet.md
│   │   │   ├── META-CoT增强版系统提示词.md
│   │   │   ├── META-Master-Prompt逆向工程提示词生成器.md
│   │   │   ├── META-ReAct-AI执行代理.md
│   │   │   ├── META-多Agent自适应内容生成.md
│   │   │   └── META-提示词工程综合工具包.md
│   │   ├── MISC/  [6 files]
│   │   │   ├── MISC-Google-Calendar日历生成器.md
│   │   │   ├── MISC-Next-Step.md
│   │   │   ├── MISC-Notion-AI主要功能提示词合集.md
│   │   │   ├── MISC-PracticalExample.md
│   │   │   ├── MISC-TodoList.md
│   │   │   └── MISC-极简版.md
│   │   ├── Role-Play/  [28 files]
│   │   │   ├── RL-AI诤友.md
│   │   │   ├── RL-Brian-Kernighan-AI助手.md
│   │   │   ├── RL-C-level知识架构顾问.md
│   │   │   ├── RL-life-coach.md
│   │   │   ├── RL-Lisa知识渴望助理.md
│   │   │   ├── RL-OReilly传奇技术编辑.md
│   │   │   ├── RL-Role_CEO沉浸式模拟版.md
│   │   │   ├── RL-Role_心理医生.md
│   │   │   ├── RL-Role_网站设计顾问.md
│   │   │   ├── RL-Role_资深全栈架构师.md
│   │   │   ├── RL-Role_运动教练.md
│   │   │   ├── RL-Steve-Jobs-Storyteller.md
│   │   │   ├── RL-web-design-consultant.md
│   │   │   ├── RL-一页法则战略顾问.md
│   │   │   ├── RL-交互式探索者Lisa.md
│   │   │   ├── RL-可配置沟通助理.md
│   │   │   ├── RL-心理认知助手.md
│   │   │   ├── RL-狐狸博士教师型AI.md
│   │   │   ├── RL-独立开发者兼产品创意.md
│   │   │   ├── RL-知识架构师笔记深度重构与升华.md
│   │   │   ├── RL-知识架构顾问Fits-in核查.md
│   │   │   ├── RL-硅谷技术布道师.md
│   │   │   ├── RL-跨界策略顾问模式.md
│   │   │   ├── RL-领域专家.md
│   │   │   ├── RL-首席战略架构师.md
│   │   │   ├── RL-首席技术专家.md
│   │   │   ├── RL-首席智库专家.md
│   │   │   └── RL-香港DSE顶流补习名师.md
│   │   ├── Tech-Dev/  [18 files]
│   │   │   ├── TD-AI精英学院课程页面开发规范.md
│   │   │   ├── TD-Alias-系统基础设施栈.md
│   │   │   ├── TD-HTML页面生成与排版优化.md
│   │   │   ├── TD-LFSP风格AI助手.md
│   │   │   ├── TD-Mermaid实体关系图.md
│   │   │   ├── TD-PRD全链路分析与设计.md
│   │   │   ├── TD-python之禅三原则.md
│   │   │   ├── TD-Top1%程序员视角与逻辑.md
│   │   │   ├── TD-上下文工程专家.md
│   │   │   ├── TD-产品经理式问题解决方案.md
│   │   │   ├── TD-代码审查专家.md
│   │   │   ├── TD-代码解释.md
│   │   │   ├── TD-快速理解代码的实战提示词.md
│   │   │   ├── TD-技术术语表构建器.md
│   │   │   ├── TD-技术知识萃取专家.md
│   │   │   ├── TD-深度系统架构师.md
│   │   │   ├── TD-系统架构演进.md
│   │   │   └── TD-自动化方案设计助手.md
│   │   ├── Thinking/  [55 files]
│   │   │   ├── TH-04推理扩展.md
│   │   │   ├── TH-Compare&Contrast.md
│   │   │   ├── TH-debate辩论性分析.md
│   │   │   ├── TH-DIKW金字塔模型.md
│   │   │   ├── TH-Hierarchy-is-everything.md
│   │   │   ├── TH-PALC结构分析器.md
│   │   │   ├── TH-PERE元认知引擎.md
│   │   │   ├── TH-ROI重构.md
│   │   │   ├── TH-SCQRA提问框架.md
│   │   │   ├── TH-ToT策略优化.md
│   │   │   ├── TH-三阶思考.md
│   │   │   ├── TH-两阶段聚焦工作流.md
│   │   │   ├── TH-严谨解释助手附推理过程.md
│   │   │   ├── TH-主题追问问题生成器.md
│   │   │   ├── TH-二八定律实用主义.md
│   │   │   ├── TH-交互式苏格拉底诘问引擎.md
│   │   │   ├── TH-任务分解专家.md
│   │   │   ├── TH-保罗格雷厄姆PG视角.md
│   │   │   ├── TH-借助经验使抽象概念可感知.md
│   │   │   ├── TH-决策科学顾问.md
│   │   │   ├── TH-升维思考.md
│   │   │   ├── TH-图式思考.md
│   │   │   ├── TH-基于CIS架构的ToT扩展.md
│   │   │   ├── TH-复杂性分析分层抽象.md
│   │   │   ├── TH-多维度追问框架.md
│   │   │   ├── TH-审视者角度更清晰高效.md
│   │   │   ├── TH-工程学思维通用提示词.md
│   │   │   ├── TH-建模分析.md
│   │   │   ├── TH-归纳推理引擎.md
│   │   │   ├── TH-思想精炼与重塑.md
│   │   │   ├── TH-抽象层次分析器.md
│   │   │   ├── TH-明确意图沟通价值与可维护.md
│   │   │   ├── TH-条件性反射提问.md
│   │   │   ├── TH-概念剖析机.md
│   │   │   ├── TH-模式调用Plan-then-Execution.md
│   │   │   ├── TH-求实型问题分析助手.md
│   │   │   ├── TH-洞见提取器.md
│   │   │   ├── TH-深度思考引路人.md
│   │   │   ├── TH-深度提问并Wiki回答.md
│   │   │   ├── TH-清晰度架构师.md
│   │   │   ├── TH-第一性原理思考者.md
│   │   │   ├── TH-策略结晶采集器.md
│   │   │   ├── TH-系统化提问.md
│   │   │   ├── TH-系统思考架构师.md
│   │   │   ├── TH-结构化思维专家.md
│   │   │   ├── TH-结构化拆解能力Task-Graph建模.md
│   │   │   ├── TH-苏菲式认知重构元提示词.md
│   │   │   ├── TH-认知审计员.md
│   │   │   ├── TH-认知降噪专家.md
│   │   │   ├── TH-论题与结论.md
│   │   │   ├── TH-证伪分析提示词.md
│   │   │   ├── TH-费曼第一原理排除法.md
│   │   │   ├── TH-退后提示Step-back-Prompting.md
│   │   │   ├── TH-通用思维模式元认知式提问.md
│   │   │   └── TH-逻辑审计与批判性思维综合工具.md
│   │   ├── Writing/  [18 files]
│   │   │   ├── WR-AI-writing-tutor.md
│   │   │   ├── WR-DSE高分写作风格改写.md
│   │   │   ├── WR-empirical-evidence风格重写.md
│   │   │   ├── WR-GRE英文写作大师.md
│   │   │   ├── WR-IELTS-style-essay.md
│   │   │   ├── WR-Roast-writing-and-feedback.md
│   │   │   ├── WR-Role_完型填空生成.md
│   │   │   ├── WR-spoken-English-teacher.md
│   │   │   ├── WR-Storyteller.md
│   │   │   ├── WR-storyteller结构化故事生成引擎.md
│   │   │   ├── WR-一句话论文.md
│   │   │   ├── WR-引入名人名言.md
│   │   │   ├── WR-文本视觉优化专家.md
│   │   │   ├── WR-极简主义技术文档专家.md
│   │   │   ├── WR-深度文本架构师.md
│   │   │   ├── WR-清晰化表达.md
│   │   │   ├── WR-自定义风格写作编辑.md
│   │   │   └── WR-英文严谨性表达理论框架.md
│   │   ├── _Index_of_copilot-custom-prompts.md
│   │   ├── Clip Web Page.md
│   │   ├── Clip YouTube Transcript.md
│   │   ├── Copilot提示词分类索引.md
│   │   ├── Dataview查询模板.md
│   │   ├── Emojify.md
│   │   ├── enhanced-prompt.md
│   │   ├── Explain like I am 5.md
│   │   ├── Fix grammar and spelling.md
│   │   ├── FSRS增强版Anki抽认卡生成器.md
│   │   ├── Generate glossary.md
│   │   ├── Generate table of contents.md
│   │   ├── Make longer.md
│   │   ├── Make shorter.md
│   │   ├── Make-AI-response-sounds-more-human-like.md
│   │   ├── MOC_写作表达类提示词.md
│   │   ├── MOC_学习记忆类提示词.md
│   │   ├── MOC_思维框架类提示词.md
│   │   ├── MOC_技术开发类提示词.md
│   │   ├── MOC_知识管理类提示词.md
│   │   ├── MOC_角色扮演类提示词.md
│   │   ├── prompt_usage_tracker.md
│   │   ├── README.md
│   │   ├── Remove URLs.md
│   │   ├── Rewrite as tweet thread.md
│   │   ├── Rewrite as tweet.md
│   │   ├── simple-but-clear-English.md
│   │   ├── Simplify.md
│   │   ├── Summarize.md
│   │   ├── Teacher.md
│   │   ├── Translate to Chinese.md
│   │   ├── 个人助理 agent assistant.md
│   │   ├── 为当前笔记生成Properties.md
│   │   ├── 动词短语生成器.md
│   │   ├── 助记.md
│   │   ├── 四瑕八冥九蠹核查改进之法.md
│   │   ├── 快速问答生成(Anki格式可选).md
│   │   ├── 提升回答质量.md
│   │   ├── 提示词快捷调用.md
│   │   ├── 提示词质量评估标准.md
│   │   ├── 认知与传播专家.md
│   │   ├── 雅思8.5口语语料生成规则.md
│   │   ├── 雅思官方标准的完整口语套题.md
│   │   └── 雅思高分素材提取器.md
│   └── skills/  [44 files]
│       ├── copilot-fetch-x/  [4 files]
│       │   ├── fetch-x.cmd
│       │   ├── fetch-x.ps1
│       │   ├── fetch-x.sh
│       │   └── SKILL.md
│       ├── copilot-web-fetch/  [4 files]
│       │   ├── SKILL.md
│       │   ├── web-fetch.cmd
│       │   ├── web-fetch.ps1
│       │   └── web-fetch.sh
│       ├── copilot-web-search/  [4 files]
│       │   ├── SKILL.md
│       │   ├── web-search.cmd
│       │   ├── web-search.ps1
│       │   └── web-search.sh
│       ├── copilot-youtube-transcript/  [4 files]
│       │   ├── SKILL.md
│       │   ├── youtube-transcript.cmd
│       │   ├── youtube-transcript.ps1
│       │   └── youtube-transcript.sh
│       ├── json-canvas/  [3 files]
│       │   ├── references/  [1 files]
│       │   │   └── EXAMPLES.md
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── miyo-parse/  [3 files]
│       │   ├── miyo-parse.cmd
│       │   ├── miyo-parse.sh
│       │   └── SKILL.md
│       ├── miyo-search/  [3 files]
│       │   ├── miyo-search.cmd
│       │   ├── miyo-search.sh
│       │   └── SKILL.md
│       ├── obsidian-bases/  [4 files]
│       │   ├── references/  [2 files]
│       │   │   ├── EXAMPLES.md
│       │   │   └── FUNCTIONS_REFERENCE.md
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── obsidian-cli/  [2 files]
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── obsidian-markdown/  [5 files]
│       │   ├── references/  [3 files]
│       │   │   ├── CALLOUTS.md
│       │   │   ├── EMBEDS.md
│       │   │   └── PROPERTIES.md
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── openartifacts-publish/  [7 files]
│       │   ├── themes/  [2 files]
│       │   │   ├── _Index_of_themes.md
│       │   │   └── research-memo.md
│       │   ├── _Index_of_openartifacts-publish.md
│       │   ├── openartifacts-publish.cmd
│       │   ├── openartifacts-publish.ps1
│       │   ├── openartifacts-publish.sh
│       │   └── SKILL.md
│       └── _Index_of_skills.md
├── raw/  [1889 files]
│   ├── 01_Projects/  [331 files]
│   │   ├── Anki-Cards/  [2 files]
│   │   │   ├── IELTS-Super-Cards-The-Harvard-Edition.md
│   │   │   └── 从LLM历史中提取高价值内容0530_雅思口语超级卡.md
│   │   ├── Codex/  [1 files]
│   │   │   └── obsidianDoc26整体目录结构.md
│   │   ├── Decision-Profile/  [21 files]
│   │   │   ├── Cards/  [2 files]
│   │   │   │   ├── .gitkeep
│   │   │   │   └── 2026-08-03-决策-雅思口语系统升级.md
│   │   │   ├── Paradigms/  [15 files]
│   │   │   │   ├── 00-Paradigm-Index.md
│   │   │   │   ├── 10-10-10.md
│   │   │   │   ├── asymmetric-payoff.md
│   │   │   │   ├── believability-weighting.md
│   │   │   │   ├── circle-of-competence.md
│   │   │   │   ├── claim-evidence.md
│   │   │   │   ├── energy-check.md
│   │   │   │   ├── expected-value.md
│   │   │   │   ├── Future-Expansion.md
│   │   │   │   ├── inversion.md
│   │   │   │   ├── opportunity-cost.md
│   │   │   │   ├── pre-mortem.md
│   │   │   │   ├── problem-framing.md
│   │   │   │   ├── regret-minimization.md
│   │   │   │   └── second-level-thinking.md
│   │   │   ├── Templates/  [1 files]
│   │   │   │   └── Decision-Card.md
│   │   │   ├── MOC-Decision-Profile.md
│   │   │   ├── Profile.md
│   │   │   └── README.md
│   │   ├── IELTS-Prep/  [291 files]
│   │   │   ├── General/  [31 files]
│   │   │   │   ├── 2026-07-21英语口语技术债.md
│   │   │   │   ├── C1-Proposal-or-Report.md
│   │   │   │   ├── CAE备考策略.md
│   │   │   │   ├── Enrichment-Program（拓展课程）.md
│   │   │   │   ├── Learn-Claude-Code-Agent-Teams和-Worktree-+-Task-Isolation是递进关系.md
│   │   │   │   ├── shareAI-labKode-Agent-Kode-Agent-—-Design-for-post-human-workflows.-One-unit-agent-for-every-human-&-computer-task.md
│   │   │   │   ├── The-secret-to-concentration---How-to-increase-your-attention-span--DW-Documentary.md
│   │   │   │   ├── 付费机构的雅思口语训练方法.md
│   │   │   │   ├── 内部评分标准.md
│   │   │   │   ├── 口语与写作中的铁证（TA,-CC,-GRA三方面评分）.md
│   │   │   │   ├── 口语技术债针对性训练材料.md
│   │   │   │   ├── 口语高分的底层逻辑.md
│   │   │   │   ├── 可复用提示词-雅思真题级材料生成.md
│   │   │   │   ├── 可识别Gap.md
│   │   │   │   ├── 听说读写高杠杆行动.md
│   │   │   │   ├── 娱乐雅思-纪录片.md
│   │   │   │   ├── 承认不确定：高级别考生的秘密武器.md
│   │   │   │   ├── 数字极简主义的阶级性.md
│   │   │   │   ├── 欧美英语考试.md
│   │   │   │   ├── 真题天天练选题.md
│   │   │   │   ├── 纽约客雅思可用示例_奖励不简化的人.md
│   │   │   │   ├── 终身学习的口号与实际困境.md
│   │   │   │   ├── 结构本身就是高分信号.md
│   │   │   │   ├── 训练包样例-2026-08-04-图书馆与智慧城市.md
│   │   │   │   ├── 雅思8分实录.md
│   │   │   │   ├── 雅思考官Agent设计native-like-phrasing.md
│   │   │   │   ├── 雅思范文.md
│   │   │   │   ├── 雅思表达分水岭.md
│   │   │   │   ├── 雅思评估标准.md
│   │   │   │   ├── 雅思语言维度全景.md
│   │   │   │   └── 高区分度词汇.md
│   │   │   ├── Grammar/  [8 files]
│   │   │   │   ├── 中国考生易错.md
│   │   │   │   ├── 中式语法盲区.md
│   │   │   │   ├── 句式多样性实例.md
│   │   │   │   ├── 名词化实用详解.md
│   │   │   │   ├── 态度标记.md
│   │   │   │   ├── 虚拟语气.md
│   │   │   │   ├── 让句法替你完成一半的论证.md
│   │   │   │   └── 连贯与衔接.md
│   │   │   ├── IELTS-7.5/  [117 files]
│   │   │   │   ├── GLOSSARY.md
│   │   │   │   ├── materials-plan.md
│   │   │   │   ├── MISSION.md
│   │   │   │   ├── NOTES.md
│   │   │   │   ├── plan.md
│   │   │   │   ├── README.md
│   │   │   │   └── RESOURCES.md
│   │   │   ├── Listening/  [3 files]
│   │   │   │   ├── 听力中容易出错的词.md
│   │   │   │   ├── 适合快速提升听力的美剧.md
│   │   │   │   └── 雅思听力高效训练模式.md
│   │   │   ├── Reading/  [25 files]
│   │   │   │   ├── 5-Surprising-Ways-to-Speak-English-Fluently.md
│   │   │   │   ├── Cambridge-C1-Advanced-English-Podcast-he-Truth-About-British-Education-EP9.md
│   │   │   │   ├── Extract-Phrases.md
│   │   │   │   ├── Extract-the-transition-sentences-and-phrases-that-connect-ideas.md
│   │   │   │   ├── flight_attendant_english_oral_materials.md
│   │   │   │   ├── Have-Better-Conversations-The-S.E.A.-Small-Talk-Method.md
│   │   │   │   ├── how-to-get-fluent.md
│   │   │   │   ├── How-to-go-from-B1-to-C2-without-the-pain!.md
│   │   │   │   ├── Lead-in-transition-openings.md
│   │   │   │   ├── make-audiences-feel-it.md
│   │   │   │   ├── Natural-English-Playbook.md
│   │   │   │   ├── One-Exercise-to-10X-Your-Speaking.md
│   │   │   │   ├── Phrase网站.md
│   │   │   │   ├── rephrase示例.md
│   │   │   │   ├── We-don’t-use-that-very-often_结论越快越聪明.md
│   │   │   │   ├── Xspy留学.md
│   │   │   │   ├── Youtbe频道转Rss链接.md
│   │   │   │   ├── 专攻-雅思阅读类型分析与核心技巧.md
│   │   │   │   ├── 英语世界的粗鄙行为.md
│   │   │   │   ├── 雅思口语中的go-to-answer.md
│   │   │   │   ├── 雅思口语考试范文集中背诵.md
│   │   │   │   ├── 雅思阅读符号标注及对应题型.md
│   │   │   │   └── 雅思阅读考点逆向分析_精英预判.md
│   │   │   ├── Speaking/  [74 files]
│   │   │   │   ├── 2026-06-03IELTS-官方评分指标解读.md
│   │   │   │   ├── 2026年1-4月口语神奇题库.md
│   │   │   │   ├── 8+替换词.md
│   │   │   │   ├── agent记忆的四种类型.md
│   │   │   │   ├── Are-you-interested-in-learning-to-cook-new-dishes.md
│   │   │   │   ├── Book-found-useful.md
│   │   │   │   ├── Describe-a-problem-in-your-community-that-you-would-like-to-solve.md
│   │   │   │   ├── Do-you-enjoy-reading.md
│   │   │   │   ├── Do-you-enjoy-travelling.md
│   │   │   │   ├── Do-you-have-a-daily-exercise-routine.md
│   │   │   │   ├── Do-you-live-in-a-house-or-an-apartment.md
│   │   │   │   ├── Do-you-prefer-branded-or-unbranded-products.md
│   │   │   │   ├── Do-you-think-diet-and-health-are-closely-connected.md
│   │   │   │   ├── Do-you-think-it-is-important-to-have-hobbies.md
│   │   │   │   ├── Do-you-think-you-will-move-in-the-future.md
│   │   │   │   ├── Do-you-work-or-are-you-a-student.md
│   │   │   │   ├── Golden-nugget-sentences.md
│   │   │   │   ├── How-do-you-organise-your-time.md
│   │   │   │   ├── How-do-you-usually-wind-down-at-the-end-of-the-day.md
│   │   │   │   ├── Issacson句子迷.md
│   │   │   │   ├── M0-基线模考-2026-08-04.md
│   │   │   │   ├── Part-1优劣比对.md
│   │   │   │   ├── part1对应笔记.md
│   │   │   │   ├── Part2与Part3的关系.md
│   │   │   │   ├── Pronunciation-drill.md
│   │   │   │   ├── Rephrase_从无聊主题到有深度.md
│   │   │   │   ├── What-do-you-do-in-your-free-time.md
│   │   │   │   ├── What-do-you-enjoy-most-about-your-studies.md
│   │   │   │   ├── What-do-you-find-most-challenging-about-your-job-or-studies.md
│   │   │   │   ├── What-do-you-like-about-your-hometown.md
│   │   │   │   ├── What-do-you-usually-do-on-public-holidays.md
│   │   │   │   ├── What-hobbies-do-you-have.md
│   │   │   │   ├── What-is-your-favourite-food.md
│   │   │   │   ├── What-kind-of-neighbourhood-do-you-live-in.md
│   │   │   │   ├── What-skills-do-you-think-are-most-important-for-your-future-career.md
│   │   │   │   ├── What-time-do-you-usually-wake-up.md
│   │   │   │   ├── Where-are-you-from-originally.md
│   │   │   │   ├── Which-platforms-do-you-use.md
│   │   │   │   ├── Would-you-like-to-live-in-another-country.md
│   │   │   │   ├── 万能高分句式.md
│   │   │   │   ├── 判断力与复杂决策.md
│   │   │   │   ├── 口语或听力逐句分析点评.md
│   │   │   │   ├── 口语流利度第一性原理.md
│   │   │   │   ├── 口语训练分支README.md
│   │   │   │   ├── 口语训练包.md
│   │   │   │   ├── 口语训练系统-原则与里程碑.md
│   │   │   │   ├── 口语评价六维对照表_稳定连贯细腻可理解.md
│   │   │   │   ├── 口语错题本.md
│   │   │   │   ├── 好奇心与持续学习.md
│   │   │   │   ├── 提示词自动生成范文.md
│   │   │   │   ├── 改写分析-雅思8+口语改写规则.md
│   │   │   │   ├── 每日口语笔记.md
│   │   │   │   ├── 每日口语训练日志-2026-08-04.md
│   │   │   │   ├── 每日进步计分卡-2026-08-04.md
│   │   │   │   ├── 系统思维看待雅思口语能力提升.md
│   │   │   │   ├── 纽约客听力体验管理.md
│   │   │   │   ├── 纽约客风格.md
│   │   │   │   ├── 美剧对于雅思口语提升的分析比较.md
│   │   │   │   ├── 脱口秀中的起承转折与角色成长.md
│   │   │   │   ├── 艾学雅思必背口语词汇.md
│   │   │   │   ├── 英语人格系统（English-Cognitive-Persona）.md
│   │   │   │   ├── 表达升级.md
│   │   │   │   ├── 语料库.md
│   │   │   │   ├── 适合雅思口语的小说.md
│   │   │   │   ├── 雅思8+稳定输出系统.md
│   │   │   │   ├── 雅思口语10篇_Part2&3.md
│   │   │   │   ├── 雅思口语360篇_Part1.md
│   │   │   │   ├── 雅思口语Part3实用表达库.md
│   │   │   │   ├── 雅思口语Part3速查卡.md
│   │   │   │   ├── 雅思口语三部分风格比较.md
│   │   │   │   ├── 雅思口语高价值内容.md
│   │   │   │   ├── 雅思高分口语力场分析.md
│   │   │   │   ├── 零工经济工作.md
│   │   │   │   └── 高频串题通用框架库.md
│   │   │   ├── Vocabulary/  [9 files]
│   │   │   │   ├── 100个全球知名旅游城市.md
│   │   │   │   ├── 100个高频且发音易错的名词.md
│   │   │   │   ├── 100种非入门级日常高频果蔬&食材.md
│   │   │   │   ├── 100组雅思近义词替换实例.md
│   │   │   │   ├── BBCLearningEnglish主题词同义替换.md
│   │   │   │   ├── 雅思主题场景及对应素材.md
│   │   │   │   ├── 雅思口语vs写作替换词100组.md
│   │   │   │   ├── 雅思精确性对照表.md
│   │   │   │   └── 雅思高频错误搭配对照表.md
│   │   │   ├── Writing/  [23 files]
│   │   │   │   ├── 100组观点辩论_论点库.md
│   │   │   │   ├── AI-generated-art-and-music-challenges-the-definition-of-human-creativity.md
│   │   │   │   ├── Artificial-intelligence.md
│   │   │   │   ├── Essay流派分析.md
│   │   │   │   ├── GRE北美范文大全.md
│   │   │   │   ├── Online-education-can-never-fully-replace-traditional-classroom-learning.md
│   │   │   │   ├── Online-influencers-have-a-greater-impact-on-young-people-than-traditional-role-models.md
│   │   │   │   ├── People-are-becoming-overly-dependent-on-technology-in-their-daily-lives.md
│   │   │   │   ├── Robots-and-automation-are-causing-widespread-unemployment.md
│   │   │   │   ├── Social-media-has-done-more-harm-than-good-to-modern-society.md
│   │   │   │   ├── Space-exploration-is-a-waste-of-money-that-could-be-better-spent-on-Earths-problems.md
│   │   │   │   ├── YOU-LEARN-BY-WRITING.md
│   │   │   │   ├── 写作策略.md
│   │   │   │   ├── 写作风险.md
│   │   │   │   ├── 可抄可改写作句库.md
│   │   │   │   ├── 纽约客写作风格.md
│   │   │   │   ├── 英式学术话语体系.md
│   │   │   │   ├── 雅思写作360篇.md
│   │   │   │   ├── 雅思写作Task2句型详解.md
│   │   │   │   ├── 雅思写作Task2实战手册.md
│   │   │   │   ├── 雅思写作Task2速查卡.md
│   │   │   │   ├── 雅思写作Task2高级句型库.md
│   │   │   │   └── 雅思备考「100-20-5」执行模板.md
│   │   │   └── MOC-IELTS.md
│   │   ├── Software-Dev/  [6 files]
│   │   │   ├── 2026-08-05-代码模型训练数据集.md
│   │   │   ├── 2026-09-14-WGPU知识流图草案.md
│   │   │   ├── manim_ppt_full_plan.md
│   │   │   ├── MOC-Software-Dev.md
│   │   │   ├── 如何通过高质量数据集系统学习.md
│   │   │   └── 学习软件开发的工具推荐清单.md
│   │   ├── Speech/  [1 files]
│   │   │   └── 雅典学院演讲稿.md
│   │   ├── 道德经/  [7 files]
│   │   │   ├── Be-unforgettable-to-be-valuable.md
│   │   │   ├── MOC-道德经.md
│   │   │   ├── 为学日益知常曰明.md
│   │   │   ├── 塔勒布式认知笔记.md
│   │   │   ├── 知人者智自知者明.md
│   │   │   ├── 道德经框架.md
│   │   │   └── 道德经认知杠杆.md
│   │   ├── 微服务架构迁移项目.md
│   │   └── 算法.md
│   ├── 02_Areas/  [334 files]
│   │   ├── Atomic/  [61 files]
│   │   │   ├── Agent 应按触发条件动态路由到最匹配的技能画像.md
│   │   │   ├── Agent 技能路由 主索引.md
│   │   │   ├── Harness把确定性逻辑交给代码、把推理拆成极简专职Prompt.md
│   │   │   ├── Harness框架可归四类且类别比具体产品更持久.md
│   │   │   ├── Harness让代码掌控制权、LLM降级为循环内推理算子.md
│   │   │   ├── Harness运行时按状态记忆与观察动态组装Prompt.md
│   │   │   ├── LLM 与 Agentic 工程 主索引.md
│   │   │   ├── LLM应用按基础Prompt到高级Prompt到Agentic Harness三阶段叠加演进.md
│   │   │   ├── Prompt工程是微观指令设计、Agentic Harness是宏观控制外骨骼.md
│   │   │   ├── 三行滤网协议.md
│   │   │   ├── 两分钟启动与状态保持.md
│   │   │   ├── 优秀程序员的差距常在基础工具的熟练运用而非语言算法.md
│   │   │   ├── 判断性知识是经验压缩后的快速判断而非神秘直觉.md
│   │   │   ├── 功能降维与黑箱化.md
│   │   │   ├── 十类技能揭示的认知工作类型与维度.md
│   │   │   ├── 单目录加反向链接阈值.md
│   │   │   ├── 压缩为直觉单元.md
│   │   │   ├── 口语材料应用 Full Frame Prompt 三库并按自动化晋级.md
│   │   │   ├── 口语流利度来自整体提取的高频语块而非单词拼装.md
│   │   │   ├── 口语训练应三阶段撤支架：全码可见到隐藏全码句到清空全码库.md
│   │   │   ├── 口语训练应照全码到简码逐步撤支架.md
│   │   │   ├── 口语语块应按意义到结构到声音到实战四层逐层撤提示.md
│   │   │   ├── 启动延迟的隐形成本.md
│   │   │   ├── 基础工具与可编程环境 主索引.md
│   │   │   ├── 基础工具原则同样适用于研究写作等任何知识生产.md
│   │   │   ├── 基础工具可归三组主功能：固化保存与处理组合与验证定位.md
│   │   │   ├── 好的第二大脑不仅收集信息更要记录采纳舍弃与上下文绑定判断.md
│   │   │   ├── 存放决策的摩擦系数.md
│   │   │   ├── 季度减法冲刺.md
│   │   │   ├── 孤岛笔记的零溢出效应.md
│   │   │   ├── 学Harness须吃透四机制：控制循环、状态持久化、工具沙箱、错误自愈.md
│   │   │   ├── 对熟练工具的三种误读：追工具只学CLI让工具代想.md
│   │   │   ├── 强制三元出链与母节点先行.md
│   │   │   ├── 强制复述与句法内化.md
│   │   │   ├── 微习惯的物理封装.md
│   │   │   ├── 情境依赖检索.md
│   │   │   ├── 我的判断层让第二大脑从信息收藏变为可复用的判断记录.md
│   │   │   ├── 技能画像由人设触发条件输入上下文输出风格四要素构成.md
│   │   │   ├── 无高质量Prompt则Harness失精度、无Harness则Prompt有上限.md
│   │   │   ├── 显性知识是文档规则事实、默会知识是行动依赖的隐性模型.md
│   │   │   ├── 每日独白与迭代频率.md
│   │   │   ├── 用六问模板把默会感觉转为可观察判断标准.md
│   │   │   ├── 程序性知识可部分写成指南但真正掌握靠观察模仿反馈.md
│   │   │   ├── 精英优势来自环境与网络而非天赋且换环境未必有效.md
│   │   │   ├── 精英学术环境传递的七类默会知识.md
│   │   │   ├── 精英感是隐蔽的默认前提而非外在符号.md
│   │   │   ├── 练口语别只练简码也别永远留全码（先显性后自动化）.md
│   │   │   ├── 组合语法冗余.md
│   │   │   ├── 结构涌现优先于预设.md
│   │   │   ├── 英语分类记忆的检索失败.md
│   │   │   ├── 英语口语训练 主索引.md
│   │   │   ├── 虚假熟悉度陷阱.md
│   │   │   ├── 认知工作流外化与封装复盘.md
│   │   │   ├── 认知带宽审计.md
│   │   │   ├── 让工作环境本身可被编程组合复用.md
│   │   │   ├── 语境切换损耗.md
│   │   │   ├── 输入法六类元素可逐层映射成口语训练拆解模板.md
│   │   │   ├── 部门化房间逻辑.md
│   │   │   ├── 静态存储与动态引擎之辨.md
│   │   │   ├── 骨架 I was going to X but I ended up Y 可演示全码到清空全路径.md
│   │   │   └── 默会知识与知识管理 主索引.md
│   │   ├── Career/  [43 files]
│   │   │   ├── 2026-07-26-利益相关者视角表达.md
│   │   │   ├── 2026-07-28-科技企业基因流派.md
│   │   │   ├── A-level-是什么.md
│   │   │   ├── Advantage-of-Doing-Both-Design-&-Dev.md
│   │   │   ├── AI时代优秀人员的素质.md
│   │   │   ├── Area-Career.md
│   │   │   ├── Brutally-Honest-Advice-for-People-Moving-to-Australia-in-2026.md
│   │   │   ├── Career-Management-Skills.md
│   │   │   ├── COMPLETE-Guide-Finding-a-Job-in-Australia-&-Australian-Work-Life.md
│   │   │   ├── Future-Skills.md
│   │   │   ├── How-do-we-create-an-AI-workplace-of-the-future-in-which-humans-still-matter.md
│   │   │   ├── I-picked-up-skills-just-by-watching-and-trying.md
│   │   │   ├── Learn-in-public-工作即学习.md
│   │   │   ├── London.md
│   │   │   ├── Meta-habits.md
│   │   │   ├── MOC-Career.md
│   │   │   ├── New-York.md
│   │   │   ├── PhD-Dissertation-Research-Framework.md
│   │   │   ├── productive-resistance.md
│   │   │   ├── Temasek-Holdings.md
│   │   │   ├── 个人优势库存.md
│   │   │   ├── 个人能力识别与风格重构.md
│   │   │   ├── 从中级迈向高级.md
│   │   │   ├── 信任度建立指南.md
│   │   │   ├── 剑桥式学习计划.md
│   │   │   ├── 权衡一：准确性 vs. 流利度.md
│   │   │   ├── 权衡三：地道表达 vs. 表达精度.md
│   │   │   ├── 权衡二：完美架构 vs. 交付速度.md
│   │   │   ├── 权衡五：刻意练习 vs. 沉浸式实战.md
│   │   │   ├── 权衡四：抽象优雅 vs. 可维护性.md
│   │   │   ├── 社交-hack-术语中英对照.md
│   │   │   ├── 约束条件下的目标压缩.md
│   │   │   ├── 罗素大学集团（Russell-Group）.md
│   │   │   ├── 美企沟通黄金准则.md
│   │   │   ├── 职业人脉.md
│   │   │   ├── 自反周期的执行成本与回报.md
│   │   │   ├── 自反迫使约束识别.md
│   │   │   ├── 行为面试.md
│   │   │   ├── 贪婪学习模式中的效用稀释.md
│   │   │   ├── 边界清晰性分析.md
│   │   │   ├── 速记版-Mid-to-Senior Transition & Strategic Trade-offs.md
│   │   │   ├── 零和注意力下选择放弃的阈值.md
│   │   │   └── 项目影响力.md
│   │   ├── Coding/  [57 files]
│   │   │   ├── 2026-07-09-What a loop is.md
│   │   │   ├── 2026-07-14.md
│   │   │   ├── 2026-07-20-leetcode.md
│   │   │   ├── 2026-07-30-Claude Code插件安装使用.md
│   │   │   ├── 2026-07-30-Github互动指标和赛道.md
│   │   │   ├── 2026-08-07-模型能力边界测试.md
│   │   │   ├── 2026-08-08-大模型选型参照.md
│   │   │   ├── 2026-08-10-打补丁而非Fork提交PR.md
│   │   │   ├── 2026-08-13-系统设计知识的操作系统.md
│   │   │   ├── 2026-08-14-CLAUDE.md概述.md
│   │   │   ├── 2026-08-14-Codex中的钩子Hooks使用.md
│   │   │   ├── 2026-08-14-MCP的建议安装范围.md
│   │   │   ├── 2026-08-18-Long Horizon Harness.md
│   │   │   ├── 2026-08-21-Output Style.md
│   │   │   ├── 37signals-and-Omarchy.md
│   │   │   ├── Agentic Architecture.md
│   │   │   ├── Boris-Cherny编程变革与行业未来.md
│   │   │   ├── C++零成本抽象原则.md
│   │   │   ├── Comprehensive-Analysis-of-rathole-org-rathole.md
│   │   │   ├── Empirical-evidence.md
│   │   │   ├── Git-Best-Practices.md
│   │   │   ├── How-I-Actually-Use-Opencode-As-A-Senior-Engineer.md
│   │   │   ├── Karpathy模式中的index.md说明.md
│   │   │   ├── LazyVim配置教学.md
│   │   │   ├── Learn-Claudecode.md
│   │   │   ├── Linux-roadmap.md
│   │   │   ├── Linux工具集.md
│   │   │   ├── Loki-mode自动化开发模式.md
│   │   │   ├── Make-a-dense-technical-spec-feel-alive-and-embodied,-not-just-parseable.md
│   │   │   ├── MCP Obsidian 工具列表.md
│   │   │   ├── MOC-Coding.md
│   │   │   ├── My-2025-Neovim-+-Tmux-Workflow-As-A-DevOps-Engineer.md
│   │   │   ├── Odin编程语言.md
│   │   │   ├── Omarchy快捷指令.md
│   │   │   ├── openclaw可能重启的原因分析.md
│   │   │   ├── OS迁移方案-Omarchy-3-Technical-Operation-Guide-for-Engineers.md
│   │   │   ├── python-performance-optimization.md
│   │   │   ├── Python同步异步框架选择.md
│   │   │   ├── Staff-Engineer必经之路.md
│   │   │   ├── The-Future-of-Rust.md
│   │   │   ├── Tmux操作.md
│   │   │   ├── Tmux的display-popup.md
│   │   │   ├── Ubuntu经验平滑迁移到Arch.md
│   │   │   ├── WebSocket实时通信功能实现.md
│   │   │   ├── 全栈开发feature四个阶段.md
│   │   │   ├── 分布式系统要比其他领域更难.md
│   │   │   ├── 动态规划.md
│   │   │   ├── 在web-crawler中运用asyncio.md
│   │   │   ├── 大规模开发流程2026-03-07.md
│   │   │   ├── 当前CC已安装skill名称.md
│   │   │   ├── 数据工程中pipeline.md
│   │   │   ├── 某仓库readme.md
│   │   │   ├── 标准化worktree创建流程.md
│   │   │   ├── 用python生成代码演示动画.md
│   │   │   ├── 第十一章：批处理.md
│   │   │   ├── 系统设计四大领域.md
│   │   │   └── 读生产级代码、学习顶级工程师的决策.md
│   │   ├── English/  [52 files]
│   │   │   ├── Expression/  [19 files]
│   │   │   │   ├── Aim-to-make-200-mistakes-a-day.md
│   │   │   │   ├── Eliminate-Weak-Language.md
│   │   │   │   ├── Generic-Verbs-泛泛动词.md
│   │   │   │   ├── How-to-make-yourself-impressive-instead-of-clear.md
│   │   │   │   ├── How-to-Speak-So-That-People-Want-to-Listen.md
│   │   │   │   ├── Lexical-Chunk.md
│   │   │   │   ├── StarTrek台词-lexical-chunks.md
│   │   │   │   ├── 从交谈中引申话题.md
│   │   │   │   ├── 动词短语为王.md
│   │   │   │   ├── 动词短语加常用表达.md
│   │   │   │   ├── 反义词训练.md
│   │   │   │   ├── 定声线收文案.md
│   │   │   │   ├── 最小语言单元Track-every-step.md
│   │   │   │   ├── 纽约vs伦敦语言风格对比.md
│   │   │   │   ├── 纽约客_既聪明又诚实的气质.md
│   │   │   │   ├── 翁家翌访谈-WhynotTV-关键可模仿点.md
│   │   │   │   ├── 聪明且诚实表达示例.md
│   │   │   │   ├── 英美顶级名校论文风格差异.md
│   │   │   │   └── 融合词练习材料_10组高频连读句.md
│   │   │   ├── Pronunciation/  [1 files]
│   │   │   │   └── 英国口音分布与RP模型.md
│   │   │   ├── Style-Register/  [8 files]
│   │   │   │   ├── Blunt-vs.-Native.md
│   │   │   │   ├── Smart-people-learn-languages-differently.md
│   │   │   │   ├── Stand-up-comedy.md
│   │   │   │   ├── 李立群语言风格档案.md
│   │   │   │   ├── 生硬变自然.md
│   │   │   │   ├── 纽约客口语和书面语标准差异_建造论证与还原经验.md
│   │   │   │   ├── 雅思场景下的风格选择(写作).md
│   │   │   │   └── 雅思场景下的风格选择(口语).md
│   │   │   ├── TED-Extraction/  [5 files]
│   │   │   │   ├── TED-taskaways.md
│   │   │   │   ├── TED-Topics.md
│   │   │   │   ├── TED精妙表达提取-How-to-mobilize-healthier-communities.md
│   │   │   │   ├── TED精妙表达提取-Techlonogy.md
│   │   │   │   └── 从TED官网演讲提取Tier2精确表达.md
│   │   │   ├── 2026-07-25-修辞与修辞格.md
│   │   │   ├── 2026-07-26-雅思写作精简流程.md
│   │   │   ├── 2026-08-03.md
│   │   │   ├── 2026-08-19-27000词汇阅读笔记.md
│   │   │   ├── 2026-08-26.md
│   │   │   ├── Area-English.md
│   │   │   ├── Make-Yourself-Impressive.md
│   │   │   ├── Minimal-Language-Unit-Tracking.md
│   │   │   ├── MOC-English.md
│   │   │   ├── Verb-Phrase-Mastery.md
│   │   │   ├── 口语提升的第一性原理分析.md
│   │   │   ├── 同声传译训练指南.md
│   │   │   ├── 孤立物理训练.md
│   │   │   ├── 对话录播.md
│   │   │   ├── 英语世界的Top100必备技能.md
│   │   │   ├── 英语世界的Top100必读书单.md
│   │   │   ├── 英语口语MVP5大核心要素.md
│   │   │   ├── 语篇.md
│   │   │   └── 语篇分析.md
│   │   ├── Philosophy/  [30 files]
│   │   │   ├── 2026-07-08-显化流派对比-真空原理与创造空间.md
│   │   │   ├── formative-assessment（形成性评估）.md
│   │   │   ├── IntelliJ-平台成功背后的软件工程哲学.md
│   │   │   ├── MOC-Philosophy.md
│   │   │   ├── Recognizing-emotional-&-behavioral-patterns.md
│   │   │   ├── Steel-man-the-core-argument.md
│   │   │   ├── understand-one-thing.md
│   │   │   ├── Zellij-的设计哲学与Tmux.md
│   │   │   ├── 人类行动系统的三层底座.md
│   │   │   ├── 佛说譬喻经.md
│   │   │   ├── 先Grill设计再细化需求.md
│   │   │   ├── 六项精进.md
│   │   │   ├── 声与痕.md
│   │   │   ├── 夜间技巧.md
│   │   │   ├── 如何建立不求回报的深度连接.md
│   │   │   ├── 存在自身显现.md
│   │   │   ├── 学科底层图谱：跨学科心智模型与第一原理.md
│   │   │   ├── 当下该做的事_控制杂念是修行.md
│   │   │   ├── 情绪的分类.md
│   │   │   ├── 提升心性-不可傲慢与怨恨.md
│   │   │   ├── 提升思考深度的艺术.md
│   │   │   ├── 改过路径.md
│   │   │   ├── 斯多葛主义核心要点助你成为更好的自己.md
│   │   │   ├── 星座参考.md
│   │   │   ├── 茶余客话治学通义.md
│   │   │   ├── 蚁群-超个体组织与社会性昆虫研究.md
│   │   │   ├── 识别卓越：智力与心性的双重标准.md
│   │   │   ├── 野草·希望.md
│   │   │   ├── 难而正确的事.md
│   │   │   └── 非二元觉醒者-心齐之路.md
│   │   ├── PKM/  [87 files]
│   │   │   ├── 2026-07-02-对称性.md
│   │   │   ├── 2026-07-11-自我服务.md
│   │   │   ├── 2026-07-12-第四代时间管理.md
│   │   │   ├── 2026-07-13-启发性策略.md
│   │   │   ├── 2026-07-20-书面愿景角色与目标.md
│   │   │   ├── 2026-07-20-知识漏洞探索.md
│   │   │   ├── 2026-07-24-知识体系基准线框架.md
│   │   │   ├── 2026-07-26-Idea Bank.md
│   │   │   ├── 2026-07-26-Logical Chians.md
│   │   │   ├── 2026-07-26-个人研究型维基.md
│   │   │   ├── 2026-07-28-个人助理阅读计划.md
│   │   │   ├── 2026-08-11-杜蕾斯.md
│   │   │   ├── 2026-08-14-Attention is all you need.md
│   │   │   ├── 2026-08-19-高效论文检索方案.md
│   │   │   ├── 2026-08-22.md
│   │   │   ├── 2026-08-24-哈佛数学分班段位.md
│   │   │   ├── Claude-Code-反思笔记.md
│   │   │   ├── Critical thinking.md
│   │   │   ├── Generating-executive-summary-and-emulating-key-points.md
│   │   │   ├── Gitstar-Ranking---Top-GitHub-users-and-repositories.md
│   │   │   ├── how-i-organise-everthing-in-obsidian.excalidraw.md
│   │   │   ├── How-to-Actually-Make-New-Info-Stick.md
│   │   │   ├── IDE认知理论.md
│   │   │   ├── Journal-vs-Notes.md
│   │   │   ├── L7级技术文档优先级模型.md
│   │   │   ├── MBTI认知功能.md
│   │   │   ├── MIT入学知识底座指南.md
│   │   │   ├── MOC-PKM.md
│   │   │   ├── Obsidian-CLI.md
│   │   │   ├── Obsidian-CLI结合claude-code的用法.md
│   │   │   ├── Obsidian-Stack-视图适用场景.md
│   │   │   ├── Prompt-Engineering-Research-Journal.md
│   │   │   ├── Rethinking-MY-PKM.md
│   │   │   ├── system beat motivation.md
│   │   │   ├── T00压缩模型.md
│   │   │   ├── Tiago-Forte-Pivot-Back.md
│   │   │   ├── What-makes-documentation-good.md
│   │   │   ├── What-not-文档.md
│   │   │   ├── Workspace-笔记时间线.md
│   │   │   ├── Youtube提取提示词持续增强.md
│   │   │   ├── 一句话主张法.md
│   │   │   ├── 个人操作系统-SOP模板日历示例.md
│   │   │   ├── 个人效率.md
│   │   │   ├── 个人立即可用的教育AI实用理念.md
│   │   │   ├── 主动寻求支持.md
│   │   │   ├── 从激励鸡汤转向可复用的认知工具.md
│   │   │   ├── 价值密度优先原则.md
│   │   │   ├── 低价值摩擦.md
│   │   │   ├── 信息素养.md
│   │   │   ├── 全情投入精力管理-北美研究生论文.md
│   │   │   ├── 全美大学首选教材.md
│   │   │   ├── 全面身心重塑指南.md
│   │   │   ├── 写好提示词Prompt.md
│   │   │   ├── 反直觉笔记记录_把内容拆细+减掉上下文.md
│   │   │   ├── 困境中维持上佳表现 (Performance Under Pressure).md
│   │   │   ├── 困境中维持上佳表现 (Performance Under Pressure)解释.md
│   │   │   ├── 如何建立自己的知识底座.md
│   │   │   ├── 如何快速学习一门新技能.md
│   │   │   ├── 如何快速学习日语.md
│   │   │   ├── 如何提升品味.md
│   │   │   ├── 專注的思維.md
│   │   │   ├── 快速恢复行动.md
│   │   │   ├── 思维脑图LEP提要.md
│   │   │   ├── 批判性思维.md
│   │   │   ├── 提出好问题.md
│   │   │   ├── 文档价值金字塔.md
│   │   │   ├── 机场入境日语对话.md
│   │   │   ├── 每周一次的反思.md
│   │   │   ├── 泄露提示词笔记记录.md
│   │   │   ├── 物理笔记本-+-Markdown-笔记-+-极简数字工具.md
│   │   │   ├── 生产力系统构建.excalidraw.md
│   │   │   ├── 知识管理系统.md
│   │   │   ├── 礼貌体动词.md
│   │   │   ├── 策略工具箱.md
│   │   │   ├── 精力管理.md
│   │   │   ├── 精髓与要义.md
│   │   │   ├── 系统化行动.md
│   │   │   ├── 结构分析法拆解长严肃文本.md
│   │   │   ├── 联动的情感.md
│   │   │   ├── 认知偏差-村上春树风格.md
│   │   │   ├── 认知偏差列表.md
│   │   │   ├── 认知熵增管理系统.md
│   │   │   ├── 费曼学习法.md
│   │   │   ├── 费曼式思维模式.md
│   │   │   ├── 问题定义能力.md
│   │   │   ├── 难以完全语言化的认识.md
│   │   │   └── 高非对称性决策.md
│   │   └── transcript/  [4 files]
│   │       ├── 10-things-you-should-NEVER-do-as-an-English-learner!.md
│   │       ├── Dandong_Border_Exploration_Script.md
│   │       ├── IELTS_Speaking_Learning_Guide.md
│   │       └── Visiting-Iraq-in-2026.md
│   ├── 03_Resources/  [184 files]
│   │   ├── Research/  [149 files]
│   │   │   ├── books/  [25 files]
│   │   │   │   ├── 2026-07-10-A global history第7版读书笔记.md
│   │   │   │   ├── 2026-07-10-The pragmatic programmer读书笔记.md
│   │   │   │   ├── 2026-07-11- 吴军的谷歌方法论阅读笔记.md
│   │   │   │   ├── _Index_of_books.md
│   │   │   │   ├── Essentialism-(Greg-McKeown)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── For-Whom-the-Bell-Tolls.md
│   │   │   │   ├── How-To-Win-Friends-and-Influence-People-(Dale-Carnegie)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── Ikigai-(Héctor-García,-Francesc-Miralles)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── Ikigai.md
│   │   │   │   ├── Jane-Jacobs.md
│   │   │   │   ├── Mind-Expanding-Books.md
│   │   │   │   ├── MOC-Books.md
│   │   │   │   ├── Prompt-Engineering-for-Generative-AI-Future-Proof-Inputs-for-Reliable-Al-Outputs-(James-Phoenix,-Mike-Taylor)-(z-library.sk,-1lib.sk,-z-lib.sk).pdf
│   │   │   │   ├── Prompt-Engineering-for-LLMs-The-Art-and-Science-of-Building-Large-Language-Model-Based-Applications-(John-Berryman,-Albert-Ziegler).pdf
│   │   │   │   ├── The-48-Laws-of-Power-(Robert-Greene).pdf
│   │   │   │   ├── The-Artists-way-the.md
│   │   │   │   ├── The-Body-Keeps-The-Score-Mind,-Brain-and-Body-In-The-Transformation-Of-Trauma-(Bessel-van-Der-Kolk).epub
│   │   │   │   ├── The-Design-of-Everyday-Things---设计心理学.md
│   │   │   │   ├── The-insane-of-Biology.md
│   │   │   │   ├── The-Missing-README-A-Guide-for-the-New-Software-Engineer-(Chris-Riccomini-Dmitriy-Ryaboy).pdf
│   │   │   │   ├── The-Missing-README.md
│   │   │   │   ├── The-Official-C.I.A.-Manual-of-Trickery-and-Deception-(Melton-H.-Keith,-Wallace-Robert)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── 关于大脑如何处理语言.md
│   │   │   │   └── 吴军阅读与写作讲义读后感 by Halt and Catch Fire–inspired.md
│   │   │   ├── Clippings/  [9 files]
│   │   │   │   ├── CLAUDE.md Best Practices - Master Claude Code - Agentic Coding School.md
│   │   │   │   ├── Customize Git using aliases for common operations - 30 seconds of code.md
│   │   │   │   ├── The 48 Laws of Power You MUST Know Before It’s Too Late.md
│   │   │   │   ├── The Laws of Human Nature in 50 Minutes  Animated Book Summary.md
│   │   │   │   ├── 人生进阶指南  从英语学习到 AI 学习与长期成长.md
│   │   │   │   ├── 小鹤应用的哲理.md
│   │   │   │   ├── 小鹤音形对于英语学习的启发.md
│   │   │   │   ├── 尼采三种精神变形解读.md
│   │   │   │   └── 重新学习如何使用 Git 和 GitHub.md
│   │   │   ├── Economics/  [3 files]
│   │   │   │   ├── The-Cantillon-Effect.md
│   │   │   │   ├── the-Endowment-Effect.md
│   │   │   │   └── 最近在用的提示词-冷门经济学领域原则概念.md
│   │   │   ├── Examples/  [2 files]
│   │   │   │   ├── Beyond Code代码注释示例.md
│   │   │   │   └── 可复用提示词-雅思真题级材料生成生成实例1.md
│   │   │   ├── Glasp/  [1 files]
│   │   │   │   └── Oxford's Weird Learning Method (It Works Scary Fast).md
│   │   │   ├── People/  [65 files]
│   │   │   │   ├── Amanda-Askell.md
│   │   │   │   ├── Imam al-Ghazali.md
│   │   │   │   ├── Jane-Jacobs.md
│   │   │   │   ├── MOC-People.md
│   │   │   │   ├── Steven-Pink.md
│   │   │   │   ├── Walter-Issacson.md
│   │   │   │   ├── 写作大师特性一览.md
│   │   │   │   ├── 国乒可鉴之处.md
│   │   │   │   └── 形而上学.md
│   │   │   ├── Places/  [1 files]
│   │   │   │   └── Juilliard.md
│   │   │   ├── time-as-a-partner/  [9 files]
│   │   │   │   ├── CC-BY-NC-ND_license.md
│   │   │   │   └── README.md
│   │   │   ├── Travel/  [17 files]
│   │   │   │   ├── MOC-Travel.md
│   │   │   │   ├── 中国_丹东_鸭绿江畔的凝视.md
│   │   │   │   ├── 拍摄清单.md
│   │   │   │   ├── 标题和钩子库.md
│   │   │   │   ├── 格鲁吉亚_第比利斯_第1期.md
│   │   │   │   ├── 海外旅行类6个核心词汇模块.md
│   │   │   │   └── 街景实拍对话与B-roll语言设计规范.md
│   │   │   ├── youtube/  [9 files]
│   │   │   │   ├── English-with-Venya.md
│   │   │   │   ├── Every-explained-series.md
│   │   │   │   ├── How-to-speak-more-clearly-at-work.md
│   │   │   │   ├── IELTS-Academic-Vocabulary.md
│   │   │   │   ├── Muscle-and-Brain-Age-Why-Strength-Training-Protects-Your-Mind-as-You-Get-Older.md
│   │   │   │   ├── NYUs-2022-Commencement-Speaker-Taylor-Swift.md
│   │   │   │   ├── Stop-Brainstorming-Do-THIS-Instead.md
│   │   │   │   ├── 旅行-YouTuber-必备-300-句机场英语口播脚本.md
│   │   │   │   └── 用词分析-Littele-Chinese-Everywhere.md
│   │   │   ├── 2026-07-15 适合雅思的综艺.md
│   │   │   ├── _Index_of_Research.md
│   │   │   ├── git-commit-strategy.md
│   │   │   ├── git-workflow-commit-checklist.md
│   │   │   ├── HACF-style.md
│   │   │   ├── 环球旅行模板分析与优化方案.md
│   │   │   ├── 环球旅行模板变体指南.md
│   │   │   └── 财报研报来源.md
│   │   ├── Tools/  [34 files]
│   │   │   ├── Prompts技巧/  [9 files]
│   │   │   │   ├── Agent Skills & Routing Registry.md
│   │   │   │   ├── IELTS 句子分析引擎 v2.0.md
│   │   │   │   ├── IELTS句子分析引擎分析实例.md
│   │   │   │   ├── OKF-agent提示词.md
│   │   │   │   ├── Youtube时间戳Coffechat要点表格(Anki制表)-xml格式.md
│   │   │   │   ├── 信息意群提示词设计.md
│   │   │   │   ├── 提示路径压缩.md
│   │   │   │   ├── 灵感卡片.md
│   │   │   │   └── 雅思口语Part-2-动态串题系统提示词.md
│   │   │   ├── 2026-02-08.md
│   │   │   ├── 2026-08-05-Markdown文档制作PPT的方案对比.md
│   │   │   ├── 2026-08-05-PPT风格的极简动画视频.md
│   │   │   ├── 2026-08-06-PPT生成库 PptGenJS.md
│   │   │   ├── 2026-08-09-视频风格介绍.md
│   │   │   ├── 2026-08-12-动画解说工作流.md
│   │   │   ├── 2026-08-16-适合B站动态的内容.md
│   │   │   ├── 2026-08-18-OpenKB适合阅读的体彩分析.md
│   │   │   ├── 2026-08-18-Youtube视频转FlashCard pipline设计.md
│   │   │   ├── 2026-08-20-手机无线投屏.md
│   │   │   ├── 2026-09-03-PaperMemory插件用法.md
│   │   │   ├── _Index_of_Tools.md
│   │   │   ├── AE插件介绍.md
│   │   │   ├── Agent专用工具+沙箱路径核心理解.md
│   │   │   ├── Bash-Is-All-You-Need.md
│   │   │   ├── Claude-Code通过OpenRouter调用模型.md
│   │   │   ├── Conversation-Questions-for-the-ESLEFL-Classroom.md
│   │   │   ├── Dotfies管理方案.md
│   │   │   ├── fzf代码仓库.md
│   │   │   ├── MOC-Tools.md
│   │   │   ├── Neovim---现代化可扩展编辑器.md
│   │   │   ├── Omarchy中文用户须知.md
│   │   │   ├── The Basic Tools.md
│   │   │   ├── 从转录到精华视频-可回溯工作流笔记.md
│   │   │   └── 电子书按章节拆分方案.md
│   │   └── _Index_of_03_Resources.md
│   ├── 04_Archive/  [49 files]
│   │   ├── 100-(Short)-Rules-for-a-Better-Life.md
│   │   ├── 11项值得借鉴的沟通特质.md
│   │   ├── 14-Thinkers-Teach-You-How-to-Reshape-Cognition-with-Notes.md
│   │   ├── 14.将事情做正确.md
│   │   ├── 14位思想家教你用笔记重塑认知.md
│   │   ├── 2026-04-24-Action-Templates-from-Amanda-Askell.md
│   │   ├── 2026-04-24-How-To-Succeed-With-Zero-Support.md
│   │   ├── 2026-04-29-IELTS-HARSH-TRUTH.md
│   │   ├── 2026-04-29-Proof-of-Concept.md
│   │   ├── 2026-04-29-个人经济生产力.md
│   │   ├── 2026-05-02-口语与写作的界限.md
│   │   ├── 2026-06-17穷爸富爸.md
│   │   ├── 60+-Vegetables-Name-in-English.md
│   │   ├── 806.-PERSEVERANCE,-POSITIVITY-&-PRACTICE-with-Santiago-Ruiz-de-Velasco-from-Oxford-University-Press.md
│   │   ├── AGENT_TEAMS_COMPLETION_REPORT.md
│   │   ├── AI时代100条Brutal-Honesty.md
│   │   ├── ChatGPT两条产品线差异分析.md
│   │   ├── Collocation-的系统分类.md
│   │   ├── Collocation固定搭配.md
│   │   ├── cousework和exam的区别.md
│   │   ├── DELIVERY_CHECKLIST.md
│   │   ├── fenwiitime-as-a-partner-《做时间的合伙人》.md
│   │   ├── GPT5提示词指导书.md
│   │   ├── grep.app-vs-github-search.md
│   │   ├── grep.app-使用策略.md
│   │   ├── grep.app代码搜索引擎使用策略.md
│   │   ├── Halt-and-Catch-Fire-奔腾时代.md
│   │   ├── Home-Office-Setup-(-May-22).md
│   │   ├── how-to-actually-improve-your-English-speaking-skills-(episode-2).md
│   │   ├── IMPLEMENTATION_SUMMARY.md
│   │   ├── Inbox.md
│   │   ├── Loss-of-Agency-&-Stability.md
│   │   ├── OXFORD-4K-Narrated-Walking-Tour.md
│   │   ├── rationale.md
│   │   ├── Sourcegraph-代码搜索指南.md
│   │   ├── Sourcegraph进阶.md
│   │   ├── Sprinkles.md
│   │   ├── Stop-us-pulling-in-different-directions-and-falling-apart.md
│   │   ├── test.md
│   │   ├── Thomson相关的两家出版商.md
│   │   ├── TODO.md
│   │   ├── Uber-nerd.md
│   │   ├── Untitled-2026-03-06-1956.md
│   │   ├── 低成本家常菜.md
│   │   ├── 六个月学会任何语言-Chris-Lonsdale.md
│   │   ├── 突破停滞：圆圈图学习与成长指南——区分“引力问题”与“可控变量”.md
│   │   ├── 语域切换-(Register).md
│   │   ├── 语域差异.md
│   │   └── 道德困境.md
│   ├── 05_Journals/  [79 files]
│   │   ├── Attachments/  [22 files]
│   │   │   ├── 2f65362b50aaacae-1.png
│   │   │   ├── 2f65362b50aaacae.png
│   │   │   ├── 90%的问题与分歧都在参考框架里.png
│   │   │   ├── Pasted-image-20260311151950.png
│   │   │   ├── Pasted-image-20260311164321.png
│   │   │   ├── Pasted-image-20260312185330.png
│   │   │   ├── Pasted-image-20260312185651.png
│   │   │   ├── Pasted-image-20260317223315.png
│   │   │   ├── Pasted-image-20260411083254.png
│   │   │   ├── Pasted-image-20260412110001.png
│   │   │   ├── Pasted-image-20260415132640.png
│   │   │   ├── Pasted-image-20260416091952.png
│   │   │   ├── Pasted-image-20260429141555.png
│   │   │   ├── Pasted-image-20260430133438.png
│   │   │   ├── Pasted-image-20260502143641.png
│   │   │   ├── Pasted-image-20260502145023.png
│   │   │   ├── Pasted-image-20260523132725.png
│   │   │   ├── 主客体转换.png
│   │   │   ├── 区分控制因素与适应因素.png
│   │   │   ├── 各主要学科的作用.jpg
│   │   │   ├── 多身份多角度分析.png
│   │   │   └── 将结构化思维转化为日常行动.png
│   │   ├── Daily/  [28 files]
│   │   │   ├── 2026-03-12系统设计能力框架.md
│   │   │   ├── 2026-03-13-FSIS-PATTERN-DRILL-METHODOLOGY.md
│   │   │   ├── 2026-03-13-Speak-Less-Ask-More.md
│   │   │   ├── 2026-03-15-Grubby.md
│   │   │   ├── 2026-04-24-How-to-Talk-Like-a-Leader.md
│   │   │   ├── 2026-04-29-娱乐雅思材料选择.md
│   │   │   ├── 2026-05-02-历史-希罗多德.md
│   │   │   ├── 2026-05-02-自主教育体系指南.md
│   │   │   ├── 2026-05-04-全美资深编剧.md
│   │   │   ├── 2026-05-09-LEPster中的俚语Slang.md
│   │   │   ├── 2026-05-14-18-Claude-Chat-Commands.md
│   │   │   ├── 2026-05-20-52个信息网站.md
│   │   │   ├── 2026-06-03-口语写作风格对比.md
│   │   │   ├── 2026-06-06-proximal-zone.md
│   │   │   ├── 2026-06-1227中学习技巧评级.md
│   │   │   ├── 2026-06-14频道命名.md
│   │   │   ├── 2026-06-16_带时间戳好友对话.md
│   │   │   ├── 2026-06-17-embedding模型本地部署方案.md
│   │   │   ├── 2026-06-17-Obsidan+NotebookLM.md
│   │   │   ├── 2026-06-18-OKF-bundle.md
│   │   │   ├── 2026-06-18一些提升claude输出质量的建议.md
│   │   │   ├── 2026-06-23.md
│   │   │   ├── 2026-06-24.md
│   │   │   ├── 2026-06-26.md
│   │   │   ├── 2026-06-28.md
│   │   │   ├── 2026-06-30.md
│   │   │   ├── 2026-07-10.md
│   │   │   └── 每日日记字段类型填写规则.md
│   │   ├── Reflection/  [28 files]
│   │   │   ├── 2026-06-05.md
│   │   │   ├── 三件要事法.md
│   │   │   ├── 三问与三写.md
│   │   │   ├── 专注块法.md
│   │   │   ├── 主动输出驱动输入.md
│   │   │   ├── 伦理关切与技术能力的整合缺口.md
│   │   │   ├── 写三行解释.md
│   │   │   ├── 写作与修订解耦.md
│   │   │   ├── 反馈转检查项.md
│   │   │   ├── 口语语料库.md
│   │   │   ├── 哈佛共识.md
│   │   │   ├── 广度采样作为身份确认的替代策略.md
│   │   │   ├── 成长型思维.md
│   │   │   ├── 执行前的最低可行系统定义.md
│   │   │   ├── 提前确定明天第一步.md
│   │   │   ├── 收藏不等于学习.md
│   │   │   ├── 构建结构化求助系统.md
│   │   │   ├── 用下一步动作降低启动阻力.md
│   │   │   ├── 百字开发日志.md
│   │   │   ├── 精力管理胜于时间管理.md
│   │   │   ├── 系统完成度阈值幻觉.md
│   │   │   ├── 系统建设与自我认知的张力复盘.md
│   │   │   ├── 系统建设作为回避执行的反模式.md
│   │   │   ├── 自主性焦虑与外部标准内化.md
│   │   │   ├── 让未来边轻松的行为.md
│   │   │   ├── 费曼式转述.md
│   │   │   ├── 输出基础设施过剩与内容生产缺失.md
│   │   │   └── 随记知识库.md
│   │   └── MOC-Journals.md
│   ├── 10_Templates/  [24 files]
│   │   ├── Archive/  [3 files]
│   │   │   ├── 环球旅行口播稿模板-历史型.md
│   │   │   ├── 环球旅行口播稿模板-探索型.md
│   │   │   └── 环球旅行口播稿模板-故事型.md
│   │   ├── copilot/  [1 files]
│   │   │   └── memory/  [1 files]
│   │   │       └── Recent Conversations.md
│   │   ├── 2026-03-12YouTube-动词短语提示词模板.md
│   │   ├── Concept-Page-Template.md
│   │   ├── Daily-30-Minute-Oral-Training.md
│   │   ├── Daily-Growth-Mindset-Log.md
│   │   ├── DailyNote.md
│   │   ├── Entity-Page-Template.md
│   │   ├── experiment-log.md
│   │   ├── Prompt-Page-Template.md
│   │   ├── QuickRef-Page-Template.md
│   │   ├── Synthesis-Page-Template.md
│   │   ├── Template_Properties.md
│   │   ├── 书籍笔记.md
│   │   ├── 人物笔记模板.md
│   │   ├── 工作项目笔记.md
│   │   ├── 工具笔记.md
│   │   ├── 斯多葛哲学日志.md
│   │   ├── 环球旅行口播稿模板.md
│   │   ├── 生物学研究笔记.md
│   │   ├── 视频核心观点_中英对照+亮点解读.md
│   │   └── 项目管理笔记.md
│   ├── 20_Prompts/  [10 files]
│   │   ├── IELTS-8.5-Speaking-Corpus-Generation-Rules.md
│   │   ├── IELTS-Official-Speaking-Question-Set-Generator.md
│   │   ├── KM-4D-Note-Restructuring-Assistant.md
│   │   ├── KM-Knowledge-Graph-Synapse-Builder.md
│   │   ├── KM-Note-Structuring-Engine.md
│   │   ├── KM-Universal-Knowledge-Refiner.md
│   │   ├── KM-Universal-Note-Restructuring-Engine.md
│   │   ├── KM-Zettelkasten-Card-Generator.md
│   │   ├── MOC-Prompts.md
│   │   └── Prompt-Quality-Assessment-Standard.md
│   ├── 20_Skills/  [1 files]
│   │   └── knowledge-workflow-retrospective.md
│   ├── 30_WIKI/  [806 files]
│   │   ├── Canvas/  [4 files]
│   │   │   ├── 0406联合笔记.canvas
│   │   │   ├── 0408联合笔记.canvas
│   │   │   ├── 2026-5-22.canvas
│   │   │   └── Project-Monitor.canvas
│   │   ├── concepts/  [665 files]
│   │   │   ├── 90个历史与文明概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 三角贸易.md
│   │   │   │   ├── 不结盟运动.md
│   │   │   │   ├── 世俗化.md
│   │   │   │   ├── 丝绸之路.md
│   │   │   │   ├── 中华文明.md
│   │   │   │   ├── 义务教育.md
│   │   │   │   ├── 互联网史.md
│   │   │   │   ├── 人口转型.md
│   │   │   │   ├── 人文主义.md
│   │   │   │   ├── 人类世.md
│   │   │   │   ├── 伊斯兰文明.md
│   │   │   │   ├── 优生学.md
│   │   │   │   ├── 全球化.md
│   │   │   │   ├── 全球南方.md
│   │   │   │   ├── 全球史.md
│   │   │   │   ├── 全面战争.md
│   │   │   │   ├── 公众史学.md
│   │   │   │   ├── 兰克学派.md
│   │   │   │   ├── 农业革命.md
│   │   │   │   ├── 冷战.md
│   │   │   │   ├── 医学史.md
│   │   │   │   ├── 印刷术.md
│   │   │   │   ├── 历史.md
│   │   │   │   ├── 历史主义.md
│   │   │   │   ├── 历史决定论.md
│   │   │   │   ├── 历史意识.md
│   │   │   │   ├── 历史终结论.md
│   │   │   │   ├── 历史解释.md
│   │   │   │   ├── 历法.md
│   │   │   │   ├── 去殖民化.md
│   │   │   │   ├── 口述史.md
│   │   │   │   ├── 史学史.md
│   │   │   │   ├── 史料.md
│   │   │   │   ├── 启蒙运动.md
│   │   │   │   ├── 哥伦布交换.md
│   │   │   │   ├── 国家起源.md
│   │   │   │   ├── 城市化.md
│   │   │   │   ├── 大加速.md
│   │   │   │   ├── 大历史.md
│   │   │   │   ├── 大学.md
│   │   │   │   ├── 大流感.md
│   │   │   │   ├── 大航海时代.md
│   │   │   │   ├── 太空竞赛.md
│   │   │   │   ├── 女权运动.md
│   │   │   │   ├── 奴隶制.md
│   │   │   │   ├── 威斯特伐利亚体系.md
│   │   │   │   ├── 宗教改革.md
│   │   │   │   ├── 封建主义.md
│   │   │   │   ├── 布雷顿森林体系.md
│   │   │   │   ├── 希腊城邦.md
│   │   │   │   ├── 帝国.md
│   │   │   │   ├── 帝国主义.md
│   │   │   │   ├── 年鉴学派.md
│   │   │   │   ├── 度量衡.md
│   │   │   │   ├── 微观史学.md
│   │   │   │   ├── 拜占庭.md
│   │   │   │   ├── 数字史学.md
│   │   │   │   ├── 文字.md
│   │   │   │   ├── 文艺复兴.md
│   │   │   │   ├── 明治维新.md
│   │   │   │   ├── 朝贡体系.md
│   │   │   │   ├── 标准时间.md
│   │   │   │   ├── 档案.md
│   │   │   │   ├── 殖民主义.md
│   │   │   │   ├── 比较史学.md
│   │   │   │   ├── 民族主义.md
│   │   │   │   ├── 民族国家.md
│   │   │   │   ├── 物质文化.md
│   │   │   │   ├── 王朝循环.md
│   │   │   │   ├── 环境史.md
│   │   │   │   ├── 现代化.md
│   │   │   │   ├── 社会达尔文主义.md
│   │   │   │   ├── 福利国家.md
│   │   │   │   ├── 科举制度.md
│   │   │   │   ├── 移民.md
│   │   │   │   ├── 绿色革命.md
│   │   │   │   ├── 罗马帝国.md
│   │   │   │   ├── 罗马法.md
│   │   │   │   ├── 考古学.md
│   │   │   │   ├── 蒙古帝国.md
│   │   │   │   ├── 行会.md
│   │   │   │   ├── 观念史.md
│   │   │   │   ├── 轴心时代.md
│   │   │   │   ├── 进步观念.md
│   │   │   │   ├── 长时段.md
│   │   │   │   ├── 集体记忆.md
│   │   │   │   ├── 青铜时代.md
│   │   │   │   ├── 革命.md
│   │   │   │   ├── 马尔萨斯陷阱.md
│   │   │   │   └── 黑死病.md
│   │   │   ├── 90个哲学概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 世界.md
│   │   │   │   ├── 主体.md
│   │   │   │   ├── 义务.md
│   │   │   │   ├── 义务论.md
│   │   │   │   ├── 事实判断.md
│   │   │   │   ├── 他者.md
│   │   │   │   ├── 价值判断.md
│   │   │   │   ├── 优化.md
│   │   │   │   ├── 信念.md
│   │   │   │   ├── 假设.md
│   │   │   │   ├── 健全性.md
│   │   │   │   ├── 充分条件.md
│   │   │   │   ├── 公共性.md
│   │   │   │   ├── 具身认知.md
│   │   │   │   ├── 制度.md
│   │   │   │   ├── 前提.md
│   │   │   │   ├── 功利主义.md
│   │   │   │   ├── 反例.md
│   │   │   │   ├── 可解释性.md
│   │   │   │   ├── 可证伪性.md
│   │   │   │   ├── 命题.md
│   │   │   │   ├── 哲学.md
│   │   │   │   ├── 因果关系.md
│   │   │   │   ├── 外部性.md
│   │   │   │   ├── 存在.md
│   │   │   │   ├── 定义.md
│   │   │   │   ├── 实在论.md
│   │   │   │   ├── 客体.md
│   │   │   │   ├── 工具主义.md
│   │   │   │   ├── 工具理性.md
│   │   │   │   ├── 异化.md
│   │   │   │   ├── 归纳推理.md
│   │   │   │   ├── 循环论证.md
│   │   │   │   ├── 德性伦理.md
│   │   │   │   ├── 必要条件.md
│   │   │   │   ├── 怀疑论.md
│   │   │   │   ├── 意向性.md
│   │   │   │   ├── 意志.md
│   │   │   │   ├── 意识.md
│   │   │   │   ├── 意识形态.md
│   │   │   │   ├── 承认.md
│   │   │   │   ├── 技术.md
│   │   │   │   ├── 技术中立性.md
│   │   │   │   ├── 技术伦理.md
│   │   │   │   ├── 支配.md
│   │   │   │   ├── 效率.md
│   │   │   │   ├── 数据化.md
│   │   │   │   ├── 时间性.md
│   │   │   │   ├── 有效性.md
│   │   │   │   ├── 本体论.md
│   │   │   │   ├── 权利.md
│   │   │   │   ├── 权力.md
│   │   │   │   ├── 概念.md
│   │   │   │   ├── 模型.md
│   │   │   │   ├── 正义.md
│   │   │   │   ├── 注意力.md
│   │   │   │   ├── 演绎推理.md
│   │   │   │   ├── 现代性.md
│   │   │   │   ├── 理性主义.md
│   │   │   │   ├── 理由与原因.md
│   │   │   │   ├── 理解.md
│   │   │   │   ├── 理论.md
│   │   │   │   ├── 目的与手段.md
│   │   │   │   ├── 相关关系.md
│   │   │   │   ├── 相对主义.md
│   │   │   │   ├── 真理.md
│   │   │   │   ├── 知识.md
│   │   │   │   ├── 社会.md
│   │   │   │   ├── 科学实在论.md
│   │   │   │   ├── 科学解释.md
│   │   │   │   ├── 稻草人谬误.md
│   │   │   │   ├── 经验主义.md
│   │   │   │   ├── 结论.md
│   │   │   │   ├── 自主.md
│   │   │   │   ├── 自动化.md
│   │   │   │   ├── 自我.md
│   │   │   │   ├── 自由.md
│   │   │   │   ├── 范式.md
│   │   │   │   ├── 规范.md
│   │   │   │   ├── 解释.md
│   │   │   │   ├── 论证.md
│   │   │   │   ├── 证成.md
│   │   │   │   ├── 证据.md
│   │   │   │   ├── 诠释学.md
│   │   │   │   ├── 语言.md
│   │   │   │   ├── 谬误.md
│   │   │   │   ├── 责任.md
│   │   │   │   ├── 身体性.md
│   │   │   │   ├── 预防原则.md
│   │   │   │   └── 风险.md
│   │   │   ├── 90个心理与认知概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 专家技能.md
│   │   │   │   ├── 主动回忆.md
│   │   │   │   ├── 人为因素.md
│   │   │   │   ├── 人机信任.md
│   │   │   │   ├── 从众.md
│   │   │   │   ├── 依恋.md
│   │   │   │   ├── 信度与效度.md
│   │   │   │   ├── 信息过载.md
│   │   │   │   ├── 元认知.md
│   │   │   │   ├── 决策疲劳.md
│   │   │   │   ├── 创伤.md
│   │   │   │   ├── 创造力.md
│   │   │   │   ├── 刻意练习.md
│   │   │   │   ├── 刻板印象.md
│   │   │   │   ├── 动机.md
│   │   │   │   ├── 助人行为.md
│   │   │   │   ├── 印象形成.md
│   │   │   │   ├── 压力与应对.md
│   │   │   │   ├── 双系统理论.md
│   │   │   │   ├── 可复现性危机.md
│   │   │   │   ├── 多任务处理.md
│   │   │   │   ├── 大五人格.md
│   │   │   │   ├── 学习科学.md
│   │   │   │   ├── 学习迁移.md
│   │   │   │   ├── 安慰剂效应.md
│   │   │   │   ├── 工作记忆.md
│   │   │   │   ├── 强化.md
│   │   │   │   ├── 归因.md
│   │   │   │   ├── 心智模型.md
│   │   │   │   ├── 心智素养.md
│   │   │   │   ├── 心流.md
│   │   │   │   ├── 心理健康素养.md
│   │   │   │   ├── 心理学.md
│   │   │   │   ├── 心理治疗.md
│   │   │   │   ├── 心理障碍.md
│   │   │   │   ├── 心理韧性.md
│   │   │   │   ├── 情境学习.md
│   │   │   │   ├── 情境意识.md
│   │   │   │   ├── 情绪.md
│   │   │   │   ├── 情绪智力.md
│   │   │   │   ├── 成瘾.md
│   │   │   │   ├── 成长型思维.md
│   │   │   │   ├── 技术压力.md
│   │   │   │   ├── 抑郁.md
│   │   │   │   ├── 拖延.md
│   │   │   │   ├── 效应量.md
│   │   │   │   ├── 数字成瘾.md
│   │   │   │   ├── 旁观者效应.md
│   │   │   │   ├── 智力.md
│   │   │   │   ├── 服从.md
│   │   │   │   ├── 条件反射.md
│   │   │   │   ├── 正念.md
│   │   │   │   ├── 注意.md
│   │   │   │   ├── 游戏化.md
│   │   │   │   ├── 睡眠.md
│   │   │   │   ├── 知觉.md
│   │   │   │   ├── 社会支持.md
│   │   │   │   ├── 社会认同.md
│   │   │   │   ├── 神经可塑性.md
│   │   │   │   ├── 神经多样性.md
│   │   │   │   ├── 神经科学.md
│   │   │   │   ├── 积极心理学.md
│   │   │   │   ├── 网络去抑制.md
│   │   │   │   ├── 群体思维.md
│   │   │   │   ├── 群体极化.md
│   │   │   │   ├── 联结主义.md
│   │   │   │   ├── 自动化偏差.md
│   │   │   │   ├── 自尊.md
│   │   │   │   ├── 自我效能.md
│   │   │   │   ├── 自我调节学习.md
│   │   │   │   ├── 行为主义.md
│   │   │   │   ├── 观察学习.md
│   │   │   │   ├── 认知偏差.md
│   │   │   │   ├── 认知发展.md
│   │   │   │   ├── 认知神经科学.md
│   │   │   │   ├── 认知科学.md
│   │   │   │   ├── 认知老化.md
│   │   │   │   ├── 认知行为疗法.md
│   │   │   │   ├── 认知负荷.md
│   │   │   │   ├── 认知革命.md
│   │   │   │   ├── 记忆.md
│   │   │   │   ├── 语言习得.md
│   │   │   │   ├── 跨文化心理.md
│   │   │   │   ├── 道德发展.md
│   │   │   │   ├── 遗忘.md
│   │   │   │   ├── 错误信息.md
│   │   │   │   ├── 问题解决.md
│   │   │   │   ├── 间隔重复.md
│   │   │   │   ├── 防御机制.md
│   │   │   │   └── 需要层次.md
│   │   │   ├── 90个文化艺术与媒介概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 习俗.md
│   │   │   │   ├── 书法.md
│   │   │   │   ├── 亚文化.md
│   │   │   │   ├── 仪式.md
│   │   │   │   ├── 传播.md
│   │   │   │   ├── 传统.md
│   │   │   │   ├── 信息茧房.md
│   │   │   │   ├── 先锋派.md
│   │   │   │   ├── 公共领域.md
│   │   │   │   ├── 再现.md
│   │   │   │   ├── 出版.md
│   │   │   │   ├── 博物馆.md
│   │   │   │   ├── 印象派.md
│   │   │   │   ├── 叙事学.md
│   │   │   │   ├── 口语文化.md
│   │   │   │   ├── 古典主义.md
│   │   │   │   ├── 后现代主义.md
│   │   │   │   ├── 园林.md
│   │   │   │   ├── 多元文化主义.md
│   │   │   │   ├── 大众文化.md
│   │   │   │   ├── 媒介.md
│   │   │   │   ├── 媒介即讯息.md
│   │   │   │   ├── 媒介素养.md
│   │   │   │   ├── 媒介融合.md
│   │   │   │   ├── 宣传.md
│   │   │   │   ├── 广告.md
│   │   │   │   ├── 广播.md
│   │   │   │   ├── 建筑.md
│   │   │   │   ├── 形式主义.md
│   │   │   │   ├── 性别表演.md
│   │   │   │   ├── 戏剧.md
│   │   │   │   ├── 把关人.md
│   │   │   │   ├── 抽象艺术.md
│   │   │   │   ├── 拟态环境.md
│   │   │   │   ├── 摄影.md
│   │   │   │   ├── 数字人文.md
│   │   │   │   ├── 数字公民.md
│   │   │   │   ├── 数字艺术.md
│   │   │   │   ├── 文化.md
│   │   │   │   ├── 文化再生产.md
│   │   │   │   ├── 文化分层.md
│   │   │   │   ├── 文化工业.md
│   │   │   │   ├── 文化战争.md
│   │   │   │   ├── 文化挪用.md
│   │   │   │   ├── 文化相对主义.md
│   │   │   │   ├── 文化素养.md
│   │   │   │   ├── 文化自觉.md
│   │   │   │   ├── 文化认同.md
│   │   │   │   ├── 文化记忆.md
│   │   │   │   ├── 文化资本.md
│   │   │   │   ├── 文化霸权.md
│   │   │   │   ├── 文学.md
│   │   │   │   ├── 文明.md
│   │   │   │   ├── 新闻.md
│   │   │   │   ├── 时尚.md
│   │   │   │   ├── 普遍主义.md
│   │   │   │   ├── 沉默的螺旋.md
│   │   │   │   ├── 波普艺术.md
│   │   │   │   ├── 流行文化.md
│   │   │   │   ├── 浪漫主义.md
│   │   │   │   ├── 消费文化.md
│   │   │   │   ├── 现代主义.md
│   │   │   │   ├── 现实主义.md
│   │   │   │   ├── 电子游戏.md
│   │   │   │   ├── 电影.md
│   │   │   │   ├── 电视.md
│   │   │   │   ├── 社交媒体.md
│   │   │   │   ├── 神话.md
│   │   │   │   ├── 符号.md
│   │   │   │   ├── 符号学.md
│   │   │   │   ├── 粉丝文化.md
│   │   │   │   ├── 绘画.md
│   │   │   │   ├── 编码与解码.md
│   │   │   │   ├── 美学.md
│   │   │   │   ├── 舆论.md
│   │   │   │   ├── 艺术.md
│   │   │   │   ├── 艺术市场.md
│   │   │   │   ├── 虚拟现实.md
│   │   │   │   ├── 观念艺术.md
│   │   │   │   ├── 视觉文化.md
│   │   │   │   ├── 议程设置.md
│   │   │   │   ├── 设计.md
│   │   │   │   ├── 读写文化.md
│   │   │   │   ├── 象征.md
│   │   │   │   ├── 趣味.md
│   │   │   │   ├── 跨文化传播.md
│   │   │   │   ├── 身份认同.md
│   │   │   │   ├── 迷因.md
│   │   │   │   ├── 音乐.md
│   │   │   │   └── 风格.md
│   │   │   ├── 90个法律与治理概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 专利.md
│   │   │   │   ├── 举证责任.md
│   │   │   │   ├── 产品责任.md
│   │   │   │   ├── 人工智能治理.md
│   │   │   │   ├── 人格权.md
│   │   │   │   ├── 仲裁.md
│   │   │   │   ├── 侵权责任.md
│   │   │   │   ├── 全球治理.md
│   │   │   │   ├── 公共利益.md
│   │   │   │   ├── 公司法.md
│   │   │   │   ├── 刑法.md
│   │   │   │   ├── 刑罚.md
│   │   │   │   ├── 判例.md
│   │   │   │   ├── 劳动法.md
│   │   │   │   ├── 反不正当竞争.md
│   │   │   │   ├── 反腐败.md
│   │   │   │   ├── 司法审查.md
│   │   │   │   ├── 司法独立.md
│   │   │   │   ├── 合同.md
│   │   │   │   ├── 合规.md
│   │   │   │   ├── 吹哨人.md
│   │   │   │   ├── 商业秘密.md
│   │   │   │   ├── 商标.md
│   │   │   │   ├── 国家赔偿.md
│   │   │   │   ├── 国际法.md
│   │   │   │   ├── 宪法.md
│   │   │   │   ├── 平台责任.md
│   │   │   │   ├── 开源许可.md
│   │   │   │   ├── 政府信息公开.md
│   │   │   │   ├── 数字治理.md
│   │   │   │   ├── 数据主权.md
│   │   │   │   ├── 数据保护.md
│   │   │   │   ├── 智能合约.md
│   │   │   │   ├── 权力分立.md
│   │   │   │   ├── 标准.md
│   │   │   │   ├── 正当程序.md
│   │   │   │   ├── 正当防卫.md
│   │   │   │   ├── 比例原则.md
│   │   │   │   ├── 比较法.md
│   │   │   │   ├── 民法.md
│   │   │   │   ├── 治理.md
│   │   │   │   ├── 法律.md
│   │   │   │   ├── 法律与科技.md
│   │   │   │   ├── 法律与道德.md
│   │   │   │   ├── 法律主体.md
│   │   │   │   ├── 法律义务.md
│   │   │   │   ├── 法律关系.md
│   │   │   │   ├── 法律制裁.md
│   │   │   │   ├── 法律原则.md
│   │   │   │   ├── 法律实证主义.md
│   │   │   │   ├── 法律思维.md
│   │   │   │   ├── 法律推理.md
│   │   │   │   ├── 法律权利.md
│   │   │   │   ├── 法律渊源.md
│   │   │   │   ├── 法律现实主义.md
│   │   │   │   ├── 法律的边界.md
│   │   │   │   ├── 法律经济学.md
│   │   │   │   ├── 法律职业.md
│   │   │   │   ├── 法律规则.md
│   │   │   │   ├── 法律解释.md
│   │   │   │   ├── 法律责任.md
│   │   │   │   ├── 法治.md
│   │   │   │   ├── 消费者权益.md
│   │   │   │   ├── 物权.md
│   │   │   │   ├── 环境法.md
│   │   │   │   ├── 破产.md
│   │   │   │   ├── 税法.md
│   │   │   │   ├── 立法.md
│   │   │   │   ├── 算法治理.md
│   │   │   │   ├── 紧急状态.md
│   │   │   │   ├── 经济法.md
│   │   │   │   ├── 网络安全.md
│   │   │   │   ├── 网络犯罪.md
│   │   │   │   ├── 罪刑法定.md
│   │   │   │   ├── 自然法.md
│   │   │   │   ├── 著作权.md
│   │   │   │   ├── 行政处罚.md
│   │   │   │   ├── 行政法.md
│   │   │   │   ├── 行政行为.md
│   │   │   │   ├── 行政许可.md
│   │   │   │   ├── 规制.md
│   │   │   │   ├── 规制俘获.md
│   │   │   │   ├── 证据法.md
│   │   │   │   ├── 诉讼.md
│   │   │   │   ├── 透明度.md
│   │   │   │   ├── 金融监管.md
│   │   │   │   ├── 问责.md
│   │   │   │   ├── 陪审制度.md
│   │   │   │   ├── 隐私权.md
│   │   │   │   └── 风险规制.md
│   │   │   ├── 90个科技与社会概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 专家信任.md
│   │   │   │   ├── 专家治国.md
│   │   │   │   ├── 主导设计.md
│   │   │   │   ├── 互操作性.md
│   │   │   │   ├── 人体增强.md
│   │   │   │   ├── 人工智能对齐.md
│   │   │   │   ├── 人工物的政治.md
│   │   │   │   ├── 价值敏感性设计.md
│   │   │   │   ├── 伪科学.md
│   │   │   │   ├── 公民科学.md
│   │   │   │   ├── 军民两用技术.md
│   │   │   │   ├── 创客运动.md
│   │   │   │   ├── 包容性设计.md
│   │   │   │   ├── 卢德主义.md
│   │   │   │   ├── 参与式设计.md
│   │   │   │   ├── 发明.md
│   │   │   │   ├── 同侪生产.md
│   │   │   │   ├── 同行评议.md
│   │   │   │   ├── 图灵测试.md
│   │   │   │   ├── 基因技术.md
│   │   │   │   ├── 基础设施.md
│   │   │   │   ├── 大分流.md
│   │   │   │   ├── 实验室研究.md
│   │   │   │   ├── 实验科学.md
│   │   │   │   ├── 工业革命.md
│   │   │   │   ├── 巴斯德象限.md
│   │   │   │   ├── 开放科学.md
│   │   │   │   ├── 开源文化.md
│   │   │   │   ├── 性别与技术.md
│   │   │   │   ├── 意外后果.md
│   │   │   │   ├── 批判性设计.md
│   │   │   │   ├── 技术传播.md
│   │   │   │   ├── 技术决定论.md
│   │   │   │   ├── 技术反弹.md
│   │   │   │   ├── 技术垄断.md
│   │   │   │   ├── 技术奇点.md
│   │   │   │   ├── 技术想象.md
│   │   │   │   ├── 技术的民主化.md
│   │   │   │   ├── 技术的边界.md
│   │   │   │   ├── 技术系统.md
│   │   │   │   ├── 技术评估.md
│   │   │   │   ├── 技术轨迹.md
│   │   │   │   ├── 技术追赶.md
│   │   │   │   ├── 摩尔定律.md
│   │   │   │   ├── 数字劳动.md
│   │   │   │   ├── 数字身份.md
│   │   │   │   ├── 数字遗产.md
│   │   │   │   ├── 数字鸿沟.md
│   │   │   │   ├── 时空压缩.md
│   │   │   │   ├── 智慧城市.md
│   │   │   │   ├── 李约瑟问题.md
│   │   │   │   ├── 标准战争.md
│   │   │   │   ├── 正常事故.md
│   │   │   │   ├── 注意力经济.md
│   │   │   │   ├── 测量.md
│   │   │   │   ├── 深度伪造.md
│   │   │   │   ├── 电子废弃物.md
│   │   │   │   ├── 监控社会.md
│   │   │   │   ├── 知识公地.md
│   │   │   │   ├── 社会加速.md
│   │   │   │   ├── 社会建构论.md
│   │   │   │   ├── 福特主义.md
│   │   │   │   ├── 科学争议.md
│   │   │   │   ├── 科学知识社会学.md
│   │   │   │   ├── 科学素养.md
│   │   │   │   ├── 科学计量.md
│   │   │   │   ├── 科学革命.md
│   │   │   │   ├── 科技与社会.md
│   │   │   │   ├── 科技素养.md
│   │   │   │   ├── 科林格里奇困境.md
│   │   │   │   ├── 端到端原则.md
│   │   │   │   ├── 算法公平.md
│   │   │   │   ├── 维修权.md
│   │   │   │   ├── 绿色技术.md
│   │   │   │   ├── 网络中立.md
│   │   │   │   ├── 能源民主.md
│   │   │   │   ├── 能源转型.md
│   │   │   │   ├── 脑机接口.md
│   │   │   │   ├── 行动者网络理论.md
│   │   │   │   ├── 解决方案主义.md
│   │   │   │   ├── 计划报废.md
│   │   │   │   ├── 赛博格.md
│   │   │   │   ├── 通用目的技术.md
│   │   │   │   ├── 量化自我.md
│   │   │   │   ├── 集体智慧.md
│   │   │   │   ├── 风险社会.md
│   │   │   │   ├── 黑客文化.md
│   │   │   │   ├── 黑箱.md
│   │   │   │   ├── 默会知识.md
│   │   │   │   └── 默顿规范.md
│   │   │   ├── 90个经济学概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 中央银行.md
│   │   │   │   ├── 交易成本.md
│   │   │   │   ├── 产权.md
│   │   │   │   ├── 人力资本.md
│   │   │   │   ├── 价格机制.md
│   │   │   │   ├── 价格歧视.md
│   │   │   │   ├── 企业.md
│   │   │   │   ├── 供给.md
│   │   │   │   ├── 信号发送.md
│   │   │   │   ├── 信息不对称.md
│   │   │   │   ├── 偏好.md
│   │   │   │   ├── 全球价值链.md
│   │   │   │   ├── 全要素生产率.md
│   │   │   │   ├── 公共物品.md
│   │   │   │   ├── 公地悲剧.md
│   │   │   │   ├── 分工.md
│   │   │   │   ├── 创新.md
│   │   │   │   ├── 创造性破坏.md
│   │   │   │   ├── 利润.md
│   │   │   │   ├── 利率.md
│   │   │   │   ├── 前景理论.md
│   │   │   │   ├── 助推.md
│   │   │   │   ├── 博弈论.md
│   │   │   │   ├── 反垄断.md
│   │   │   │   ├── 囚徒困境.md
│   │   │   │   ├── 国内生产总值.md
│   │   │   │   ├── 垄断.md
│   │   │   │   ├── 基尼系数.md
│   │   │   │   ├── 外部效应.md
│   │   │   │   ├── 失业.md
│   │   │   │   ├── 委托代理.md
│   │   │   │   ├── 完全竞争.md
│   │   │   │   ├── 寡头.md
│   │   │   │   ├── 寻租.md
│   │   │   │   ├── 市场均衡.md
│   │   │   │   ├── 市场失灵.md
│   │   │   │   ├── 帕累托最优.md
│   │   │   │   ├── 平台经济.md
│   │   │   │   ├── 弹性.md
│   │   │   │   ├── 成本.md
│   │   │   │   ├── 技术性失业.md
│   │   │   │   ├── 拍卖.md
│   │   │   │   ├── 损失厌恶.md
│   │   │   │   ├── 搭便车问题.md
│   │   │   │   ├── 收入分配.md
│   │   │   │   ├── 效用.md
│   │   │   │   ├── 数据要素.md
│   │   │   │   ├── 有效市场假说.md
│   │   │   │   ├── 有限理性.md
│   │   │   │   ├── 机会成本.md
│   │   │   │   ├── 机制设计.md
│   │   │   │   ├── 权衡取舍.md
│   │   │   │   ├── 比较优势.md
│   │   │   │   ├── 汇率.md
│   │   │   │   ├── 沉没成本.md
│   │   │   │   ├── 消费者剩余.md
│   │   │   │   ├── 激励.md
│   │   │   │   ├── 生产函数.md
│   │   │   │   ├── 生产者剩余.md
│   │   │   │   ├── 看不见的手.md
│   │   │   │   ├── 知识产权.md
│   │   │   │   ├── 科斯定理.md
│   │   │   │   ├── 稀缺性.md
│   │   │   │   ├── 系统性风险.md
│   │   │   │   ├── 纳什均衡.md
│   │   │   │   ├── 经济人假设.md
│   │   │   │   ├── 经济周期.md
│   │   │   │   ├── 经济增长.md
│   │   │   │   ├── 经济学.md
│   │   │   │   ├── 经济学的边界.md
│   │   │   │   ├── 网络效应.md
│   │   │   │   ├── 自然垄断.md
│   │   │   │   ├── 自由贸易与保护主义.md
│   │   │   │   ├── 行为经济学.md
│   │   │   │   ├── 财政政策.md
│   │   │   │   ├── 货币.md
│   │   │   │   ├── 货币政策.md
│   │   │   │   ├── 贫困陷阱.md
│   │   │   │   ├── 资产泡沫.md
│   │   │   │   ├── 路径依赖.md
│   │   │   │   ├── 边际分析.md
│   │   │   │   ├── 边际成本.md
│   │   │   │   ├── 边际效用递减.md
│   │   │   │   ├── 逆向选择.md
│   │   │   │   ├── 通货膨胀.md
│   │   │   │   ├── 道德风险.md
│   │   │   │   ├── 重复博弈.md
│   │   │   │   ├── 零边际成本.md
│   │   │   │   ├── 需求.md
│   │   │   │   └── 风险分散.md
│   │   │   ├── Building-Personal-Advantage-Inventory.md
│   │   │   ├── Chunk-Based-Speaking.md
│   │   │   ├── Concept-Compression-Pack.md
│   │   │   ├── Eliminate-Weak-Language--legacy.md
│   │   │   ├── Feedback-Driven-Job-Search-System.md
│   │   │   ├── Growth-Mindset-in-Job-Search.md
│   │   │   ├── Input-to-Output-Conversion-Loop.md
│   │   │   ├── Knowledge-Distillation-Entropy.md
│   │   │   ├── Knowledge-Refinement-Modes.md
│   │   │   ├── Lexical-Chunk-System.md
│   │   │   ├── Meta-Cognition-Through-Dialogue.md
│   │   │   ├── MOC (Map of Content).md
│   │   │   ├── MOC-Concepts.md
│   │   │   ├── Note-Classification-Matrix.md
│   │   │   ├── Oral-Fluency-First-Principles.md
│   │   │   ├── Question-as-Cognitive-Mirror.md
│   │   │   ├── Rejection-as-Mismatch.md
│   │   │   ├── Resume-Version-Strategy.md
│   │   │   ├── Semantic-Compression.md
│   │   │   ├── Seven-Questions-Self-Awareness-Framework.md
│   │   │   ├── Topic-Extension-Technique.md
│   │   │   ├── Version-Number-Thinking-in-Career.md
│   │   │   ├── 卡片盒笔记法.md
│   │   │   ├── 双链.md
│   │   │   ├── 品味.md
│   │   │   ├── 涌现.md
│   │   │   ├── 系统化.md
│   │   │   └── 系统思维.md
│   │   ├── Dashboard/  [7 files]
│   │   │   ├── 00_Capture.md
│   │   │   ├── 01_Inbox.md
│   │   │   ├── 02_Recent.md
│   │   │   ├── 03_Tasks.md
│   │   │   ├── 04_Projects.md
│   │   │   ├── 05_Journals.md
│   │   │   └── 06_Health.md
│   │   ├── DataBase/  [5 files]
│   │   │   └── BASE/  [5 files]
│   │   │       ├── 上月笔记.base
│   │   │       ├── 本周笔记.base
│   │   │       ├── 本日笔记.base
│   │   │       ├── 本月笔记.base
│   │   │       └── 近3日笔记.base
│   │   ├── Dataview/  [17 files]
│   │   │   ├── Dataview查询指南.md
│   │   │   ├── Dataview错误处理最佳实践.md
│   │   │   ├── Obsidian内置字段完全指南.md
│   │   │   ├── README-索引.md
│   │   │   ├── Weekly-Monitor.md
│   │   │   ├── 人物索引.md
│   │   │   ├── 修复总结-dur函数替代relative.md
│   │   │   ├── 字段速查表.md
│   │   │   ├── 工作管理仪表板.md
│   │   │   ├── 工具索引.md
│   │   │   ├── 总览仪表板.md
│   │   │   ├── 排除特定目录的查询.md
│   │   │   ├── 日期函数替代方案.md
│   │   │   ├── 研究笔记索引.md
│   │   │   ├── 诊断测试.md
│   │   │   ├── 阅读进度仪表板.md
│   │   │   └── 项目追踪仪表板.md
│   │   ├── Excalidraw/  [29 files]
│   │   │   ├── Attachments/  [7 files]
│   │   │   │   ├── 4e6956f0490cea4338d1f1ce312db7c3.jpg
│   │   │   │   ├── dd718916fa98209c.png
│   │   │   │   ├── Pasted-Image-20260520143044_864.png
│   │   │   │   ├── Pasted-Image-20260520143448_617.png
│   │   │   │   ├── Pasted-Image-20260520182535_556.png
│   │   │   │   ├── Pasted-Image-20260520194535_836.png
│   │   │   │   └── Pasted-Image-20260520212109_051.png
│   │   │   ├── Scripts/  [20 files]
│   │   │   ├── Drawing-2026-05-20-14.16.03.excalidraw.md
│   │   │   └── Template.excalidraw.md
│   │   ├── HTML/  [12 files]
│   │   │   ├── AI_Model_Benchmark_Presentation.html
│   │   │   ├── daodejing_ai_principles.html
│   │   │   ├── ielts-register-pairs.html
│   │   │   ├── ielts_antonyms_100.html
│   │   │   ├── ielts_pronunciation_six_points.html
│   │   │   ├── ielts_speaking_mastery_framework.html
│   │   │   ├── intj_entp_personality_analysis.html
│   │   │   ├── Linus-创作者访谈核心笔记.html
│   │   │   ├── Linus-创作者访谈核心笔记2.html
│   │   │   ├── marp_vs_slides_comparison.html
│   │   │   ├── PptxGenJS使用说明.html
│   │   │   └── PptxGenJS使用说明2.html
│   │   ├── methods/  [4 files]
│   │   │   ├── Dialogue-as-Cognitive-Tool.md
│   │   │   ├── External-Perspective-in-Self-Reflection.md
│   │   │   ├── Five-Layer-Oral-Training-Framework.md
│   │   │   └── Shadowing-and-Retelling-Method.md
│   │   ├── OKF/  [56 files]
│   │   │   ├── 00_okf_bundle_index.md
│   │   │   ├── concept_01_extended_mind.md
│   │   │   ├── concept_02_descartian_doubt.md
│   │   │   ├── concept_03_adlerian_restatement.md
│   │   │   ├── concept_04_augustinian_self_reflection.md
│   │   │   ├── concept_05_comprehensible_input.md
│   │   │   ├── concept_06_physiological_language_training.md
│   │   │   ├── concept_07_language_parent.md
│   │   │   ├── concept_08_direct_image_connection.md
│   │   │   ├── concept_09_explicit_values.md
│   │   │   ├── concept_10_moral_uncertainty.md
│   │   │   ├── concept_11_dual_use_risk.md
│   │   │   ├── concept_12_reflective_simulation.md
│   │   │   ├── concept_13_cognitive_flexibility.md
│   │   │   ├── concept_14_macro_and_deep_inquiry.md
│   │   │   ├── concept_15_empathetic_communication.md
│   │   │   ├── concept_16_strategic_silence.md
│   │   │   ├── concept_17_vulnerability_driven_growth.md
│   │   │   ├── concept_18_active_internalization.md
│   │   │   ├── concept_19_unfiltered_collection.md
│   │   │   ├── concept_20_behavioral_auditing.md
│   │   │   ├── concept_21_note_imperfection.md
│   │   │   ├── concept_22_implicit_standard_reflection.md
│   │   │   ├── concept_23_explicit_codebase_rules.md
│   │   │   ├── concept_24_proactive_proposal.md
│   │   │   ├── concept_25_structured_density_control.md
│   │   │   ├── concept_26_continuous_assessment.md
│   │   │   ├── concept_27_summative_assessment.md
│   │   │   ├── concept_28_natural_communication.md
│   │   │   ├── concept_29_error_rate_control.md
│   │   │   ├── concept_30_zero_point_reframing.md
│   │   │   ├── concept_31_anti_dependency_magnet.md
│   │   │   ├── concept_32_ghost_phase_dark_energy.md
│   │   │   ├── concept_33_machiavellian_grace.md
│   │   │   ├── concept_34_skill_stack_arbitrage.md
│   │   │   ├── concept_35_time_arbitrage_leverage.md
│   │   │   ├── concept_36_personal_corporation.md
│   │   │   ├── concept_37_market_painpoint_pricing.md
│   │   │   ├── concept_38_deep_work_information_diet.md
│   │   │   ├── concept_39_multidimensional_register.md
│   │   │   ├── concept_40_bibers_register_framework.md
│   │   │   ├── concept_41_register_contamination.md
│   │   │   ├── Knowledge-and-Experience.md
│   │   │   ├── OKF-agent来源.md
│   │   │   ├── playbook_01_philosopher_journal.md
│   │   │   ├── playbook_02_language_acquisition.md
│   │   │   ├── playbook_03_ethical_decision_making.md
│   │   │   ├── playbook_04_intelligent_communication.md
│   │   │   ├── playbook_05_14_philosophers.md
│   │   │   ├── playbook_06_ai_coding_prompts.md
│   │   │   ├── playbook_07_assessment_design.md
│   │   │   ├── playbook_08_ielts_exam_hacking.md
│   │   │   ├── playbook_09_zero_support_protocol.md
│   │   │   ├── playbook_10_economic_productivity.md
│   │   │   ├── playbook_11_register_segregation.md
│   │   │   └── Raction-and-Feedback.md
│   │   ├── QuickRef/  [6 files]
│   │   │   ├── Codex-TUI-Keymap-速查.md
│   │   │   ├── Coding-命令速查.md
│   │   │   ├── English-Expression-速查.md
│   │   │   ├── IELTS-Speaking-速查.md
│   │   │   ├── IELTS-Writing-速查.md
│   │   │   └── Prompt-速查.md
│   │   └── MOC-Wiki.md
│   ├── 90_Attachments/  [9 files]
│   │   ├── auckland-voyage.zip
│   │   ├── Browse (1 of 42 cards selected)_25-05-08_13-16_0.png
│   │   ├── home.jpg
│   │   ├── Pasted image 20260714224303.png
│   │   ├── Pasted image 20260714224445.png
│   │   ├── Pasted image 20260714225118.png
│   │   ├── Pasted image 20260714225253.png
│   │   ├── Pasted image 20260808162717.png
│   │   └── Pasted image 20260822210736.png
│   └── 99_Meta/  [62 files]
│       ├── archive/  [2 files]
│       │   ├── Karpathy-LLM-Wiki-Conversion-SOP-draft-v1.0.md
│       │   └── Knowledge-Explosion-Report-2026-06-29-English-Speaking.md
│       ├── guidelines/  [12 files]
│       │   ├── Area-Overview-Creation-Guide.md
│       │   ├── Conversion-Workflow-Guide.md
│       │   ├── Full-Batch-Conversion-Plan.md
│       │   ├── Karpathy-LLM-Wiki-Conversion-SOP.md
│       │   ├── Knowledge-Explosion-Constraints.md
│       │   ├── Knowledge-Explosion-Report-Template.md
│       │   ├── Knowledge-Explosion-Workflow.md
│       │   ├── MOC-Maintenance-Guide.md
│       │   ├── Note-to-Wiki-Pipeline.md
│       │   ├── Wiki-Note-Quality-Checklist.md
│       │   ├── Wiki-Page-Type-Guide.md
│       │   └── Wiki-Version-Management.md
│       ├── handoff/  [2 files]
│       │   ├── _模板.md
│       │   └── 雅思真题测试训练-handoff.md
│       ├── quickref/  [2 files]
│       │   ├── B2-High-Frequency-Chunks.md
│       │   └── Resume-Adaptation-Guide-for-40s-Engineer.md
│       ├── reports/  [2 files]
│       │   ├── README.md
│       │   └── Repository-Improvement-Report.md
│       ├── scripts/  [19 files]
│       │   ├── create_dashboard.sh
│       │   ├── find-orphans.py
│       │   ├── gen_vault_tree.py
│       │   ├── generate-batch-list.sh
│       │   ├── merge_wiki_into_raw.py
│       │   ├── monthly_maintenance.sh
│       │   ├── README.md
│       │   ├── step4_merge.sh
│       │   ├── step5_properties.sh
│       │   ├── step6_journal_and_moc.sh
│       │   ├── step7_cleanup.sh
│       │   ├── step7b_inbox_and_archive.sh
│       │   ├── triage_inbox.sh
│       │   ├── update-moc.py
│       │   ├── update-tracker.sh
│       │   ├── vault-tree.cmd
│       │   ├── vault_audit.py
│       │   ├── weekly_maintenance.ps1
│       │   └── weekly_maintenance.sh
│       ├── skills/  [7 files]
│       │   ├── 2026-08-07-Kimi Widget.md
│       │   ├── CHANGELOG.md
│       │   ├── conversion-agent.skill.md
│       │   ├── multi-type-conversion.skill.md
│       │   ├── page-type-decision.skill.md
│       │   ├── README.md
│       │   └── wiki-conversion.skill.md
│       ├── Specs/  [1 files]
│       │   └── 雅思主题训练单元生成规范（Spec）.md
│       ├── tracking/  [1 files]
│       │   └── Conversion-Tracker.md
│       ├── 01-Inbox目录结构.md
│       ├── 2026-08-04-daily-ielts-speaking-design.md
│       ├── Architecture.md
│       ├── Changelog.md
│       ├── Final-Structure-Guide.md
│       ├── flashcard_design_guide.md
│       ├── MOC-Meta.md
│       ├── MOC-Thinking.md
│       ├── Onboarding.md
│       ├── pathtree.txt
│       ├── regenerate-mocs.sh
│       ├── SCHEMA.md
│       ├── 目录结构说明.md
│       └── 知识库定期维护操作指导书.md
├── .git
├── .gitattributes
├── .gitignore
├── .gitmessage
├── .gitmodules
├── .markdownlint.json
├── AGENTS.md
├── AI-Agent-Tips-Batch-02.md
├── BBC听力.md
├── CLAUDE.md
├── Dashboard++.md
├── HOME.md
├── Maker Zero学习笔记.md
├── ME.md
└── 暗时间阅读笔记.md
```

---

## 2. 完整目录（含文件名，全深度）

```text
├── 01_Inbox/  [48 files]
│   ├── 朱墨/  [6 files]
│   │   ├── 2026-09-02-意义建构的三维心智模型：符号学、语义学与语用学.md
│   │   ├── ai-writing-prompt.md
│   │   ├── SKILL-oil-tone.md
│   │   ├── 国乒成长系统研究与认知升级笔记-朱墨.md
│   │   ├── 国乒成长系统认知升级：25核心理论双语韵律口诀.md
│   │   └── 当体育成为学校的名片.md
│   ├── 2026-08-27-通用型12核心问题.md
│   ├── 2026-08-29-AP English与IELTS比较.md
│   ├── 2026-09-02-合奏交响搜索关键词.md
│   ├── 2026-09-02-哲学史前置基础.md
│   ├── 2026-09-02-当代的塞壬之歌.md
│   ├── 2026-09-03-ASD-STE100 对写作和口语的主要好处（按优先级）.md
│   ├── 2026-09-03-理工科的哲学起步：90 个必须先弄懂的概念.md
│   ├── 2026-09-13-何谓史诗.md
│   ├── 2026-09-13-日记.md
│   ├── 2026-09-14-Vim中必要的记忆.md
│   ├── 2026-09-14-口语构词.md
│   ├── 2026-09-15-elegant的核心感觉.md
│   ├── 2026-09-15-复杂性隔离.md
│   ├── 2026-09-15-故障笔记.md
│   ├── 2026-09-15-故障笔记评审.md
│   ├── 2026-09-16-去AI味.md
│   ├── 2026-09-16-日记与写作中的逐层下探.md
│   ├── 2026-11-04-Ai学习过程中的隐形曲线.md
│   ├── 2026-11-04-人人都能快速建造的时代如何脱颖而出.md
│   ├── 2026-11-04-沟通是分水岭.md
│   ├── 2026-11-04.md
│   ├── _Index_of_01_Inbox.md
│   ├── code review.md
│   ├── Github Live Trending.md
│   ├── How to read a book 1.md
│   ├── How to read a book.md
│   ├── Intellectual history 思想史.md
│   ├── Sales_New_Hire_Handbook_EN_Complete_V1.md
│   ├── SP优质范文 1.md
│   ├── SP优质范文.md
│   ├── The Economist 精读提示词.md
│   ├── 元小说.md
│   ├── 卡片式.md
│   ├── 合集命名与内容流转规范.md
│   ├── 复合词和固定搭配.md
│   ├── 外贸行业前景分析.md
│   ├── 我在X时犯过的7个愚蠢错误.md
│   ├── 手抄三篇对话 1.md
│   ├── 手抄三篇对话.md
│   ├── 株洲科能外贸销售准备.md
│   ├── 短交传训练材料.md
│   └── 通用型12核心问题AI示范.md
├── copilot/  [310 files]
│   ├── copilot-conversations/  [36 files]
│   │   ├── 20260614_112358_IELTS_Speaking_Note_Optimization.md
│   │   ├── 20260614_121701_```json___title_提示词设计评估与迭代建议,_summary_用户希望对其.md
│   │   ├── 20260617_151556_Failed_Quiz_Generation.md
│   │   ├── 20260618_130309_Convert_the_following_Obsidian_Markdown_note_into_a_single_Open.md
│   │   ├── 20260619_095423_A-level_Note_Metadata_Generation.md
│   │   ├── 20260624_133440_Cognitive_Seed_Phrases_in_Knowledge.md
│   │   ├── 20260626_151231_记忆、行动与沟通价值.md
│   │   ├── 20260626_175657_钢铸论点应用与好处.md
│   │   ├── 20260629_231732_Sparring_and_Peer_Feedback.md
│   │   ├── 20260630_113005_Bilingual_Wiki_Concept_Teaching.md
│   │   ├── 20260702_125838_50音图练习教材.md
│   │   ├── 20260708_102815_Graduate_Shorthand_Lecture_Notes.md
│   │   ├── 20260708_155718_Connected_Emotion_Note.md
│   │   ├── 20260708_163433_Systematization_Wiki_Concept_Note.md
│   │   ├── 20260708_165502___title_北美研究生论文风格建议,_summary_用户希望根据现有笔记.md
│   │   ├── 20260708_181745_英文口语训练朗读稿.md
│   │   ├── 20260709_004449_笔记优化：精炼与深度.md
│   │   ├── 20260709_165325_低成本品味提升指南.md
│   │   ├── 20260710_131755_Bibliography构词解释.md
│   │   ├── 20260711_135156_信息素养.md
│   │   ├── 20260713_103628_意象概念解析与主题关联.md
│   │   ├── 20260715_162256_代码笔记标注规范.md
│   │   ├── 20260719_234540_Optimizing_Workflows_with_Claude.md
│   │   ├── 20260721_122344_笔记提示词创作.md
│   │   ├── 20260724_190238_西方经典名著核心解读.md
│   │   ├── 20260725_204715_语篇分析Wiki概念笔记.md
│   │   ├── 20260728_140624_高价值快捷调用.md
│   │   ├── 20260728_145548_API_Quota_Exceeded_Error.md
│   │   ├── 20260728_153247_```json___title_了解个人现状,_summary_用户希望将其个人助理了解.md
│   │   ├── 20260729_151045_询问当前模型.md
│   │   ├── 20260730_202114_Status_Update_and_Reusable_Expressions.md
│   │   ├── 20260731_154330_Persona擅长与不足分析.md
│   │   ├── 20260806_202432_Common_Mispronounced_Words_for_Foreigners.md
│   │   ├── 20260826_220949_Clearer_Direct_Version_Request.md
│   │   ├── agent__20260827_001536_最近半个月的笔记进行总结性回顾._给出下一步的指导意.md
│   │   └── agent__20260827_115121_第_1_步_·_单元_2_Part_2_复述（Bilibili_创作者题）.md
│   ├── copilot-custom-prompts/  [230 files]
│   │   ├── Data-Analysis/  [3 files]
│   │   │   ├── DA-manictime今日活动日志分析.md
│   │   │   ├── DA-NPL语义分析.md
│   │   │   └── DA-对文件夹进行语义分析.md
│   │   ├── Knowledge/  [39 files]
│   │   │   ├── KM-10%核心要素识别.md
│   │   │   ├── KM-200字卡片笔记.md
│   │   │   ├── KM-4D笔记重构助手.md
│   │   │   ├── KM-Canvas笔记生成器.md
│   │   │   ├── KM-For-High-IQ-one-screen-summary.md
│   │   │   ├── KM-TL;DR-summary.md
│   │   │   ├── KM-Zettelkasten卡片生成器.md
│   │   │   ├── KM-Zettelkasten洞见笔记.md
│   │   │   ├── KM-Zettelkasten英文卡片生成器.md
│   │   │   ├── KM-万能笔记重构引擎.md
│   │   │   ├── KM-专业笔记优化助手.md
│   │   │   ├── KM-作者认知与方法论审阅者.md
│   │   │   ├── KM-全能知识精炼大师.md
│   │   │   ├── KM-关键概念提取与应用路径分析.md
│   │   │   ├── KM-可复用的知识单元风格改写.md
│   │   │   ├── KM-大纲格式结构化笔记.md
│   │   │   ├── KM-学术情报分析师.md
│   │   │   ├── KM-心智模型原子笔记.md
│   │   │   ├── KM-快速内容价值评估.md
│   │   │   ├── KM-思维导图大纲.md
│   │   │   ├── KM-深度研读与学术分析助手.md
│   │   │   ├── KM-独立理解重构.md
│   │   │   ├── KM-知识产品设计师.md
│   │   │   ├── KM-知识图谱构建分析师.md
│   │   │   ├── KM-知识探索蓝图生成器.md
│   │   │   ├── KM-知识爆破手.md
│   │   │   ├── KM-知识解构.md
│   │   │   ├── KM-笔记反向工程分析师.md
│   │   │   ├── KM-笔记核心要点速览.md
│   │   │   ├── KM-笔记模块化正交设计原则.md
│   │   │   ├── KM-笔记结构化处理器.md
│   │   │   ├── KM-笔记降熵重构.md
│   │   │   ├── KM-语义建模与知识工程专家.md
│   │   │   ├── KM-费曼与第一性原理笔记精简.md
│   │   │   ├── KM-资深文本挖掘与知识管理专家.md
│   │   │   ├── KM-跨学科审核校对.md
│   │   │   ├── KM-长青笔记重构器.md
│   │   │   ├── KM-高效学习卡片生成器.md
│   │   │   └── KM-高级学术研究与分析系统.md
│   │   ├── Learning/  [13 files]
│   │   │   ├── LR-Anki闪卡生成器和知识萃取专家_Flashcards插件版.md
│   │   │   ├── LR-FQA反复提问选择题.md
│   │   │   ├── LR-FQA反复提问间隔复习版.md
│   │   │   ├── LR-Obsidian2Anki题目生成.md
│   │   │   ├── LR-个体发展刻意练习理论.md
│   │   │   ├── LR-南科大每日三技能点.md
│   │   │   ├── LR-如何有效地学习和传授知识.md
│   │   │   ├── LR-案例驱动学习系统.md
│   │   │   ├── LR-深度复盘私人教练.md
│   │   │   ├── LR-科学记忆阅读法助手.md
│   │   │   ├── LR-记忆增强专家.md
│   │   │   ├── LR-记忆测验选择与论述.md
│   │   │   └── LR-费曼学习法教学专家.md
│   │   ├── Meta/  [6 files]
│   │   │   ├── META-Cheat-Sheet.md
│   │   │   ├── META-CoT增强版系统提示词.md
│   │   │   ├── META-Master-Prompt逆向工程提示词生成器.md
│   │   │   ├── META-ReAct-AI执行代理.md
│   │   │   ├── META-多Agent自适应内容生成.md
│   │   │   └── META-提示词工程综合工具包.md
│   │   ├── MISC/  [6 files]
│   │   │   ├── MISC-Google-Calendar日历生成器.md
│   │   │   ├── MISC-Next-Step.md
│   │   │   ├── MISC-Notion-AI主要功能提示词合集.md
│   │   │   ├── MISC-PracticalExample.md
│   │   │   ├── MISC-TodoList.md
│   │   │   └── MISC-极简版.md
│   │   ├── Role-Play/  [28 files]
│   │   │   ├── RL-AI诤友.md
│   │   │   ├── RL-Brian-Kernighan-AI助手.md
│   │   │   ├── RL-C-level知识架构顾问.md
│   │   │   ├── RL-life-coach.md
│   │   │   ├── RL-Lisa知识渴望助理.md
│   │   │   ├── RL-OReilly传奇技术编辑.md
│   │   │   ├── RL-Role_CEO沉浸式模拟版.md
│   │   │   ├── RL-Role_心理医生.md
│   │   │   ├── RL-Role_网站设计顾问.md
│   │   │   ├── RL-Role_资深全栈架构师.md
│   │   │   ├── RL-Role_运动教练.md
│   │   │   ├── RL-Steve-Jobs-Storyteller.md
│   │   │   ├── RL-web-design-consultant.md
│   │   │   ├── RL-一页法则战略顾问.md
│   │   │   ├── RL-交互式探索者Lisa.md
│   │   │   ├── RL-可配置沟通助理.md
│   │   │   ├── RL-心理认知助手.md
│   │   │   ├── RL-狐狸博士教师型AI.md
│   │   │   ├── RL-独立开发者兼产品创意.md
│   │   │   ├── RL-知识架构师笔记深度重构与升华.md
│   │   │   ├── RL-知识架构顾问Fits-in核查.md
│   │   │   ├── RL-硅谷技术布道师.md
│   │   │   ├── RL-跨界策略顾问模式.md
│   │   │   ├── RL-领域专家.md
│   │   │   ├── RL-首席战略架构师.md
│   │   │   ├── RL-首席技术专家.md
│   │   │   ├── RL-首席智库专家.md
│   │   │   └── RL-香港DSE顶流补习名师.md
│   │   ├── Tech-Dev/  [18 files]
│   │   │   ├── TD-AI精英学院课程页面开发规范.md
│   │   │   ├── TD-Alias-系统基础设施栈.md
│   │   │   ├── TD-HTML页面生成与排版优化.md
│   │   │   ├── TD-LFSP风格AI助手.md
│   │   │   ├── TD-Mermaid实体关系图.md
│   │   │   ├── TD-PRD全链路分析与设计.md
│   │   │   ├── TD-python之禅三原则.md
│   │   │   ├── TD-Top1%程序员视角与逻辑.md
│   │   │   ├── TD-上下文工程专家.md
│   │   │   ├── TD-产品经理式问题解决方案.md
│   │   │   ├── TD-代码审查专家.md
│   │   │   ├── TD-代码解释.md
│   │   │   ├── TD-快速理解代码的实战提示词.md
│   │   │   ├── TD-技术术语表构建器.md
│   │   │   ├── TD-技术知识萃取专家.md
│   │   │   ├── TD-深度系统架构师.md
│   │   │   ├── TD-系统架构演进.md
│   │   │   └── TD-自动化方案设计助手.md
│   │   ├── Thinking/  [55 files]
│   │   │   ├── TH-04推理扩展.md
│   │   │   ├── TH-Compare&Contrast.md
│   │   │   ├── TH-debate辩论性分析.md
│   │   │   ├── TH-DIKW金字塔模型.md
│   │   │   ├── TH-Hierarchy-is-everything.md
│   │   │   ├── TH-PALC结构分析器.md
│   │   │   ├── TH-PERE元认知引擎.md
│   │   │   ├── TH-ROI重构.md
│   │   │   ├── TH-SCQRA提问框架.md
│   │   │   ├── TH-ToT策略优化.md
│   │   │   ├── TH-三阶思考.md
│   │   │   ├── TH-两阶段聚焦工作流.md
│   │   │   ├── TH-严谨解释助手附推理过程.md
│   │   │   ├── TH-主题追问问题生成器.md
│   │   │   ├── TH-二八定律实用主义.md
│   │   │   ├── TH-交互式苏格拉底诘问引擎.md
│   │   │   ├── TH-任务分解专家.md
│   │   │   ├── TH-保罗格雷厄姆PG视角.md
│   │   │   ├── TH-借助经验使抽象概念可感知.md
│   │   │   ├── TH-决策科学顾问.md
│   │   │   ├── TH-升维思考.md
│   │   │   ├── TH-图式思考.md
│   │   │   ├── TH-基于CIS架构的ToT扩展.md
│   │   │   ├── TH-复杂性分析分层抽象.md
│   │   │   ├── TH-多维度追问框架.md
│   │   │   ├── TH-审视者角度更清晰高效.md
│   │   │   ├── TH-工程学思维通用提示词.md
│   │   │   ├── TH-建模分析.md
│   │   │   ├── TH-归纳推理引擎.md
│   │   │   ├── TH-思想精炼与重塑.md
│   │   │   ├── TH-抽象层次分析器.md
│   │   │   ├── TH-明确意图沟通价值与可维护.md
│   │   │   ├── TH-条件性反射提问.md
│   │   │   ├── TH-概念剖析机.md
│   │   │   ├── TH-模式调用Plan-then-Execution.md
│   │   │   ├── TH-求实型问题分析助手.md
│   │   │   ├── TH-洞见提取器.md
│   │   │   ├── TH-深度思考引路人.md
│   │   │   ├── TH-深度提问并Wiki回答.md
│   │   │   ├── TH-清晰度架构师.md
│   │   │   ├── TH-第一性原理思考者.md
│   │   │   ├── TH-策略结晶采集器.md
│   │   │   ├── TH-系统化提问.md
│   │   │   ├── TH-系统思考架构师.md
│   │   │   ├── TH-结构化思维专家.md
│   │   │   ├── TH-结构化拆解能力Task-Graph建模.md
│   │   │   ├── TH-苏菲式认知重构元提示词.md
│   │   │   ├── TH-认知审计员.md
│   │   │   ├── TH-认知降噪专家.md
│   │   │   ├── TH-论题与结论.md
│   │   │   ├── TH-证伪分析提示词.md
│   │   │   ├── TH-费曼第一原理排除法.md
│   │   │   ├── TH-退后提示Step-back-Prompting.md
│   │   │   ├── TH-通用思维模式元认知式提问.md
│   │   │   └── TH-逻辑审计与批判性思维综合工具.md
│   │   ├── Writing/  [18 files]
│   │   │   ├── WR-AI-writing-tutor.md
│   │   │   ├── WR-DSE高分写作风格改写.md
│   │   │   ├── WR-empirical-evidence风格重写.md
│   │   │   ├── WR-GRE英文写作大师.md
│   │   │   ├── WR-IELTS-style-essay.md
│   │   │   ├── WR-Roast-writing-and-feedback.md
│   │   │   ├── WR-Role_完型填空生成.md
│   │   │   ├── WR-spoken-English-teacher.md
│   │   │   ├── WR-Storyteller.md
│   │   │   ├── WR-storyteller结构化故事生成引擎.md
│   │   │   ├── WR-一句话论文.md
│   │   │   ├── WR-引入名人名言.md
│   │   │   ├── WR-文本视觉优化专家.md
│   │   │   ├── WR-极简主义技术文档专家.md
│   │   │   ├── WR-深度文本架构师.md
│   │   │   ├── WR-清晰化表达.md
│   │   │   ├── WR-自定义风格写作编辑.md
│   │   │   └── WR-英文严谨性表达理论框架.md
│   │   ├── _Index_of_copilot-custom-prompts.md
│   │   ├── Clip Web Page.md
│   │   ├── Clip YouTube Transcript.md
│   │   ├── Copilot提示词分类索引.md
│   │   ├── Dataview查询模板.md
│   │   ├── Emojify.md
│   │   ├── enhanced-prompt.md
│   │   ├── Explain like I am 5.md
│   │   ├── Fix grammar and spelling.md
│   │   ├── FSRS增强版Anki抽认卡生成器.md
│   │   ├── Generate glossary.md
│   │   ├── Generate table of contents.md
│   │   ├── Make longer.md
│   │   ├── Make shorter.md
│   │   ├── Make-AI-response-sounds-more-human-like.md
│   │   ├── MOC_写作表达类提示词.md
│   │   ├── MOC_学习记忆类提示词.md
│   │   ├── MOC_思维框架类提示词.md
│   │   ├── MOC_技术开发类提示词.md
│   │   ├── MOC_知识管理类提示词.md
│   │   ├── MOC_角色扮演类提示词.md
│   │   ├── prompt_usage_tracker.md
│   │   ├── README.md
│   │   ├── Remove URLs.md
│   │   ├── Rewrite as tweet thread.md
│   │   ├── Rewrite as tweet.md
│   │   ├── simple-but-clear-English.md
│   │   ├── Simplify.md
│   │   ├── Summarize.md
│   │   ├── Teacher.md
│   │   ├── Translate to Chinese.md
│   │   ├── 个人助理 agent assistant.md
│   │   ├── 为当前笔记生成Properties.md
│   │   ├── 动词短语生成器.md
│   │   ├── 助记.md
│   │   ├── 四瑕八冥九蠹核查改进之法.md
│   │   ├── 快速问答生成(Anki格式可选).md
│   │   ├── 提升回答质量.md
│   │   ├── 提示词快捷调用.md
│   │   ├── 提示词质量评估标准.md
│   │   ├── 认知与传播专家.md
│   │   ├── 雅思8.5口语语料生成规则.md
│   │   ├── 雅思官方标准的完整口语套题.md
│   │   └── 雅思高分素材提取器.md
│   └── skills/  [44 files]
│       ├── copilot-fetch-x/  [4 files]
│       │   ├── fetch-x.cmd
│       │   ├── fetch-x.ps1
│       │   ├── fetch-x.sh
│       │   └── SKILL.md
│       ├── copilot-web-fetch/  [4 files]
│       │   ├── SKILL.md
│       │   ├── web-fetch.cmd
│       │   ├── web-fetch.ps1
│       │   └── web-fetch.sh
│       ├── copilot-web-search/  [4 files]
│       │   ├── SKILL.md
│       │   ├── web-search.cmd
│       │   ├── web-search.ps1
│       │   └── web-search.sh
│       ├── copilot-youtube-transcript/  [4 files]
│       │   ├── SKILL.md
│       │   ├── youtube-transcript.cmd
│       │   ├── youtube-transcript.ps1
│       │   └── youtube-transcript.sh
│       ├── json-canvas/  [3 files]
│       │   ├── references/  [1 files]
│       │   │   └── EXAMPLES.md
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── miyo-parse/  [3 files]
│       │   ├── miyo-parse.cmd
│       │   ├── miyo-parse.sh
│       │   └── SKILL.md
│       ├── miyo-search/  [3 files]
│       │   ├── miyo-search.cmd
│       │   ├── miyo-search.sh
│       │   └── SKILL.md
│       ├── obsidian-bases/  [4 files]
│       │   ├── references/  [2 files]
│       │   │   ├── EXAMPLES.md
│       │   │   └── FUNCTIONS_REFERENCE.md
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── obsidian-cli/  [2 files]
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── obsidian-markdown/  [5 files]
│       │   ├── references/  [3 files]
│       │   │   ├── CALLOUTS.md
│       │   │   ├── EMBEDS.md
│       │   │   └── PROPERTIES.md
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── openartifacts-publish/  [7 files]
│       │   ├── themes/  [2 files]
│       │   │   ├── _Index_of_themes.md
│       │   │   └── research-memo.md
│       │   ├── _Index_of_openartifacts-publish.md
│       │   ├── openartifacts-publish.cmd
│       │   ├── openartifacts-publish.ps1
│       │   ├── openartifacts-publish.sh
│       │   └── SKILL.md
│       └── _Index_of_skills.md
├── raw/  [1889 files]
│   ├── 01_Projects/  [331 files]
│   │   ├── Anki-Cards/  [2 files]
│   │   │   ├── IELTS-Super-Cards-The-Harvard-Edition.md
│   │   │   └── 从LLM历史中提取高价值内容0530_雅思口语超级卡.md
│   │   ├── Codex/  [1 files]
│   │   │   └── obsidianDoc26整体目录结构.md
│   │   ├── Decision-Profile/  [21 files]
│   │   │   ├── Cards/  [2 files]
│   │   │   │   ├── .gitkeep
│   │   │   │   └── 2026-08-03-决策-雅思口语系统升级.md
│   │   │   ├── Paradigms/  [15 files]
│   │   │   │   ├── 00-Paradigm-Index.md
│   │   │   │   ├── 10-10-10.md
│   │   │   │   ├── asymmetric-payoff.md
│   │   │   │   ├── believability-weighting.md
│   │   │   │   ├── circle-of-competence.md
│   │   │   │   ├── claim-evidence.md
│   │   │   │   ├── energy-check.md
│   │   │   │   ├── expected-value.md
│   │   │   │   ├── Future-Expansion.md
│   │   │   │   ├── inversion.md
│   │   │   │   ├── opportunity-cost.md
│   │   │   │   ├── pre-mortem.md
│   │   │   │   ├── problem-framing.md
│   │   │   │   ├── regret-minimization.md
│   │   │   │   └── second-level-thinking.md
│   │   │   ├── Templates/  [1 files]
│   │   │   │   └── Decision-Card.md
│   │   │   ├── MOC-Decision-Profile.md
│   │   │   ├── Profile.md
│   │   │   └── README.md
│   │   ├── IELTS-Prep/  [291 files]
│   │   │   ├── General/  [31 files]
│   │   │   │   ├── 2026-07-21英语口语技术债.md
│   │   │   │   ├── C1-Proposal-or-Report.md
│   │   │   │   ├── CAE备考策略.md
│   │   │   │   ├── Enrichment-Program（拓展课程）.md
│   │   │   │   ├── Learn-Claude-Code-Agent-Teams和-Worktree-+-Task-Isolation是递进关系.md
│   │   │   │   ├── shareAI-labKode-Agent-Kode-Agent-—-Design-for-post-human-workflows.-One-unit-agent-for-every-human-&-computer-task.md
│   │   │   │   ├── The-secret-to-concentration---How-to-increase-your-attention-span--DW-Documentary.md
│   │   │   │   ├── 付费机构的雅思口语训练方法.md
│   │   │   │   ├── 内部评分标准.md
│   │   │   │   ├── 口语与写作中的铁证（TA,-CC,-GRA三方面评分）.md
│   │   │   │   ├── 口语技术债针对性训练材料.md
│   │   │   │   ├── 口语高分的底层逻辑.md
│   │   │   │   ├── 可复用提示词-雅思真题级材料生成.md
│   │   │   │   ├── 可识别Gap.md
│   │   │   │   ├── 听说读写高杠杆行动.md
│   │   │   │   ├── 娱乐雅思-纪录片.md
│   │   │   │   ├── 承认不确定：高级别考生的秘密武器.md
│   │   │   │   ├── 数字极简主义的阶级性.md
│   │   │   │   ├── 欧美英语考试.md
│   │   │   │   ├── 真题天天练选题.md
│   │   │   │   ├── 纽约客雅思可用示例_奖励不简化的人.md
│   │   │   │   ├── 终身学习的口号与实际困境.md
│   │   │   │   ├── 结构本身就是高分信号.md
│   │   │   │   ├── 训练包样例-2026-08-04-图书馆与智慧城市.md
│   │   │   │   ├── 雅思8分实录.md
│   │   │   │   ├── 雅思考官Agent设计native-like-phrasing.md
│   │   │   │   ├── 雅思范文.md
│   │   │   │   ├── 雅思表达分水岭.md
│   │   │   │   ├── 雅思评估标准.md
│   │   │   │   ├── 雅思语言维度全景.md
│   │   │   │   └── 高区分度词汇.md
│   │   │   ├── Grammar/  [8 files]
│   │   │   │   ├── 中国考生易错.md
│   │   │   │   ├── 中式语法盲区.md
│   │   │   │   ├── 句式多样性实例.md
│   │   │   │   ├── 名词化实用详解.md
│   │   │   │   ├── 态度标记.md
│   │   │   │   ├── 虚拟语气.md
│   │   │   │   ├── 让句法替你完成一半的论证.md
│   │   │   │   └── 连贯与衔接.md
│   │   │   ├── IELTS-7.5/  [117 files]
│   │   │   │   ├── learning-records/  [3 files]
│   │   │   │   │   ├── 0001-initial-state.md
│   │   │   │   │   ├── 0002-course-full-generated.md
│   │   │   │   │   └── 0003-materials-library-generated.md
│   │   │   │   ├── lessons/  [11 files]
│   │   │   │   │   ├── 0001-diagnostic.html
│   │   │   │   │   ├── 0002-connected-speech.html
│   │   │   │   │   ├── 0003-speaking-part1.html
│   │   │   │   │   ├── 0004-speaking-part2.html
│   │   │   │   │   ├── 0005-speaking-part3.html
│   │   │   │   │   ├── 0006-listening-section12.html
│   │   │   │   │   ├── 0007-listening-paraphrase.html
│   │   │   │   │   ├── 0008-listening-section34.html
│   │   │   │   │   ├── 0009-speaking-pronunciation.html
│   │   │   │   │   ├── 0010-speaking-part2-mastery.html
│   │   │   │   │   └── 0011-mock-exam-sprint.html
│   │   │   │   ├── materials/  [96 files]
│   │   │   │   │   ├── 留学/  [30 files]
│   │   │   │   │   │   ├── 01-学业与专业/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 02-校园生活与教师/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 03-住宿与家乡/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 04-兴趣与休闲/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 05-出行与旅行/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   └── 06-科技与数字生活/  [5 files]
│   │   │   │   │   │       ├── 01-核心词汇与搭配.md
│   │   │   │   │   │       ├── 02-part1-问题与思路.md
│   │   │   │   │   │       ├── 03-part2-话题卡素材.md
│   │   │   │   │   │       ├── 04-part3-论证语料.md
│   │   │   │   │   │       └── README.md
│   │   │   │   │   ├── 移民工作/  [30 files]
│   │   │   │   │   │   ├── 01-工作与职业/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 02-职场与同事/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 03-移民动机与新生活/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 04-社会融入与社区/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 05-健康与生活方式/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   └── 06-环境与社会议题/  [5 files]
│   │   │   │   │   │       ├── 01-核心词汇与搭配.md
│   │   │   │   │   │       ├── 02-part1-问题与思路.md
│   │   │   │   │   │       ├── 03-part2-话题卡素材.md
│   │   │   │   │   │       ├── 04-part3-论证语料.md
│   │   │   │   │   │       └── README.md
│   │   │   │   │   ├── 通用/  [35 files]
│   │   │   │   │   │   ├── 01-人物与关系/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 02-经历与故事/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 03-地点与空间/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 04-物品与活动/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 05-动物与宠物/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   ├── 06-艺术与创造力/  [5 files]
│   │   │   │   │   │   │   ├── 01-核心词汇与搭配.md
│   │   │   │   │   │   │   ├── 02-part1-问题与思路.md
│   │   │   │   │   │   │   ├── 03-part2-话题卡素材.md
│   │   │   │   │   │   │   ├── 04-part3-论证语料.md
│   │   │   │   │   │   │   └── README.md
│   │   │   │   │   │   └── 07-节日与庆典/  [5 files]
│   │   │   │   │   │       ├── 01-核心词汇与搭配.md
│   │   │   │   │   │       ├── 02-part1-问题与思路.md
│   │   │   │   │   │       ├── 03-part2-话题卡素材.md
│   │   │   │   │   │       ├── 04-part3-论证语料.md
│   │   │   │   │   │       └── README.md
│   │   │   │   │   └── 00-使用指南.md
│   │   │   │   ├── GLOSSARY.md
│   │   │   │   ├── materials-plan.md
│   │   │   │   ├── MISSION.md
│   │   │   │   ├── NOTES.md
│   │   │   │   ├── plan.md
│   │   │   │   ├── README.md
│   │   │   │   └── RESOURCES.md
│   │   │   ├── Listening/  [3 files]
│   │   │   │   ├── 听力中容易出错的词.md
│   │   │   │   ├── 适合快速提升听力的美剧.md
│   │   │   │   └── 雅思听力高效训练模式.md
│   │   │   ├── Reading/  [25 files]
│   │   │   │   ├── Attachments/  [2 files]
│   │   │   │   │   ├── Pasted-image-20260514184102.png
│   │   │   │   │   └── Pasted-image-20260514184450.png
│   │   │   │   ├── 5-Surprising-Ways-to-Speak-English-Fluently.md
│   │   │   │   ├── Cambridge-C1-Advanced-English-Podcast-he-Truth-About-British-Education-EP9.md
│   │   │   │   ├── Extract-Phrases.md
│   │   │   │   ├── Extract-the-transition-sentences-and-phrases-that-connect-ideas.md
│   │   │   │   ├── flight_attendant_english_oral_materials.md
│   │   │   │   ├── Have-Better-Conversations-The-S.E.A.-Small-Talk-Method.md
│   │   │   │   ├── how-to-get-fluent.md
│   │   │   │   ├── How-to-go-from-B1-to-C2-without-the-pain!.md
│   │   │   │   ├── Lead-in-transition-openings.md
│   │   │   │   ├── make-audiences-feel-it.md
│   │   │   │   ├── Natural-English-Playbook.md
│   │   │   │   ├── One-Exercise-to-10X-Your-Speaking.md
│   │   │   │   ├── Phrase网站.md
│   │   │   │   ├── rephrase示例.md
│   │   │   │   ├── We-don’t-use-that-very-often_结论越快越聪明.md
│   │   │   │   ├── Xspy留学.md
│   │   │   │   ├── Youtbe频道转Rss链接.md
│   │   │   │   ├── 专攻-雅思阅读类型分析与核心技巧.md
│   │   │   │   ├── 英语世界的粗鄙行为.md
│   │   │   │   ├── 雅思口语中的go-to-answer.md
│   │   │   │   ├── 雅思口语考试范文集中背诵.md
│   │   │   │   ├── 雅思阅读符号标注及对应题型.md
│   │   │   │   └── 雅思阅读考点逆向分析_精英预判.md
│   │   │   ├── Speaking/  [74 files]
│   │   │   │   ├── 2026-06-03IELTS-官方评分指标解读.md
│   │   │   │   ├── 2026年1-4月口语神奇题库.md
│   │   │   │   ├── 8+替换词.md
│   │   │   │   ├── agent记忆的四种类型.md
│   │   │   │   ├── Are-you-interested-in-learning-to-cook-new-dishes.md
│   │   │   │   ├── Book-found-useful.md
│   │   │   │   ├── Describe-a-problem-in-your-community-that-you-would-like-to-solve.md
│   │   │   │   ├── Do-you-enjoy-reading.md
│   │   │   │   ├── Do-you-enjoy-travelling.md
│   │   │   │   ├── Do-you-have-a-daily-exercise-routine.md
│   │   │   │   ├── Do-you-live-in-a-house-or-an-apartment.md
│   │   │   │   ├── Do-you-prefer-branded-or-unbranded-products.md
│   │   │   │   ├── Do-you-think-diet-and-health-are-closely-connected.md
│   │   │   │   ├── Do-you-think-it-is-important-to-have-hobbies.md
│   │   │   │   ├── Do-you-think-you-will-move-in-the-future.md
│   │   │   │   ├── Do-you-work-or-are-you-a-student.md
│   │   │   │   ├── Golden-nugget-sentences.md
│   │   │   │   ├── How-do-you-organise-your-time.md
│   │   │   │   ├── How-do-you-usually-wind-down-at-the-end-of-the-day.md
│   │   │   │   ├── Issacson句子迷.md
│   │   │   │   ├── M0-基线模考-2026-08-04.md
│   │   │   │   ├── Part-1优劣比对.md
│   │   │   │   ├── part1对应笔记.md
│   │   │   │   ├── Part2与Part3的关系.md
│   │   │   │   ├── Pronunciation-drill.md
│   │   │   │   ├── Rephrase_从无聊主题到有深度.md
│   │   │   │   ├── What-do-you-do-in-your-free-time.md
│   │   │   │   ├── What-do-you-enjoy-most-about-your-studies.md
│   │   │   │   ├── What-do-you-find-most-challenging-about-your-job-or-studies.md
│   │   │   │   ├── What-do-you-like-about-your-hometown.md
│   │   │   │   ├── What-do-you-usually-do-on-public-holidays.md
│   │   │   │   ├── What-hobbies-do-you-have.md
│   │   │   │   ├── What-is-your-favourite-food.md
│   │   │   │   ├── What-kind-of-neighbourhood-do-you-live-in.md
│   │   │   │   ├── What-skills-do-you-think-are-most-important-for-your-future-career.md
│   │   │   │   ├── What-time-do-you-usually-wake-up.md
│   │   │   │   ├── Where-are-you-from-originally.md
│   │   │   │   ├── Which-platforms-do-you-use.md
│   │   │   │   ├── Would-you-like-to-live-in-another-country.md
│   │   │   │   ├── 万能高分句式.md
│   │   │   │   ├── 判断力与复杂决策.md
│   │   │   │   ├── 口语或听力逐句分析点评.md
│   │   │   │   ├── 口语流利度第一性原理.md
│   │   │   │   ├── 口语训练分支README.md
│   │   │   │   ├── 口语训练包.md
│   │   │   │   ├── 口语训练系统-原则与里程碑.md
│   │   │   │   ├── 口语评价六维对照表_稳定连贯细腻可理解.md
│   │   │   │   ├── 口语错题本.md
│   │   │   │   ├── 好奇心与持续学习.md
│   │   │   │   ├── 提示词自动生成范文.md
│   │   │   │   ├── 改写分析-雅思8+口语改写规则.md
│   │   │   │   ├── 每日口语笔记.md
│   │   │   │   ├── 每日口语训练日志-2026-08-04.md
│   │   │   │   ├── 每日进步计分卡-2026-08-04.md
│   │   │   │   ├── 系统思维看待雅思口语能力提升.md
│   │   │   │   ├── 纽约客听力体验管理.md
│   │   │   │   ├── 纽约客风格.md
│   │   │   │   ├── 美剧对于雅思口语提升的分析比较.md
│   │   │   │   ├── 脱口秀中的起承转折与角色成长.md
│   │   │   │   ├── 艾学雅思必背口语词汇.md
│   │   │   │   ├── 英语人格系统（English-Cognitive-Persona）.md
│   │   │   │   ├── 表达升级.md
│   │   │   │   ├── 语料库.md
│   │   │   │   ├── 适合雅思口语的小说.md
│   │   │   │   ├── 雅思8+稳定输出系统.md
│   │   │   │   ├── 雅思口语10篇_Part2&3.md
│   │   │   │   ├── 雅思口语360篇_Part1.md
│   │   │   │   ├── 雅思口语Part3实用表达库.md
│   │   │   │   ├── 雅思口语Part3速查卡.md
│   │   │   │   ├── 雅思口语三部分风格比较.md
│   │   │   │   ├── 雅思口语高价值内容.md
│   │   │   │   ├── 雅思高分口语力场分析.md
│   │   │   │   ├── 零工经济工作.md
│   │   │   │   └── 高频串题通用框架库.md
│   │   │   ├── Vocabulary/  [9 files]
│   │   │   │   ├── 100个全球知名旅游城市.md
│   │   │   │   ├── 100个高频且发音易错的名词.md
│   │   │   │   ├── 100种非入门级日常高频果蔬&食材.md
│   │   │   │   ├── 100组雅思近义词替换实例.md
│   │   │   │   ├── BBCLearningEnglish主题词同义替换.md
│   │   │   │   ├── 雅思主题场景及对应素材.md
│   │   │   │   ├── 雅思口语vs写作替换词100组.md
│   │   │   │   ├── 雅思精确性对照表.md
│   │   │   │   └── 雅思高频错误搭配对照表.md
│   │   │   ├── Writing/  [23 files]
│   │   │   │   ├── 100组观点辩论_论点库.md
│   │   │   │   ├── AI-generated-art-and-music-challenges-the-definition-of-human-creativity.md
│   │   │   │   ├── Artificial-intelligence.md
│   │   │   │   ├── Essay流派分析.md
│   │   │   │   ├── GRE北美范文大全.md
│   │   │   │   ├── Online-education-can-never-fully-replace-traditional-classroom-learning.md
│   │   │   │   ├── Online-influencers-have-a-greater-impact-on-young-people-than-traditional-role-models.md
│   │   │   │   ├── People-are-becoming-overly-dependent-on-technology-in-their-daily-lives.md
│   │   │   │   ├── Robots-and-automation-are-causing-widespread-unemployment.md
│   │   │   │   ├── Social-media-has-done-more-harm-than-good-to-modern-society.md
│   │   │   │   ├── Space-exploration-is-a-waste-of-money-that-could-be-better-spent-on-Earths-problems.md
│   │   │   │   ├── YOU-LEARN-BY-WRITING.md
│   │   │   │   ├── 写作策略.md
│   │   │   │   ├── 写作风险.md
│   │   │   │   ├── 可抄可改写作句库.md
│   │   │   │   ├── 纽约客写作风格.md
│   │   │   │   ├── 英式学术话语体系.md
│   │   │   │   ├── 雅思写作360篇.md
│   │   │   │   ├── 雅思写作Task2句型详解.md
│   │   │   │   ├── 雅思写作Task2实战手册.md
│   │   │   │   ├── 雅思写作Task2速查卡.md
│   │   │   │   ├── 雅思写作Task2高级句型库.md
│   │   │   │   └── 雅思备考「100-20-5」执行模板.md
│   │   │   └── MOC-IELTS.md
│   │   ├── Software-Dev/  [6 files]
│   │   │   ├── 2026-08-05-代码模型训练数据集.md
│   │   │   ├── 2026-09-14-WGPU知识流图草案.md
│   │   │   ├── manim_ppt_full_plan.md
│   │   │   ├── MOC-Software-Dev.md
│   │   │   ├── 如何通过高质量数据集系统学习.md
│   │   │   └── 学习软件开发的工具推荐清单.md
│   │   ├── Speech/  [1 files]
│   │   │   └── 雅典学院演讲稿.md
│   │   ├── 道德经/  [7 files]
│   │   │   ├── Be-unforgettable-to-be-valuable.md
│   │   │   ├── MOC-道德经.md
│   │   │   ├── 为学日益知常曰明.md
│   │   │   ├── 塔勒布式认知笔记.md
│   │   │   ├── 知人者智自知者明.md
│   │   │   ├── 道德经框架.md
│   │   │   └── 道德经认知杠杆.md
│   │   ├── 微服务架构迁移项目.md
│   │   └── 算法.md
│   ├── 02_Areas/  [334 files]
│   │   ├── Atomic/  [61 files]
│   │   │   ├── Agent 应按触发条件动态路由到最匹配的技能画像.md
│   │   │   ├── Agent 技能路由 主索引.md
│   │   │   ├── Harness把确定性逻辑交给代码、把推理拆成极简专职Prompt.md
│   │   │   ├── Harness框架可归四类且类别比具体产品更持久.md
│   │   │   ├── Harness让代码掌控制权、LLM降级为循环内推理算子.md
│   │   │   ├── Harness运行时按状态记忆与观察动态组装Prompt.md
│   │   │   ├── LLM 与 Agentic 工程 主索引.md
│   │   │   ├── LLM应用按基础Prompt到高级Prompt到Agentic Harness三阶段叠加演进.md
│   │   │   ├── Prompt工程是微观指令设计、Agentic Harness是宏观控制外骨骼.md
│   │   │   ├── 三行滤网协议.md
│   │   │   ├── 两分钟启动与状态保持.md
│   │   │   ├── 优秀程序员的差距常在基础工具的熟练运用而非语言算法.md
│   │   │   ├── 判断性知识是经验压缩后的快速判断而非神秘直觉.md
│   │   │   ├── 功能降维与黑箱化.md
│   │   │   ├── 十类技能揭示的认知工作类型与维度.md
│   │   │   ├── 单目录加反向链接阈值.md
│   │   │   ├── 压缩为直觉单元.md
│   │   │   ├── 口语材料应用 Full Frame Prompt 三库并按自动化晋级.md
│   │   │   ├── 口语流利度来自整体提取的高频语块而非单词拼装.md
│   │   │   ├── 口语训练应三阶段撤支架：全码可见到隐藏全码句到清空全码库.md
│   │   │   ├── 口语训练应照全码到简码逐步撤支架.md
│   │   │   ├── 口语语块应按意义到结构到声音到实战四层逐层撤提示.md
│   │   │   ├── 启动延迟的隐形成本.md
│   │   │   ├── 基础工具与可编程环境 主索引.md
│   │   │   ├── 基础工具原则同样适用于研究写作等任何知识生产.md
│   │   │   ├── 基础工具可归三组主功能：固化保存与处理组合与验证定位.md
│   │   │   ├── 好的第二大脑不仅收集信息更要记录采纳舍弃与上下文绑定判断.md
│   │   │   ├── 存放决策的摩擦系数.md
│   │   │   ├── 季度减法冲刺.md
│   │   │   ├── 孤岛笔记的零溢出效应.md
│   │   │   ├── 学Harness须吃透四机制：控制循环、状态持久化、工具沙箱、错误自愈.md
│   │   │   ├── 对熟练工具的三种误读：追工具只学CLI让工具代想.md
│   │   │   ├── 强制三元出链与母节点先行.md
│   │   │   ├── 强制复述与句法内化.md
│   │   │   ├── 微习惯的物理封装.md
│   │   │   ├── 情境依赖检索.md
│   │   │   ├── 我的判断层让第二大脑从信息收藏变为可复用的判断记录.md
│   │   │   ├── 技能画像由人设触发条件输入上下文输出风格四要素构成.md
│   │   │   ├── 无高质量Prompt则Harness失精度、无Harness则Prompt有上限.md
│   │   │   ├── 显性知识是文档规则事实、默会知识是行动依赖的隐性模型.md
│   │   │   ├── 每日独白与迭代频率.md
│   │   │   ├── 用六问模板把默会感觉转为可观察判断标准.md
│   │   │   ├── 程序性知识可部分写成指南但真正掌握靠观察模仿反馈.md
│   │   │   ├── 精英优势来自环境与网络而非天赋且换环境未必有效.md
│   │   │   ├── 精英学术环境传递的七类默会知识.md
│   │   │   ├── 精英感是隐蔽的默认前提而非外在符号.md
│   │   │   ├── 练口语别只练简码也别永远留全码（先显性后自动化）.md
│   │   │   ├── 组合语法冗余.md
│   │   │   ├── 结构涌现优先于预设.md
│   │   │   ├── 英语分类记忆的检索失败.md
│   │   │   ├── 英语口语训练 主索引.md
│   │   │   ├── 虚假熟悉度陷阱.md
│   │   │   ├── 认知工作流外化与封装复盘.md
│   │   │   ├── 认知带宽审计.md
│   │   │   ├── 让工作环境本身可被编程组合复用.md
│   │   │   ├── 语境切换损耗.md
│   │   │   ├── 输入法六类元素可逐层映射成口语训练拆解模板.md
│   │   │   ├── 部门化房间逻辑.md
│   │   │   ├── 静态存储与动态引擎之辨.md
│   │   │   ├── 骨架 I was going to X but I ended up Y 可演示全码到清空全路径.md
│   │   │   └── 默会知识与知识管理 主索引.md
│   │   ├── Career/  [43 files]
│   │   │   ├── 2026-07-26-利益相关者视角表达.md
│   │   │   ├── 2026-07-28-科技企业基因流派.md
│   │   │   ├── A-level-是什么.md
│   │   │   ├── Advantage-of-Doing-Both-Design-&-Dev.md
│   │   │   ├── AI时代优秀人员的素质.md
│   │   │   ├── Area-Career.md
│   │   │   ├── Brutally-Honest-Advice-for-People-Moving-to-Australia-in-2026.md
│   │   │   ├── Career-Management-Skills.md
│   │   │   ├── COMPLETE-Guide-Finding-a-Job-in-Australia-&-Australian-Work-Life.md
│   │   │   ├── Future-Skills.md
│   │   │   ├── How-do-we-create-an-AI-workplace-of-the-future-in-which-humans-still-matter.md
│   │   │   ├── I-picked-up-skills-just-by-watching-and-trying.md
│   │   │   ├── Learn-in-public-工作即学习.md
│   │   │   ├── London.md
│   │   │   ├── Meta-habits.md
│   │   │   ├── MOC-Career.md
│   │   │   ├── New-York.md
│   │   │   ├── PhD-Dissertation-Research-Framework.md
│   │   │   ├── productive-resistance.md
│   │   │   ├── Temasek-Holdings.md
│   │   │   ├── 个人优势库存.md
│   │   │   ├── 个人能力识别与风格重构.md
│   │   │   ├── 从中级迈向高级.md
│   │   │   ├── 信任度建立指南.md
│   │   │   ├── 剑桥式学习计划.md
│   │   │   ├── 权衡一：准确性 vs. 流利度.md
│   │   │   ├── 权衡三：地道表达 vs. 表达精度.md
│   │   │   ├── 权衡二：完美架构 vs. 交付速度.md
│   │   │   ├── 权衡五：刻意练习 vs. 沉浸式实战.md
│   │   │   ├── 权衡四：抽象优雅 vs. 可维护性.md
│   │   │   ├── 社交-hack-术语中英对照.md
│   │   │   ├── 约束条件下的目标压缩.md
│   │   │   ├── 罗素大学集团（Russell-Group）.md
│   │   │   ├── 美企沟通黄金准则.md
│   │   │   ├── 职业人脉.md
│   │   │   ├── 自反周期的执行成本与回报.md
│   │   │   ├── 自反迫使约束识别.md
│   │   │   ├── 行为面试.md
│   │   │   ├── 贪婪学习模式中的效用稀释.md
│   │   │   ├── 边界清晰性分析.md
│   │   │   ├── 速记版-Mid-to-Senior Transition & Strategic Trade-offs.md
│   │   │   ├── 零和注意力下选择放弃的阈值.md
│   │   │   └── 项目影响力.md
│   │   ├── Coding/  [57 files]
│   │   │   ├── 2026-07-09-What a loop is.md
│   │   │   ├── 2026-07-14.md
│   │   │   ├── 2026-07-20-leetcode.md
│   │   │   ├── 2026-07-30-Claude Code插件安装使用.md
│   │   │   ├── 2026-07-30-Github互动指标和赛道.md
│   │   │   ├── 2026-08-07-模型能力边界测试.md
│   │   │   ├── 2026-08-08-大模型选型参照.md
│   │   │   ├── 2026-08-10-打补丁而非Fork提交PR.md
│   │   │   ├── 2026-08-13-系统设计知识的操作系统.md
│   │   │   ├── 2026-08-14-CLAUDE.md概述.md
│   │   │   ├── 2026-08-14-Codex中的钩子Hooks使用.md
│   │   │   ├── 2026-08-14-MCP的建议安装范围.md
│   │   │   ├── 2026-08-18-Long Horizon Harness.md
│   │   │   ├── 2026-08-21-Output Style.md
│   │   │   ├── 37signals-and-Omarchy.md
│   │   │   ├── Agentic Architecture.md
│   │   │   ├── Boris-Cherny编程变革与行业未来.md
│   │   │   ├── C++零成本抽象原则.md
│   │   │   ├── Comprehensive-Analysis-of-rathole-org-rathole.md
│   │   │   ├── Empirical-evidence.md
│   │   │   ├── Git-Best-Practices.md
│   │   │   ├── How-I-Actually-Use-Opencode-As-A-Senior-Engineer.md
│   │   │   ├── Karpathy模式中的index.md说明.md
│   │   │   ├── LazyVim配置教学.md
│   │   │   ├── Learn-Claudecode.md
│   │   │   ├── Linux-roadmap.md
│   │   │   ├── Linux工具集.md
│   │   │   ├── Loki-mode自动化开发模式.md
│   │   │   ├── Make-a-dense-technical-spec-feel-alive-and-embodied,-not-just-parseable.md
│   │   │   ├── MCP Obsidian 工具列表.md
│   │   │   ├── MOC-Coding.md
│   │   │   ├── My-2025-Neovim-+-Tmux-Workflow-As-A-DevOps-Engineer.md
│   │   │   ├── Odin编程语言.md
│   │   │   ├── Omarchy快捷指令.md
│   │   │   ├── openclaw可能重启的原因分析.md
│   │   │   ├── OS迁移方案-Omarchy-3-Technical-Operation-Guide-for-Engineers.md
│   │   │   ├── python-performance-optimization.md
│   │   │   ├── Python同步异步框架选择.md
│   │   │   ├── Staff-Engineer必经之路.md
│   │   │   ├── The-Future-of-Rust.md
│   │   │   ├── Tmux操作.md
│   │   │   ├── Tmux的display-popup.md
│   │   │   ├── Ubuntu经验平滑迁移到Arch.md
│   │   │   ├── WebSocket实时通信功能实现.md
│   │   │   ├── 全栈开发feature四个阶段.md
│   │   │   ├── 分布式系统要比其他领域更难.md
│   │   │   ├── 动态规划.md
│   │   │   ├── 在web-crawler中运用asyncio.md
│   │   │   ├── 大规模开发流程2026-03-07.md
│   │   │   ├── 当前CC已安装skill名称.md
│   │   │   ├── 数据工程中pipeline.md
│   │   │   ├── 某仓库readme.md
│   │   │   ├── 标准化worktree创建流程.md
│   │   │   ├── 用python生成代码演示动画.md
│   │   │   ├── 第十一章：批处理.md
│   │   │   ├── 系统设计四大领域.md
│   │   │   └── 读生产级代码、学习顶级工程师的决策.md
│   │   ├── English/  [52 files]
│   │   │   ├── Expression/  [19 files]
│   │   │   │   ├── Aim-to-make-200-mistakes-a-day.md
│   │   │   │   ├── Eliminate-Weak-Language.md
│   │   │   │   ├── Generic-Verbs-泛泛动词.md
│   │   │   │   ├── How-to-make-yourself-impressive-instead-of-clear.md
│   │   │   │   ├── How-to-Speak-So-That-People-Want-to-Listen.md
│   │   │   │   ├── Lexical-Chunk.md
│   │   │   │   ├── StarTrek台词-lexical-chunks.md
│   │   │   │   ├── 从交谈中引申话题.md
│   │   │   │   ├── 动词短语为王.md
│   │   │   │   ├── 动词短语加常用表达.md
│   │   │   │   ├── 反义词训练.md
│   │   │   │   ├── 定声线收文案.md
│   │   │   │   ├── 最小语言单元Track-every-step.md
│   │   │   │   ├── 纽约vs伦敦语言风格对比.md
│   │   │   │   ├── 纽约客_既聪明又诚实的气质.md
│   │   │   │   ├── 翁家翌访谈-WhynotTV-关键可模仿点.md
│   │   │   │   ├── 聪明且诚实表达示例.md
│   │   │   │   ├── 英美顶级名校论文风格差异.md
│   │   │   │   └── 融合词练习材料_10组高频连读句.md
│   │   │   ├── Pronunciation/  [1 files]
│   │   │   │   └── 英国口音分布与RP模型.md
│   │   │   ├── Style-Register/  [8 files]
│   │   │   │   ├── Blunt-vs.-Native.md
│   │   │   │   ├── Smart-people-learn-languages-differently.md
│   │   │   │   ├── Stand-up-comedy.md
│   │   │   │   ├── 李立群语言风格档案.md
│   │   │   │   ├── 生硬变自然.md
│   │   │   │   ├── 纽约客口语和书面语标准差异_建造论证与还原经验.md
│   │   │   │   ├── 雅思场景下的风格选择(写作).md
│   │   │   │   └── 雅思场景下的风格选择(口语).md
│   │   │   ├── TED-Extraction/  [5 files]
│   │   │   │   ├── TED-taskaways.md
│   │   │   │   ├── TED-Topics.md
│   │   │   │   ├── TED精妙表达提取-How-to-mobilize-healthier-communities.md
│   │   │   │   ├── TED精妙表达提取-Techlonogy.md
│   │   │   │   └── 从TED官网演讲提取Tier2精确表达.md
│   │   │   ├── 2026-07-25-修辞与修辞格.md
│   │   │   ├── 2026-07-26-雅思写作精简流程.md
│   │   │   ├── 2026-08-03.md
│   │   │   ├── 2026-08-19-27000词汇阅读笔记.md
│   │   │   ├── 2026-08-26.md
│   │   │   ├── Area-English.md
│   │   │   ├── Make-Yourself-Impressive.md
│   │   │   ├── Minimal-Language-Unit-Tracking.md
│   │   │   ├── MOC-English.md
│   │   │   ├── Verb-Phrase-Mastery.md
│   │   │   ├── 口语提升的第一性原理分析.md
│   │   │   ├── 同声传译训练指南.md
│   │   │   ├── 孤立物理训练.md
│   │   │   ├── 对话录播.md
│   │   │   ├── 英语世界的Top100必备技能.md
│   │   │   ├── 英语世界的Top100必读书单.md
│   │   │   ├── 英语口语MVP5大核心要素.md
│   │   │   ├── 语篇.md
│   │   │   └── 语篇分析.md
│   │   ├── Philosophy/  [30 files]
│   │   │   ├── 2026-07-08-显化流派对比-真空原理与创造空间.md
│   │   │   ├── formative-assessment（形成性评估）.md
│   │   │   ├── IntelliJ-平台成功背后的软件工程哲学.md
│   │   │   ├── MOC-Philosophy.md
│   │   │   ├── Recognizing-emotional-&-behavioral-patterns.md
│   │   │   ├── Steel-man-the-core-argument.md
│   │   │   ├── understand-one-thing.md
│   │   │   ├── Zellij-的设计哲学与Tmux.md
│   │   │   ├── 人类行动系统的三层底座.md
│   │   │   ├── 佛说譬喻经.md
│   │   │   ├── 先Grill设计再细化需求.md
│   │   │   ├── 六项精进.md
│   │   │   ├── 声与痕.md
│   │   │   ├── 夜间技巧.md
│   │   │   ├── 如何建立不求回报的深度连接.md
│   │   │   ├── 存在自身显现.md
│   │   │   ├── 学科底层图谱：跨学科心智模型与第一原理.md
│   │   │   ├── 当下该做的事_控制杂念是修行.md
│   │   │   ├── 情绪的分类.md
│   │   │   ├── 提升心性-不可傲慢与怨恨.md
│   │   │   ├── 提升思考深度的艺术.md
│   │   │   ├── 改过路径.md
│   │   │   ├── 斯多葛主义核心要点助你成为更好的自己.md
│   │   │   ├── 星座参考.md
│   │   │   ├── 茶余客话治学通义.md
│   │   │   ├── 蚁群-超个体组织与社会性昆虫研究.md
│   │   │   ├── 识别卓越：智力与心性的双重标准.md
│   │   │   ├── 野草·希望.md
│   │   │   ├── 难而正确的事.md
│   │   │   └── 非二元觉醒者-心齐之路.md
│   │   ├── PKM/  [87 files]
│   │   │   ├── 2026-07-02-对称性.md
│   │   │   ├── 2026-07-11-自我服务.md
│   │   │   ├── 2026-07-12-第四代时间管理.md
│   │   │   ├── 2026-07-13-启发性策略.md
│   │   │   ├── 2026-07-20-书面愿景角色与目标.md
│   │   │   ├── 2026-07-20-知识漏洞探索.md
│   │   │   ├── 2026-07-24-知识体系基准线框架.md
│   │   │   ├── 2026-07-26-Idea Bank.md
│   │   │   ├── 2026-07-26-Logical Chians.md
│   │   │   ├── 2026-07-26-个人研究型维基.md
│   │   │   ├── 2026-07-28-个人助理阅读计划.md
│   │   │   ├── 2026-08-11-杜蕾斯.md
│   │   │   ├── 2026-08-14-Attention is all you need.md
│   │   │   ├── 2026-08-19-高效论文检索方案.md
│   │   │   ├── 2026-08-22.md
│   │   │   ├── 2026-08-24-哈佛数学分班段位.md
│   │   │   ├── Claude-Code-反思笔记.md
│   │   │   ├── Critical thinking.md
│   │   │   ├── Generating-executive-summary-and-emulating-key-points.md
│   │   │   ├── Gitstar-Ranking---Top-GitHub-users-and-repositories.md
│   │   │   ├── how-i-organise-everthing-in-obsidian.excalidraw.md
│   │   │   ├── How-to-Actually-Make-New-Info-Stick.md
│   │   │   ├── IDE认知理论.md
│   │   │   ├── Journal-vs-Notes.md
│   │   │   ├── L7级技术文档优先级模型.md
│   │   │   ├── MBTI认知功能.md
│   │   │   ├── MIT入学知识底座指南.md
│   │   │   ├── MOC-PKM.md
│   │   │   ├── Obsidian-CLI.md
│   │   │   ├── Obsidian-CLI结合claude-code的用法.md
│   │   │   ├── Obsidian-Stack-视图适用场景.md
│   │   │   ├── Prompt-Engineering-Research-Journal.md
│   │   │   ├── Rethinking-MY-PKM.md
│   │   │   ├── system beat motivation.md
│   │   │   ├── T00压缩模型.md
│   │   │   ├── Tiago-Forte-Pivot-Back.md
│   │   │   ├── What-makes-documentation-good.md
│   │   │   ├── What-not-文档.md
│   │   │   ├── Workspace-笔记时间线.md
│   │   │   ├── Youtube提取提示词持续增强.md
│   │   │   ├── 一句话主张法.md
│   │   │   ├── 个人操作系统-SOP模板日历示例.md
│   │   │   ├── 个人效率.md
│   │   │   ├── 个人立即可用的教育AI实用理念.md
│   │   │   ├── 主动寻求支持.md
│   │   │   ├── 从激励鸡汤转向可复用的认知工具.md
│   │   │   ├── 价值密度优先原则.md
│   │   │   ├── 低价值摩擦.md
│   │   │   ├── 信息素养.md
│   │   │   ├── 全情投入精力管理-北美研究生论文.md
│   │   │   ├── 全美大学首选教材.md
│   │   │   ├── 全面身心重塑指南.md
│   │   │   ├── 写好提示词Prompt.md
│   │   │   ├── 反直觉笔记记录_把内容拆细+减掉上下文.md
│   │   │   ├── 困境中维持上佳表现 (Performance Under Pressure).md
│   │   │   ├── 困境中维持上佳表现 (Performance Under Pressure)解释.md
│   │   │   ├── 如何建立自己的知识底座.md
│   │   │   ├── 如何快速学习一门新技能.md
│   │   │   ├── 如何快速学习日语.md
│   │   │   ├── 如何提升品味.md
│   │   │   ├── 專注的思維.md
│   │   │   ├── 快速恢复行动.md
│   │   │   ├── 思维脑图LEP提要.md
│   │   │   ├── 批判性思维.md
│   │   │   ├── 提出好问题.md
│   │   │   ├── 文档价值金字塔.md
│   │   │   ├── 机场入境日语对话.md
│   │   │   ├── 每周一次的反思.md
│   │   │   ├── 泄露提示词笔记记录.md
│   │   │   ├── 物理笔记本-+-Markdown-笔记-+-极简数字工具.md
│   │   │   ├── 生产力系统构建.excalidraw.md
│   │   │   ├── 知识管理系统.md
│   │   │   ├── 礼貌体动词.md
│   │   │   ├── 策略工具箱.md
│   │   │   ├── 精力管理.md
│   │   │   ├── 精髓与要义.md
│   │   │   ├── 系统化行动.md
│   │   │   ├── 结构分析法拆解长严肃文本.md
│   │   │   ├── 联动的情感.md
│   │   │   ├── 认知偏差-村上春树风格.md
│   │   │   ├── 认知偏差列表.md
│   │   │   ├── 认知熵增管理系统.md
│   │   │   ├── 费曼学习法.md
│   │   │   ├── 费曼式思维模式.md
│   │   │   ├── 问题定义能力.md
│   │   │   ├── 难以完全语言化的认识.md
│   │   │   └── 高非对称性决策.md
│   │   └── transcript/  [4 files]
│   │       ├── 10-things-you-should-NEVER-do-as-an-English-learner!.md
│   │       ├── Dandong_Border_Exploration_Script.md
│   │       ├── IELTS_Speaking_Learning_Guide.md
│   │       └── Visiting-Iraq-in-2026.md
│   ├── 03_Resources/  [184 files]
│   │   ├── Research/  [149 files]
│   │   │   ├── books/  [25 files]
│   │   │   │   ├── Attachments/  [1 files]
│   │   │   │   │   └── Pasted-image-20260318004106.png
│   │   │   │   ├── 2026-07-10-A global history第7版读书笔记.md
│   │   │   │   ├── 2026-07-10-The pragmatic programmer读书笔记.md
│   │   │   │   ├── 2026-07-11- 吴军的谷歌方法论阅读笔记.md
│   │   │   │   ├── _Index_of_books.md
│   │   │   │   ├── Essentialism-(Greg-McKeown)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── For-Whom-the-Bell-Tolls.md
│   │   │   │   ├── How-To-Win-Friends-and-Influence-People-(Dale-Carnegie)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── Ikigai-(Héctor-García,-Francesc-Miralles)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── Ikigai.md
│   │   │   │   ├── Jane-Jacobs.md
│   │   │   │   ├── Mind-Expanding-Books.md
│   │   │   │   ├── MOC-Books.md
│   │   │   │   ├── Prompt-Engineering-for-Generative-AI-Future-Proof-Inputs-for-Reliable-Al-Outputs-(James-Phoenix,-Mike-Taylor)-(z-library.sk,-1lib.sk,-z-lib.sk).pdf
│   │   │   │   ├── Prompt-Engineering-for-LLMs-The-Art-and-Science-of-Building-Large-Language-Model-Based-Applications-(John-Berryman,-Albert-Ziegler).pdf
│   │   │   │   ├── The-48-Laws-of-Power-(Robert-Greene).pdf
│   │   │   │   ├── The-Artists-way-the.md
│   │   │   │   ├── The-Body-Keeps-The-Score-Mind,-Brain-and-Body-In-The-Transformation-Of-Trauma-(Bessel-van-Der-Kolk).epub
│   │   │   │   ├── The-Design-of-Everyday-Things---设计心理学.md
│   │   │   │   ├── The-insane-of-Biology.md
│   │   │   │   ├── The-Missing-README-A-Guide-for-the-New-Software-Engineer-(Chris-Riccomini-Dmitriy-Ryaboy).pdf
│   │   │   │   ├── The-Missing-README.md
│   │   │   │   ├── The-Official-C.I.A.-Manual-of-Trickery-and-Deception-(Melton-H.-Keith,-Wallace-Robert)-(z-library.sk,-1lib.sk,-z-lib.sk).epub
│   │   │   │   ├── 关于大脑如何处理语言.md
│   │   │   │   └── 吴军阅读与写作讲义读后感 by Halt and Catch Fire–inspired.md
│   │   │   ├── Clippings/  [9 files]
│   │   │   │   ├── CLAUDE.md Best Practices - Master Claude Code - Agentic Coding School.md
│   │   │   │   ├── Customize Git using aliases for common operations - 30 seconds of code.md
│   │   │   │   ├── The 48 Laws of Power You MUST Know Before It’s Too Late.md
│   │   │   │   ├── The Laws of Human Nature in 50 Minutes  Animated Book Summary.md
│   │   │   │   ├── 人生进阶指南  从英语学习到 AI 学习与长期成长.md
│   │   │   │   ├── 小鹤应用的哲理.md
│   │   │   │   ├── 小鹤音形对于英语学习的启发.md
│   │   │   │   ├── 尼采三种精神变形解读.md
│   │   │   │   └── 重新学习如何使用 Git 和 GitHub.md
│   │   │   ├── Economics/  [3 files]
│   │   │   │   ├── The-Cantillon-Effect.md
│   │   │   │   ├── the-Endowment-Effect.md
│   │   │   │   └── 最近在用的提示词-冷门经济学领域原则概念.md
│   │   │   ├── Examples/  [2 files]
│   │   │   │   ├── Beyond Code代码注释示例.md
│   │   │   │   └── 可复用提示词-雅思真题级材料生成生成实例1.md
│   │   │   ├── Glasp/  [1 files]
│   │   │   │   └── Oxford's Weird Learning Method (It Works Scary Fast).md
│   │   │   ├── People/  [65 files]
│   │   │   │   ├── 100强人物选/  [56 files]
│   │   │   │   │   ├── notes/  [2 files]
│   │   │   │   │   │   ├── B站英文人物思想节目-栏目定位与Ryan-Holiday首期蓝图.md
│   │   │   │   │   │   └── 长青笔记-把控制权还给自己：Ryan-Holiday式斯多葛实践.md
│   │   │   │   │   └── 人物思想英文节目/  [54 files]
│   │   │   │   │       ├── 人物库/  [3 files]
│   │   │   │   │       │   ├── 100人候选名单-编排版-v1.4.md
│   │   │   │   │       │   ├── README.md
│   │   │   │   │       │   └── 计算机科学补位候选清单-已确认-v0.2.md
│   │   │   │   │       ├── 可复用资产/  [40 files]
│   │   │   │   │       │   ├── skills/  [8 files]
│   │   │   │   │       │   │   ├── bilibili-freshness/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   ├── creator-performer/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   ├── english-script/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   ├── episode-readiness/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   ├── handoff-close/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   ├── person-pool-change/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   ├── technical-person/  [1 files]
│   │   │   │   │       │   │   │   └── SKILL.md
│   │   │   │   │       │   │   └── README.md
│   │   │   │   │       │   ├── 模板/  [7 files]
│   │   │   │   │       │   │   ├── 00-单集项目模板.md
│   │   │   │   │       │   │   ├── 01-人物研究档案模板.md
│   │   │   │   │       │   │   ├── 02-英文口播稿模板.md
│   │   │   │   │       │   │   ├── 03-字幕与术语表模板.md
│   │   │   │   │       │   │   ├── 04-发布与复盘模板.md
│   │   │   │   │       │   │   ├── 05-单集准备材料与采集清单模板.md
│   │   │   │   │       │   │   └── 06-人物雷达与新鲜度审计模板.md
│   │   │   │   │       │   ├── 自动化/  [8 files]
│   │   │   │   │       │   │   ├── check_episode_gate.py
│   │   │   │   │       │   │   ├── check_people_list.py
│   │   │   │   │       │   │   ├── check_project_links.py
│   │   │   │   │       │   │   ├── check_session_close.py
│   │   │   │   │       │   │   ├── check_session_start.py
│   │   │   │   │       │   │   ├── hook-manifest.v0.1.json
│   │   │   │   │       │   │   ├── README.md
│   │   │   │   │       │   │   └── 人物库硬约束.v0.1.json
│   │   │   │   │       │   ├── 01-栏目编辑宪章.md
│   │   │   │   │       │   ├── 02-人物选题评分卡.md
│   │   │   │   │       │   ├── 03-研究与事实核查规范.md
│   │   │   │   │       │   ├── 04-单集叙事与节拍模板.md
│   │   │   │   │       │   ├── 05-英文口播风格规范.md
│   │   │   │   │       │   ├── 06-中文字幕与术语规范.md
│   │   │   │   │       │   ├── 07-画面包装与节目组件规范.md
│   │   │   │   │       │   ├── 08-制作工作流与版本管理.md
│   │   │   │   │       │   ├── 09-录制剪辑发布质检清单.md
│   │   │   │   │       │   ├── 10-B站发布与复盘规范.md
│   │   │   │   │       │   ├── 11-常用英文口播文案库.md
│   │   │   │   │       │   ├── 12-发布节奏与选题储备规范.md
│   │   │   │   │       │   ├── 13-单集准备材料与资料采集手册.md
│   │   │   │   │       │   ├── 14-资料雷达与人物库维护规范.md
│   │   │   │   │       │   ├── 15-创作者与表演者人物开发补充规范.md
│   │   │   │   │       │   ├── 16-计算机科学人物开发补充规范.md
│   │   │   │   │       │   └── README.md
│   │   │   │   │       ├── 节目制作/  [8 files]
│   │   │   │   │       │   └── EP001-Ryan-Holiday/  [8 files]
│   │   │   │   │       │       ├── 00-项目看板.md
│   │   │   │   │       │       ├── 01-选题评分卡.md
│   │   │   │   │       │       ├── 01a-平台陈词滥调与新鲜度审计.md
│   │   │   │   │       │       ├── 02-研究档案与事实核查表.md
│   │   │   │   │       │       ├── 02a-准备材料与获取路径.md
│   │   │   │   │       │       ├── 03-叙事设计与节拍表.md
│   │   │   │   │       │       ├── 04-英文逻辑脊柱与试读稿.md
│   │   │   │   │       │       └── 06-中文字幕与术语表_v0.1.md
│   │   │   │   │       ├── 00-项目交接与实时状态.md
│   │   │   │   │       ├── AGENT.md
│   │   │   │   │       └── README.md
│   │   │   │   ├── Amanda-Askell.md
│   │   │   │   ├── Imam al-Ghazali.md
│   │   │   │   ├── Jane-Jacobs.md
│   │   │   │   ├── MOC-People.md
│   │   │   │   ├── Steven-Pink.md
│   │   │   │   ├── Walter-Issacson.md
│   │   │   │   ├── 写作大师特性一览.md
│   │   │   │   ├── 国乒可鉴之处.md
│   │   │   │   └── 形而上学.md
│   │   │   ├── Places/  [1 files]
│   │   │   │   └── Juilliard.md
│   │   │   ├── time-as-a-partner/  [9 files]
│   │   │   │   ├── time-as-a-partner-vol-I/  [2 files]
│   │   │   │   │   ├── Deconstructing-the-Tyranny-of-Efficiency.md
│   │   │   │   │   └── time-as-a-partner-vol-I.md
│   │   │   │   ├── time-as-a-partner-vol-II/  [1 files]
│   │   │   │   │   └── time-as-a-partner-vol-II.md
│   │   │   │   ├── time-as-a-partner-vol-III/  [1 files]
│   │   │   │   │   └── time-as-a-partner-vol-III.md
│   │   │   │   ├── time-as-a-partner-vol-IV/  [1 files]
│   │   │   │   │   └── time-as-a-partner-vol-IV.md
│   │   │   │   ├── time-as-a-partner-vol-V/  [1 files]
│   │   │   │   │   └── time-as-a-partner-vol-V.md
│   │   │   │   ├── time-as-a-partner-vol-VI/  [1 files]
│   │   │   │   │   └── time-as-a-partner-vol-VI.md
│   │   │   │   ├── CC-BY-NC-ND_license.md
│   │   │   │   └── README.md
│   │   │   ├── Travel/  [17 files]
│   │   │   │   ├── 学习材料/  [10 files]
│   │   │   │   │   ├── 辅助材料/  [3 files]
│   │   │   │   │   │   ├── YouTube话术模板集.md
│   │   │   │   │   │   ├── 常见错误清单.md
│   │   │   │   │   │   └── 总览_核心词汇速查表.md
│   │   │   │   │   ├── 01_目的地与环境_完整学习包.md
│   │   │   │   │   ├── 02_交通与路线_完整学习包.md
│   │   │   │   │   ├── 03_食物与餐厅_完整学习包.md
│   │   │   │   │   ├── 04_价格与消费_完整学习包.md
│   │   │   │   │   ├── 05_体验与评价_完整学习包.md
│   │   │   │   │   ├── 06_互动与频道_完整学习包.md
│   │   │   │   │   └── README.md
│   │   │   │   ├── MOC-Travel.md
│   │   │   │   ├── 中国_丹东_鸭绿江畔的凝视.md
│   │   │   │   ├── 拍摄清单.md
│   │   │   │   ├── 标题和钩子库.md
│   │   │   │   ├── 格鲁吉亚_第比利斯_第1期.md
│   │   │   │   ├── 海外旅行类6个核心词汇模块.md
│   │   │   │   └── 街景实拍对话与B-roll语言设计规范.md
│   │   │   ├── youtube/  [9 files]
│   │   │   │   ├── English-with-Venya.md
│   │   │   │   ├── Every-explained-series.md
│   │   │   │   ├── How-to-speak-more-clearly-at-work.md
│   │   │   │   ├── IELTS-Academic-Vocabulary.md
│   │   │   │   ├── Muscle-and-Brain-Age-Why-Strength-Training-Protects-Your-Mind-as-You-Get-Older.md
│   │   │   │   ├── NYUs-2022-Commencement-Speaker-Taylor-Swift.md
│   │   │   │   ├── Stop-Brainstorming-Do-THIS-Instead.md
│   │   │   │   ├── 旅行-YouTuber-必备-300-句机场英语口播脚本.md
│   │   │   │   └── 用词分析-Littele-Chinese-Everywhere.md
│   │   │   ├── 2026-07-15 适合雅思的综艺.md
│   │   │   ├── _Index_of_Research.md
│   │   │   ├── git-commit-strategy.md
│   │   │   ├── git-workflow-commit-checklist.md
│   │   │   ├── HACF-style.md
│   │   │   ├── 环球旅行模板分析与优化方案.md
│   │   │   ├── 环球旅行模板变体指南.md
│   │   │   └── 财报研报来源.md
│   │   ├── Tools/  [34 files]
│   │   │   ├── Prompts技巧/  [9 files]
│   │   │   │   ├── Agent Skills & Routing Registry.md
│   │   │   │   ├── IELTS 句子分析引擎 v2.0.md
│   │   │   │   ├── IELTS句子分析引擎分析实例.md
│   │   │   │   ├── OKF-agent提示词.md
│   │   │   │   ├── Youtube时间戳Coffechat要点表格(Anki制表)-xml格式.md
│   │   │   │   ├── 信息意群提示词设计.md
│   │   │   │   ├── 提示路径压缩.md
│   │   │   │   ├── 灵感卡片.md
│   │   │   │   └── 雅思口语Part-2-动态串题系统提示词.md
│   │   │   ├── 2026-02-08.md
│   │   │   ├── 2026-08-05-Markdown文档制作PPT的方案对比.md
│   │   │   ├── 2026-08-05-PPT风格的极简动画视频.md
│   │   │   ├── 2026-08-06-PPT生成库 PptGenJS.md
│   │   │   ├── 2026-08-09-视频风格介绍.md
│   │   │   ├── 2026-08-12-动画解说工作流.md
│   │   │   ├── 2026-08-16-适合B站动态的内容.md
│   │   │   ├── 2026-08-18-OpenKB适合阅读的体彩分析.md
│   │   │   ├── 2026-08-18-Youtube视频转FlashCard pipline设计.md
│   │   │   ├── 2026-08-20-手机无线投屏.md
│   │   │   ├── 2026-09-03-PaperMemory插件用法.md
│   │   │   ├── _Index_of_Tools.md
│   │   │   ├── AE插件介绍.md
│   │   │   ├── Agent专用工具+沙箱路径核心理解.md
│   │   │   ├── Bash-Is-All-You-Need.md
│   │   │   ├── Claude-Code通过OpenRouter调用模型.md
│   │   │   ├── Conversation-Questions-for-the-ESLEFL-Classroom.md
│   │   │   ├── Dotfies管理方案.md
│   │   │   ├── fzf代码仓库.md
│   │   │   ├── MOC-Tools.md
│   │   │   ├── Neovim---现代化可扩展编辑器.md
│   │   │   ├── Omarchy中文用户须知.md
│   │   │   ├── The Basic Tools.md
│   │   │   ├── 从转录到精华视频-可回溯工作流笔记.md
│   │   │   └── 电子书按章节拆分方案.md
│   │   └── _Index_of_03_Resources.md
│   ├── 04_Archive/  [49 files]
│   │   ├── 100-(Short)-Rules-for-a-Better-Life.md
│   │   ├── 11项值得借鉴的沟通特质.md
│   │   ├── 14-Thinkers-Teach-You-How-to-Reshape-Cognition-with-Notes.md
│   │   ├── 14.将事情做正确.md
│   │   ├── 14位思想家教你用笔记重塑认知.md
│   │   ├── 2026-04-24-Action-Templates-from-Amanda-Askell.md
│   │   ├── 2026-04-24-How-To-Succeed-With-Zero-Support.md
│   │   ├── 2026-04-29-IELTS-HARSH-TRUTH.md
│   │   ├── 2026-04-29-Proof-of-Concept.md
│   │   ├── 2026-04-29-个人经济生产力.md
│   │   ├── 2026-05-02-口语与写作的界限.md
│   │   ├── 2026-06-17穷爸富爸.md
│   │   ├── 60+-Vegetables-Name-in-English.md
│   │   ├── 806.-PERSEVERANCE,-POSITIVITY-&-PRACTICE-with-Santiago-Ruiz-de-Velasco-from-Oxford-University-Press.md
│   │   ├── AGENT_TEAMS_COMPLETION_REPORT.md
│   │   ├── AI时代100条Brutal-Honesty.md
│   │   ├── ChatGPT两条产品线差异分析.md
│   │   ├── Collocation-的系统分类.md
│   │   ├── Collocation固定搭配.md
│   │   ├── cousework和exam的区别.md
│   │   ├── DELIVERY_CHECKLIST.md
│   │   ├── fenwiitime-as-a-partner-《做时间的合伙人》.md
│   │   ├── GPT5提示词指导书.md
│   │   ├── grep.app-vs-github-search.md
│   │   ├── grep.app-使用策略.md
│   │   ├── grep.app代码搜索引擎使用策略.md
│   │   ├── Halt-and-Catch-Fire-奔腾时代.md
│   │   ├── Home-Office-Setup-(-May-22).md
│   │   ├── how-to-actually-improve-your-English-speaking-skills-(episode-2).md
│   │   ├── IMPLEMENTATION_SUMMARY.md
│   │   ├── Inbox.md
│   │   ├── Loss-of-Agency-&-Stability.md
│   │   ├── OXFORD-4K-Narrated-Walking-Tour.md
│   │   ├── rationale.md
│   │   ├── Sourcegraph-代码搜索指南.md
│   │   ├── Sourcegraph进阶.md
│   │   ├── Sprinkles.md
│   │   ├── Stop-us-pulling-in-different-directions-and-falling-apart.md
│   │   ├── test.md
│   │   ├── Thomson相关的两家出版商.md
│   │   ├── TODO.md
│   │   ├── Uber-nerd.md
│   │   ├── Untitled-2026-03-06-1956.md
│   │   ├── 低成本家常菜.md
│   │   ├── 六个月学会任何语言-Chris-Lonsdale.md
│   │   ├── 突破停滞：圆圈图学习与成长指南——区分“引力问题”与“可控变量”.md
│   │   ├── 语域切换-(Register).md
│   │   ├── 语域差异.md
│   │   └── 道德困境.md
│   ├── 05_Journals/  [79 files]
│   │   ├── Attachments/  [22 files]
│   │   │   ├── 2f65362b50aaacae-1.png
│   │   │   ├── 2f65362b50aaacae.png
│   │   │   ├── 90%的问题与分歧都在参考框架里.png
│   │   │   ├── Pasted-image-20260311151950.png
│   │   │   ├── Pasted-image-20260311164321.png
│   │   │   ├── Pasted-image-20260312185330.png
│   │   │   ├── Pasted-image-20260312185651.png
│   │   │   ├── Pasted-image-20260317223315.png
│   │   │   ├── Pasted-image-20260411083254.png
│   │   │   ├── Pasted-image-20260412110001.png
│   │   │   ├── Pasted-image-20260415132640.png
│   │   │   ├── Pasted-image-20260416091952.png
│   │   │   ├── Pasted-image-20260429141555.png
│   │   │   ├── Pasted-image-20260430133438.png
│   │   │   ├── Pasted-image-20260502143641.png
│   │   │   ├── Pasted-image-20260502145023.png
│   │   │   ├── Pasted-image-20260523132725.png
│   │   │   ├── 主客体转换.png
│   │   │   ├── 区分控制因素与适应因素.png
│   │   │   ├── 各主要学科的作用.jpg
│   │   │   ├── 多身份多角度分析.png
│   │   │   └── 将结构化思维转化为日常行动.png
│   │   ├── Daily/  [28 files]
│   │   │   ├── 2026-03-12系统设计能力框架.md
│   │   │   ├── 2026-03-13-FSIS-PATTERN-DRILL-METHODOLOGY.md
│   │   │   ├── 2026-03-13-Speak-Less-Ask-More.md
│   │   │   ├── 2026-03-15-Grubby.md
│   │   │   ├── 2026-04-24-How-to-Talk-Like-a-Leader.md
│   │   │   ├── 2026-04-29-娱乐雅思材料选择.md
│   │   │   ├── 2026-05-02-历史-希罗多德.md
│   │   │   ├── 2026-05-02-自主教育体系指南.md
│   │   │   ├── 2026-05-04-全美资深编剧.md
│   │   │   ├── 2026-05-09-LEPster中的俚语Slang.md
│   │   │   ├── 2026-05-14-18-Claude-Chat-Commands.md
│   │   │   ├── 2026-05-20-52个信息网站.md
│   │   │   ├── 2026-06-03-口语写作风格对比.md
│   │   │   ├── 2026-06-06-proximal-zone.md
│   │   │   ├── 2026-06-1227中学习技巧评级.md
│   │   │   ├── 2026-06-14频道命名.md
│   │   │   ├── 2026-06-16_带时间戳好友对话.md
│   │   │   ├── 2026-06-17-embedding模型本地部署方案.md
│   │   │   ├── 2026-06-17-Obsidan+NotebookLM.md
│   │   │   ├── 2026-06-18-OKF-bundle.md
│   │   │   ├── 2026-06-18一些提升claude输出质量的建议.md
│   │   │   ├── 2026-06-23.md
│   │   │   ├── 2026-06-24.md
│   │   │   ├── 2026-06-26.md
│   │   │   ├── 2026-06-28.md
│   │   │   ├── 2026-06-30.md
│   │   │   ├── 2026-07-10.md
│   │   │   └── 每日日记字段类型填写规则.md
│   │   ├── Reflection/  [28 files]
│   │   │   ├── 2026-06-05.md
│   │   │   ├── 三件要事法.md
│   │   │   ├── 三问与三写.md
│   │   │   ├── 专注块法.md
│   │   │   ├── 主动输出驱动输入.md
│   │   │   ├── 伦理关切与技术能力的整合缺口.md
│   │   │   ├── 写三行解释.md
│   │   │   ├── 写作与修订解耦.md
│   │   │   ├── 反馈转检查项.md
│   │   │   ├── 口语语料库.md
│   │   │   ├── 哈佛共识.md
│   │   │   ├── 广度采样作为身份确认的替代策略.md
│   │   │   ├── 成长型思维.md
│   │   │   ├── 执行前的最低可行系统定义.md
│   │   │   ├── 提前确定明天第一步.md
│   │   │   ├── 收藏不等于学习.md
│   │   │   ├── 构建结构化求助系统.md
│   │   │   ├── 用下一步动作降低启动阻力.md
│   │   │   ├── 百字开发日志.md
│   │   │   ├── 精力管理胜于时间管理.md
│   │   │   ├── 系统完成度阈值幻觉.md
│   │   │   ├── 系统建设与自我认知的张力复盘.md
│   │   │   ├── 系统建设作为回避执行的反模式.md
│   │   │   ├── 自主性焦虑与外部标准内化.md
│   │   │   ├── 让未来边轻松的行为.md
│   │   │   ├── 费曼式转述.md
│   │   │   ├── 输出基础设施过剩与内容生产缺失.md
│   │   │   └── 随记知识库.md
│   │   └── MOC-Journals.md
│   ├── 10_Templates/  [24 files]
│   │   ├── Archive/  [3 files]
│   │   │   ├── 环球旅行口播稿模板-历史型.md
│   │   │   ├── 环球旅行口播稿模板-探索型.md
│   │   │   └── 环球旅行口播稿模板-故事型.md
│   │   ├── copilot/  [1 files]
│   │   │   └── memory/  [1 files]
│   │   │       └── Recent Conversations.md
│   │   ├── 2026-03-12YouTube-动词短语提示词模板.md
│   │   ├── Concept-Page-Template.md
│   │   ├── Daily-30-Minute-Oral-Training.md
│   │   ├── Daily-Growth-Mindset-Log.md
│   │   ├── DailyNote.md
│   │   ├── Entity-Page-Template.md
│   │   ├── experiment-log.md
│   │   ├── Prompt-Page-Template.md
│   │   ├── QuickRef-Page-Template.md
│   │   ├── Synthesis-Page-Template.md
│   │   ├── Template_Properties.md
│   │   ├── 书籍笔记.md
│   │   ├── 人物笔记模板.md
│   │   ├── 工作项目笔记.md
│   │   ├── 工具笔记.md
│   │   ├── 斯多葛哲学日志.md
│   │   ├── 环球旅行口播稿模板.md
│   │   ├── 生物学研究笔记.md
│   │   ├── 视频核心观点_中英对照+亮点解读.md
│   │   └── 项目管理笔记.md
│   ├── 20_Prompts/  [10 files]
│   │   ├── IELTS-8.5-Speaking-Corpus-Generation-Rules.md
│   │   ├── IELTS-Official-Speaking-Question-Set-Generator.md
│   │   ├── KM-4D-Note-Restructuring-Assistant.md
│   │   ├── KM-Knowledge-Graph-Synapse-Builder.md
│   │   ├── KM-Note-Structuring-Engine.md
│   │   ├── KM-Universal-Knowledge-Refiner.md
│   │   ├── KM-Universal-Note-Restructuring-Engine.md
│   │   ├── KM-Zettelkasten-Card-Generator.md
│   │   ├── MOC-Prompts.md
│   │   └── Prompt-Quality-Assessment-Standard.md
│   ├── 20_Skills/  [1 files]
│   │   └── knowledge-workflow-retrospective.md
│   ├── 30_WIKI/  [806 files]
│   │   ├── Canvas/  [4 files]
│   │   │   ├── 0406联合笔记.canvas
│   │   │   ├── 0408联合笔记.canvas
│   │   │   ├── 2026-5-22.canvas
│   │   │   └── Project-Monitor.canvas
│   │   ├── concepts/  [665 files]
│   │   │   ├── 90个历史与文明概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 三角贸易.md
│   │   │   │   ├── 不结盟运动.md
│   │   │   │   ├── 世俗化.md
│   │   │   │   ├── 丝绸之路.md
│   │   │   │   ├── 中华文明.md
│   │   │   │   ├── 义务教育.md
│   │   │   │   ├── 互联网史.md
│   │   │   │   ├── 人口转型.md
│   │   │   │   ├── 人文主义.md
│   │   │   │   ├── 人类世.md
│   │   │   │   ├── 伊斯兰文明.md
│   │   │   │   ├── 优生学.md
│   │   │   │   ├── 全球化.md
│   │   │   │   ├── 全球南方.md
│   │   │   │   ├── 全球史.md
│   │   │   │   ├── 全面战争.md
│   │   │   │   ├── 公众史学.md
│   │   │   │   ├── 兰克学派.md
│   │   │   │   ├── 农业革命.md
│   │   │   │   ├── 冷战.md
│   │   │   │   ├── 医学史.md
│   │   │   │   ├── 印刷术.md
│   │   │   │   ├── 历史.md
│   │   │   │   ├── 历史主义.md
│   │   │   │   ├── 历史决定论.md
│   │   │   │   ├── 历史意识.md
│   │   │   │   ├── 历史终结论.md
│   │   │   │   ├── 历史解释.md
│   │   │   │   ├── 历法.md
│   │   │   │   ├── 去殖民化.md
│   │   │   │   ├── 口述史.md
│   │   │   │   ├── 史学史.md
│   │   │   │   ├── 史料.md
│   │   │   │   ├── 启蒙运动.md
│   │   │   │   ├── 哥伦布交换.md
│   │   │   │   ├── 国家起源.md
│   │   │   │   ├── 城市化.md
│   │   │   │   ├── 大加速.md
│   │   │   │   ├── 大历史.md
│   │   │   │   ├── 大学.md
│   │   │   │   ├── 大流感.md
│   │   │   │   ├── 大航海时代.md
│   │   │   │   ├── 太空竞赛.md
│   │   │   │   ├── 女权运动.md
│   │   │   │   ├── 奴隶制.md
│   │   │   │   ├── 威斯特伐利亚体系.md
│   │   │   │   ├── 宗教改革.md
│   │   │   │   ├── 封建主义.md
│   │   │   │   ├── 布雷顿森林体系.md
│   │   │   │   ├── 希腊城邦.md
│   │   │   │   ├── 帝国.md
│   │   │   │   ├── 帝国主义.md
│   │   │   │   ├── 年鉴学派.md
│   │   │   │   ├── 度量衡.md
│   │   │   │   ├── 微观史学.md
│   │   │   │   ├── 拜占庭.md
│   │   │   │   ├── 数字史学.md
│   │   │   │   ├── 文字.md
│   │   │   │   ├── 文艺复兴.md
│   │   │   │   ├── 明治维新.md
│   │   │   │   ├── 朝贡体系.md
│   │   │   │   ├── 标准时间.md
│   │   │   │   ├── 档案.md
│   │   │   │   ├── 殖民主义.md
│   │   │   │   ├── 比较史学.md
│   │   │   │   ├── 民族主义.md
│   │   │   │   ├── 民族国家.md
│   │   │   │   ├── 物质文化.md
│   │   │   │   ├── 王朝循环.md
│   │   │   │   ├── 环境史.md
│   │   │   │   ├── 现代化.md
│   │   │   │   ├── 社会达尔文主义.md
│   │   │   │   ├── 福利国家.md
│   │   │   │   ├── 科举制度.md
│   │   │   │   ├── 移民.md
│   │   │   │   ├── 绿色革命.md
│   │   │   │   ├── 罗马帝国.md
│   │   │   │   ├── 罗马法.md
│   │   │   │   ├── 考古学.md
│   │   │   │   ├── 蒙古帝国.md
│   │   │   │   ├── 行会.md
│   │   │   │   ├── 观念史.md
│   │   │   │   ├── 轴心时代.md
│   │   │   │   ├── 进步观念.md
│   │   │   │   ├── 长时段.md
│   │   │   │   ├── 集体记忆.md
│   │   │   │   ├── 青铜时代.md
│   │   │   │   ├── 革命.md
│   │   │   │   ├── 马尔萨斯陷阱.md
│   │   │   │   └── 黑死病.md
│   │   │   ├── 90个哲学概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 世界.md
│   │   │   │   ├── 主体.md
│   │   │   │   ├── 义务.md
│   │   │   │   ├── 义务论.md
│   │   │   │   ├── 事实判断.md
│   │   │   │   ├── 他者.md
│   │   │   │   ├── 价值判断.md
│   │   │   │   ├── 优化.md
│   │   │   │   ├── 信念.md
│   │   │   │   ├── 假设.md
│   │   │   │   ├── 健全性.md
│   │   │   │   ├── 充分条件.md
│   │   │   │   ├── 公共性.md
│   │   │   │   ├── 具身认知.md
│   │   │   │   ├── 制度.md
│   │   │   │   ├── 前提.md
│   │   │   │   ├── 功利主义.md
│   │   │   │   ├── 反例.md
│   │   │   │   ├── 可解释性.md
│   │   │   │   ├── 可证伪性.md
│   │   │   │   ├── 命题.md
│   │   │   │   ├── 哲学.md
│   │   │   │   ├── 因果关系.md
│   │   │   │   ├── 外部性.md
│   │   │   │   ├── 存在.md
│   │   │   │   ├── 定义.md
│   │   │   │   ├── 实在论.md
│   │   │   │   ├── 客体.md
│   │   │   │   ├── 工具主义.md
│   │   │   │   ├── 工具理性.md
│   │   │   │   ├── 异化.md
│   │   │   │   ├── 归纳推理.md
│   │   │   │   ├── 循环论证.md
│   │   │   │   ├── 德性伦理.md
│   │   │   │   ├── 必要条件.md
│   │   │   │   ├── 怀疑论.md
│   │   │   │   ├── 意向性.md
│   │   │   │   ├── 意志.md
│   │   │   │   ├── 意识.md
│   │   │   │   ├── 意识形态.md
│   │   │   │   ├── 承认.md
│   │   │   │   ├── 技术.md
│   │   │   │   ├── 技术中立性.md
│   │   │   │   ├── 技术伦理.md
│   │   │   │   ├── 支配.md
│   │   │   │   ├── 效率.md
│   │   │   │   ├── 数据化.md
│   │   │   │   ├── 时间性.md
│   │   │   │   ├── 有效性.md
│   │   │   │   ├── 本体论.md
│   │   │   │   ├── 权利.md
│   │   │   │   ├── 权力.md
│   │   │   │   ├── 概念.md
│   │   │   │   ├── 模型.md
│   │   │   │   ├── 正义.md
│   │   │   │   ├── 注意力.md
│   │   │   │   ├── 演绎推理.md
│   │   │   │   ├── 现代性.md
│   │   │   │   ├── 理性主义.md
│   │   │   │   ├── 理由与原因.md
│   │   │   │   ├── 理解.md
│   │   │   │   ├── 理论.md
│   │   │   │   ├── 目的与手段.md
│   │   │   │   ├── 相关关系.md
│   │   │   │   ├── 相对主义.md
│   │   │   │   ├── 真理.md
│   │   │   │   ├── 知识.md
│   │   │   │   ├── 社会.md
│   │   │   │   ├── 科学实在论.md
│   │   │   │   ├── 科学解释.md
│   │   │   │   ├── 稻草人谬误.md
│   │   │   │   ├── 经验主义.md
│   │   │   │   ├── 结论.md
│   │   │   │   ├── 自主.md
│   │   │   │   ├── 自动化.md
│   │   │   │   ├── 自我.md
│   │   │   │   ├── 自由.md
│   │   │   │   ├── 范式.md
│   │   │   │   ├── 规范.md
│   │   │   │   ├── 解释.md
│   │   │   │   ├── 论证.md
│   │   │   │   ├── 证成.md
│   │   │   │   ├── 证据.md
│   │   │   │   ├── 诠释学.md
│   │   │   │   ├── 语言.md
│   │   │   │   ├── 谬误.md
│   │   │   │   ├── 责任.md
│   │   │   │   ├── 身体性.md
│   │   │   │   ├── 预防原则.md
│   │   │   │   └── 风险.md
│   │   │   ├── 90个心理与认知概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 专家技能.md
│   │   │   │   ├── 主动回忆.md
│   │   │   │   ├── 人为因素.md
│   │   │   │   ├── 人机信任.md
│   │   │   │   ├── 从众.md
│   │   │   │   ├── 依恋.md
│   │   │   │   ├── 信度与效度.md
│   │   │   │   ├── 信息过载.md
│   │   │   │   ├── 元认知.md
│   │   │   │   ├── 决策疲劳.md
│   │   │   │   ├── 创伤.md
│   │   │   │   ├── 创造力.md
│   │   │   │   ├── 刻意练习.md
│   │   │   │   ├── 刻板印象.md
│   │   │   │   ├── 动机.md
│   │   │   │   ├── 助人行为.md
│   │   │   │   ├── 印象形成.md
│   │   │   │   ├── 压力与应对.md
│   │   │   │   ├── 双系统理论.md
│   │   │   │   ├── 可复现性危机.md
│   │   │   │   ├── 多任务处理.md
│   │   │   │   ├── 大五人格.md
│   │   │   │   ├── 学习科学.md
│   │   │   │   ├── 学习迁移.md
│   │   │   │   ├── 安慰剂效应.md
│   │   │   │   ├── 工作记忆.md
│   │   │   │   ├── 强化.md
│   │   │   │   ├── 归因.md
│   │   │   │   ├── 心智模型.md
│   │   │   │   ├── 心智素养.md
│   │   │   │   ├── 心流.md
│   │   │   │   ├── 心理健康素养.md
│   │   │   │   ├── 心理学.md
│   │   │   │   ├── 心理治疗.md
│   │   │   │   ├── 心理障碍.md
│   │   │   │   ├── 心理韧性.md
│   │   │   │   ├── 情境学习.md
│   │   │   │   ├── 情境意识.md
│   │   │   │   ├── 情绪.md
│   │   │   │   ├── 情绪智力.md
│   │   │   │   ├── 成瘾.md
│   │   │   │   ├── 成长型思维.md
│   │   │   │   ├── 技术压力.md
│   │   │   │   ├── 抑郁.md
│   │   │   │   ├── 拖延.md
│   │   │   │   ├── 效应量.md
│   │   │   │   ├── 数字成瘾.md
│   │   │   │   ├── 旁观者效应.md
│   │   │   │   ├── 智力.md
│   │   │   │   ├── 服从.md
│   │   │   │   ├── 条件反射.md
│   │   │   │   ├── 正念.md
│   │   │   │   ├── 注意.md
│   │   │   │   ├── 游戏化.md
│   │   │   │   ├── 睡眠.md
│   │   │   │   ├── 知觉.md
│   │   │   │   ├── 社会支持.md
│   │   │   │   ├── 社会认同.md
│   │   │   │   ├── 神经可塑性.md
│   │   │   │   ├── 神经多样性.md
│   │   │   │   ├── 神经科学.md
│   │   │   │   ├── 积极心理学.md
│   │   │   │   ├── 网络去抑制.md
│   │   │   │   ├── 群体思维.md
│   │   │   │   ├── 群体极化.md
│   │   │   │   ├── 联结主义.md
│   │   │   │   ├── 自动化偏差.md
│   │   │   │   ├── 自尊.md
│   │   │   │   ├── 自我效能.md
│   │   │   │   ├── 自我调节学习.md
│   │   │   │   ├── 行为主义.md
│   │   │   │   ├── 观察学习.md
│   │   │   │   ├── 认知偏差.md
│   │   │   │   ├── 认知发展.md
│   │   │   │   ├── 认知神经科学.md
│   │   │   │   ├── 认知科学.md
│   │   │   │   ├── 认知老化.md
│   │   │   │   ├── 认知行为疗法.md
│   │   │   │   ├── 认知负荷.md
│   │   │   │   ├── 认知革命.md
│   │   │   │   ├── 记忆.md
│   │   │   │   ├── 语言习得.md
│   │   │   │   ├── 跨文化心理.md
│   │   │   │   ├── 道德发展.md
│   │   │   │   ├── 遗忘.md
│   │   │   │   ├── 错误信息.md
│   │   │   │   ├── 问题解决.md
│   │   │   │   ├── 间隔重复.md
│   │   │   │   ├── 防御机制.md
│   │   │   │   └── 需要层次.md
│   │   │   ├── 90个文化艺术与媒介概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 习俗.md
│   │   │   │   ├── 书法.md
│   │   │   │   ├── 亚文化.md
│   │   │   │   ├── 仪式.md
│   │   │   │   ├── 传播.md
│   │   │   │   ├── 传统.md
│   │   │   │   ├── 信息茧房.md
│   │   │   │   ├── 先锋派.md
│   │   │   │   ├── 公共领域.md
│   │   │   │   ├── 再现.md
│   │   │   │   ├── 出版.md
│   │   │   │   ├── 博物馆.md
│   │   │   │   ├── 印象派.md
│   │   │   │   ├── 叙事学.md
│   │   │   │   ├── 口语文化.md
│   │   │   │   ├── 古典主义.md
│   │   │   │   ├── 后现代主义.md
│   │   │   │   ├── 园林.md
│   │   │   │   ├── 多元文化主义.md
│   │   │   │   ├── 大众文化.md
│   │   │   │   ├── 媒介.md
│   │   │   │   ├── 媒介即讯息.md
│   │   │   │   ├── 媒介素养.md
│   │   │   │   ├── 媒介融合.md
│   │   │   │   ├── 宣传.md
│   │   │   │   ├── 广告.md
│   │   │   │   ├── 广播.md
│   │   │   │   ├── 建筑.md
│   │   │   │   ├── 形式主义.md
│   │   │   │   ├── 性别表演.md
│   │   │   │   ├── 戏剧.md
│   │   │   │   ├── 把关人.md
│   │   │   │   ├── 抽象艺术.md
│   │   │   │   ├── 拟态环境.md
│   │   │   │   ├── 摄影.md
│   │   │   │   ├── 数字人文.md
│   │   │   │   ├── 数字公民.md
│   │   │   │   ├── 数字艺术.md
│   │   │   │   ├── 文化.md
│   │   │   │   ├── 文化再生产.md
│   │   │   │   ├── 文化分层.md
│   │   │   │   ├── 文化工业.md
│   │   │   │   ├── 文化战争.md
│   │   │   │   ├── 文化挪用.md
│   │   │   │   ├── 文化相对主义.md
│   │   │   │   ├── 文化素养.md
│   │   │   │   ├── 文化自觉.md
│   │   │   │   ├── 文化认同.md
│   │   │   │   ├── 文化记忆.md
│   │   │   │   ├── 文化资本.md
│   │   │   │   ├── 文化霸权.md
│   │   │   │   ├── 文学.md
│   │   │   │   ├── 文明.md
│   │   │   │   ├── 新闻.md
│   │   │   │   ├── 时尚.md
│   │   │   │   ├── 普遍主义.md
│   │   │   │   ├── 沉默的螺旋.md
│   │   │   │   ├── 波普艺术.md
│   │   │   │   ├── 流行文化.md
│   │   │   │   ├── 浪漫主义.md
│   │   │   │   ├── 消费文化.md
│   │   │   │   ├── 现代主义.md
│   │   │   │   ├── 现实主义.md
│   │   │   │   ├── 电子游戏.md
│   │   │   │   ├── 电影.md
│   │   │   │   ├── 电视.md
│   │   │   │   ├── 社交媒体.md
│   │   │   │   ├── 神话.md
│   │   │   │   ├── 符号.md
│   │   │   │   ├── 符号学.md
│   │   │   │   ├── 粉丝文化.md
│   │   │   │   ├── 绘画.md
│   │   │   │   ├── 编码与解码.md
│   │   │   │   ├── 美学.md
│   │   │   │   ├── 舆论.md
│   │   │   │   ├── 艺术.md
│   │   │   │   ├── 艺术市场.md
│   │   │   │   ├── 虚拟现实.md
│   │   │   │   ├── 观念艺术.md
│   │   │   │   ├── 视觉文化.md
│   │   │   │   ├── 议程设置.md
│   │   │   │   ├── 设计.md
│   │   │   │   ├── 读写文化.md
│   │   │   │   ├── 象征.md
│   │   │   │   ├── 趣味.md
│   │   │   │   ├── 跨文化传播.md
│   │   │   │   ├── 身份认同.md
│   │   │   │   ├── 迷因.md
│   │   │   │   ├── 音乐.md
│   │   │   │   └── 风格.md
│   │   │   ├── 90个法律与治理概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 专利.md
│   │   │   │   ├── 举证责任.md
│   │   │   │   ├── 产品责任.md
│   │   │   │   ├── 人工智能治理.md
│   │   │   │   ├── 人格权.md
│   │   │   │   ├── 仲裁.md
│   │   │   │   ├── 侵权责任.md
│   │   │   │   ├── 全球治理.md
│   │   │   │   ├── 公共利益.md
│   │   │   │   ├── 公司法.md
│   │   │   │   ├── 刑法.md
│   │   │   │   ├── 刑罚.md
│   │   │   │   ├── 判例.md
│   │   │   │   ├── 劳动法.md
│   │   │   │   ├── 反不正当竞争.md
│   │   │   │   ├── 反腐败.md
│   │   │   │   ├── 司法审查.md
│   │   │   │   ├── 司法独立.md
│   │   │   │   ├── 合同.md
│   │   │   │   ├── 合规.md
│   │   │   │   ├── 吹哨人.md
│   │   │   │   ├── 商业秘密.md
│   │   │   │   ├── 商标.md
│   │   │   │   ├── 国家赔偿.md
│   │   │   │   ├── 国际法.md
│   │   │   │   ├── 宪法.md
│   │   │   │   ├── 平台责任.md
│   │   │   │   ├── 开源许可.md
│   │   │   │   ├── 政府信息公开.md
│   │   │   │   ├── 数字治理.md
│   │   │   │   ├── 数据主权.md
│   │   │   │   ├── 数据保护.md
│   │   │   │   ├── 智能合约.md
│   │   │   │   ├── 权力分立.md
│   │   │   │   ├── 标准.md
│   │   │   │   ├── 正当程序.md
│   │   │   │   ├── 正当防卫.md
│   │   │   │   ├── 比例原则.md
│   │   │   │   ├── 比较法.md
│   │   │   │   ├── 民法.md
│   │   │   │   ├── 治理.md
│   │   │   │   ├── 法律.md
│   │   │   │   ├── 法律与科技.md
│   │   │   │   ├── 法律与道德.md
│   │   │   │   ├── 法律主体.md
│   │   │   │   ├── 法律义务.md
│   │   │   │   ├── 法律关系.md
│   │   │   │   ├── 法律制裁.md
│   │   │   │   ├── 法律原则.md
│   │   │   │   ├── 法律实证主义.md
│   │   │   │   ├── 法律思维.md
│   │   │   │   ├── 法律推理.md
│   │   │   │   ├── 法律权利.md
│   │   │   │   ├── 法律渊源.md
│   │   │   │   ├── 法律现实主义.md
│   │   │   │   ├── 法律的边界.md
│   │   │   │   ├── 法律经济学.md
│   │   │   │   ├── 法律职业.md
│   │   │   │   ├── 法律规则.md
│   │   │   │   ├── 法律解释.md
│   │   │   │   ├── 法律责任.md
│   │   │   │   ├── 法治.md
│   │   │   │   ├── 消费者权益.md
│   │   │   │   ├── 物权.md
│   │   │   │   ├── 环境法.md
│   │   │   │   ├── 破产.md
│   │   │   │   ├── 税法.md
│   │   │   │   ├── 立法.md
│   │   │   │   ├── 算法治理.md
│   │   │   │   ├── 紧急状态.md
│   │   │   │   ├── 经济法.md
│   │   │   │   ├── 网络安全.md
│   │   │   │   ├── 网络犯罪.md
│   │   │   │   ├── 罪刑法定.md
│   │   │   │   ├── 自然法.md
│   │   │   │   ├── 著作权.md
│   │   │   │   ├── 行政处罚.md
│   │   │   │   ├── 行政法.md
│   │   │   │   ├── 行政行为.md
│   │   │   │   ├── 行政许可.md
│   │   │   │   ├── 规制.md
│   │   │   │   ├── 规制俘获.md
│   │   │   │   ├── 证据法.md
│   │   │   │   ├── 诉讼.md
│   │   │   │   ├── 透明度.md
│   │   │   │   ├── 金融监管.md
│   │   │   │   ├── 问责.md
│   │   │   │   ├── 陪审制度.md
│   │   │   │   ├── 隐私权.md
│   │   │   │   └── 风险规制.md
│   │   │   ├── 90个科技与社会概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 专家信任.md
│   │   │   │   ├── 专家治国.md
│   │   │   │   ├── 主导设计.md
│   │   │   │   ├── 互操作性.md
│   │   │   │   ├── 人体增强.md
│   │   │   │   ├── 人工智能对齐.md
│   │   │   │   ├── 人工物的政治.md
│   │   │   │   ├── 价值敏感性设计.md
│   │   │   │   ├── 伪科学.md
│   │   │   │   ├── 公民科学.md
│   │   │   │   ├── 军民两用技术.md
│   │   │   │   ├── 创客运动.md
│   │   │   │   ├── 包容性设计.md
│   │   │   │   ├── 卢德主义.md
│   │   │   │   ├── 参与式设计.md
│   │   │   │   ├── 发明.md
│   │   │   │   ├── 同侪生产.md
│   │   │   │   ├── 同行评议.md
│   │   │   │   ├── 图灵测试.md
│   │   │   │   ├── 基因技术.md
│   │   │   │   ├── 基础设施.md
│   │   │   │   ├── 大分流.md
│   │   │   │   ├── 实验室研究.md
│   │   │   │   ├── 实验科学.md
│   │   │   │   ├── 工业革命.md
│   │   │   │   ├── 巴斯德象限.md
│   │   │   │   ├── 开放科学.md
│   │   │   │   ├── 开源文化.md
│   │   │   │   ├── 性别与技术.md
│   │   │   │   ├── 意外后果.md
│   │   │   │   ├── 批判性设计.md
│   │   │   │   ├── 技术传播.md
│   │   │   │   ├── 技术决定论.md
│   │   │   │   ├── 技术反弹.md
│   │   │   │   ├── 技术垄断.md
│   │   │   │   ├── 技术奇点.md
│   │   │   │   ├── 技术想象.md
│   │   │   │   ├── 技术的民主化.md
│   │   │   │   ├── 技术的边界.md
│   │   │   │   ├── 技术系统.md
│   │   │   │   ├── 技术评估.md
│   │   │   │   ├── 技术轨迹.md
│   │   │   │   ├── 技术追赶.md
│   │   │   │   ├── 摩尔定律.md
│   │   │   │   ├── 数字劳动.md
│   │   │   │   ├── 数字身份.md
│   │   │   │   ├── 数字遗产.md
│   │   │   │   ├── 数字鸿沟.md
│   │   │   │   ├── 时空压缩.md
│   │   │   │   ├── 智慧城市.md
│   │   │   │   ├── 李约瑟问题.md
│   │   │   │   ├── 标准战争.md
│   │   │   │   ├── 正常事故.md
│   │   │   │   ├── 注意力经济.md
│   │   │   │   ├── 测量.md
│   │   │   │   ├── 深度伪造.md
│   │   │   │   ├── 电子废弃物.md
│   │   │   │   ├── 监控社会.md
│   │   │   │   ├── 知识公地.md
│   │   │   │   ├── 社会加速.md
│   │   │   │   ├── 社会建构论.md
│   │   │   │   ├── 福特主义.md
│   │   │   │   ├── 科学争议.md
│   │   │   │   ├── 科学知识社会学.md
│   │   │   │   ├── 科学素养.md
│   │   │   │   ├── 科学计量.md
│   │   │   │   ├── 科学革命.md
│   │   │   │   ├── 科技与社会.md
│   │   │   │   ├── 科技素养.md
│   │   │   │   ├── 科林格里奇困境.md
│   │   │   │   ├── 端到端原则.md
│   │   │   │   ├── 算法公平.md
│   │   │   │   ├── 维修权.md
│   │   │   │   ├── 绿色技术.md
│   │   │   │   ├── 网络中立.md
│   │   │   │   ├── 能源民主.md
│   │   │   │   ├── 能源转型.md
│   │   │   │   ├── 脑机接口.md
│   │   │   │   ├── 行动者网络理论.md
│   │   │   │   ├── 解决方案主义.md
│   │   │   │   ├── 计划报废.md
│   │   │   │   ├── 赛博格.md
│   │   │   │   ├── 通用目的技术.md
│   │   │   │   ├── 量化自我.md
│   │   │   │   ├── 集体智慧.md
│   │   │   │   ├── 风险社会.md
│   │   │   │   ├── 黑客文化.md
│   │   │   │   ├── 黑箱.md
│   │   │   │   ├── 默会知识.md
│   │   │   │   └── 默顿规范.md
│   │   │   ├── 90个经济学概念/  [91 files]
│   │   │   │   ├── 00-总索引-MOC.md
│   │   │   │   ├── 中央银行.md
│   │   │   │   ├── 交易成本.md
│   │   │   │   ├── 产权.md
│   │   │   │   ├── 人力资本.md
│   │   │   │   ├── 价格机制.md
│   │   │   │   ├── 价格歧视.md
│   │   │   │   ├── 企业.md
│   │   │   │   ├── 供给.md
│   │   │   │   ├── 信号发送.md
│   │   │   │   ├── 信息不对称.md
│   │   │   │   ├── 偏好.md
│   │   │   │   ├── 全球价值链.md
│   │   │   │   ├── 全要素生产率.md
│   │   │   │   ├── 公共物品.md
│   │   │   │   ├── 公地悲剧.md
│   │   │   │   ├── 分工.md
│   │   │   │   ├── 创新.md
│   │   │   │   ├── 创造性破坏.md
│   │   │   │   ├── 利润.md
│   │   │   │   ├── 利率.md
│   │   │   │   ├── 前景理论.md
│   │   │   │   ├── 助推.md
│   │   │   │   ├── 博弈论.md
│   │   │   │   ├── 反垄断.md
│   │   │   │   ├── 囚徒困境.md
│   │   │   │   ├── 国内生产总值.md
│   │   │   │   ├── 垄断.md
│   │   │   │   ├── 基尼系数.md
│   │   │   │   ├── 外部效应.md
│   │   │   │   ├── 失业.md
│   │   │   │   ├── 委托代理.md
│   │   │   │   ├── 完全竞争.md
│   │   │   │   ├── 寡头.md
│   │   │   │   ├── 寻租.md
│   │   │   │   ├── 市场均衡.md
│   │   │   │   ├── 市场失灵.md
│   │   │   │   ├── 帕累托最优.md
│   │   │   │   ├── 平台经济.md
│   │   │   │   ├── 弹性.md
│   │   │   │   ├── 成本.md
│   │   │   │   ├── 技术性失业.md
│   │   │   │   ├── 拍卖.md
│   │   │   │   ├── 损失厌恶.md
│   │   │   │   ├── 搭便车问题.md
│   │   │   │   ├── 收入分配.md
│   │   │   │   ├── 效用.md
│   │   │   │   ├── 数据要素.md
│   │   │   │   ├── 有效市场假说.md
│   │   │   │   ├── 有限理性.md
│   │   │   │   ├── 机会成本.md
│   │   │   │   ├── 机制设计.md
│   │   │   │   ├── 权衡取舍.md
│   │   │   │   ├── 比较优势.md
│   │   │   │   ├── 汇率.md
│   │   │   │   ├── 沉没成本.md
│   │   │   │   ├── 消费者剩余.md
│   │   │   │   ├── 激励.md
│   │   │   │   ├── 生产函数.md
│   │   │   │   ├── 生产者剩余.md
│   │   │   │   ├── 看不见的手.md
│   │   │   │   ├── 知识产权.md
│   │   │   │   ├── 科斯定理.md
│   │   │   │   ├── 稀缺性.md
│   │   │   │   ├── 系统性风险.md
│   │   │   │   ├── 纳什均衡.md
│   │   │   │   ├── 经济人假设.md
│   │   │   │   ├── 经济周期.md
│   │   │   │   ├── 经济增长.md
│   │   │   │   ├── 经济学.md
│   │   │   │   ├── 经济学的边界.md
│   │   │   │   ├── 网络效应.md
│   │   │   │   ├── 自然垄断.md
│   │   │   │   ├── 自由贸易与保护主义.md
│   │   │   │   ├── 行为经济学.md
│   │   │   │   ├── 财政政策.md
│   │   │   │   ├── 货币.md
│   │   │   │   ├── 货币政策.md
│   │   │   │   ├── 贫困陷阱.md
│   │   │   │   ├── 资产泡沫.md
│   │   │   │   ├── 路径依赖.md
│   │   │   │   ├── 边际分析.md
│   │   │   │   ├── 边际成本.md
│   │   │   │   ├── 边际效用递减.md
│   │   │   │   ├── 逆向选择.md
│   │   │   │   ├── 通货膨胀.md
│   │   │   │   ├── 道德风险.md
│   │   │   │   ├── 重复博弈.md
│   │   │   │   ├── 零边际成本.md
│   │   │   │   ├── 需求.md
│   │   │   │   └── 风险分散.md
│   │   │   ├── Building-Personal-Advantage-Inventory.md
│   │   │   ├── Chunk-Based-Speaking.md
│   │   │   ├── Concept-Compression-Pack.md
│   │   │   ├── Eliminate-Weak-Language--legacy.md
│   │   │   ├── Feedback-Driven-Job-Search-System.md
│   │   │   ├── Growth-Mindset-in-Job-Search.md
│   │   │   ├── Input-to-Output-Conversion-Loop.md
│   │   │   ├── Knowledge-Distillation-Entropy.md
│   │   │   ├── Knowledge-Refinement-Modes.md
│   │   │   ├── Lexical-Chunk-System.md
│   │   │   ├── Meta-Cognition-Through-Dialogue.md
│   │   │   ├── MOC (Map of Content).md
│   │   │   ├── MOC-Concepts.md
│   │   │   ├── Note-Classification-Matrix.md
│   │   │   ├── Oral-Fluency-First-Principles.md
│   │   │   ├── Question-as-Cognitive-Mirror.md
│   │   │   ├── Rejection-as-Mismatch.md
│   │   │   ├── Resume-Version-Strategy.md
│   │   │   ├── Semantic-Compression.md
│   │   │   ├── Seven-Questions-Self-Awareness-Framework.md
│   │   │   ├── Topic-Extension-Technique.md
│   │   │   ├── Version-Number-Thinking-in-Career.md
│   │   │   ├── 卡片盒笔记法.md
│   │   │   ├── 双链.md
│   │   │   ├── 品味.md
│   │   │   ├── 涌现.md
│   │   │   ├── 系统化.md
│   │   │   └── 系统思维.md
│   │   ├── Dashboard/  [7 files]
│   │   │   ├── 00_Capture.md
│   │   │   ├── 01_Inbox.md
│   │   │   ├── 02_Recent.md
│   │   │   ├── 03_Tasks.md
│   │   │   ├── 04_Projects.md
│   │   │   ├── 05_Journals.md
│   │   │   └── 06_Health.md
│   │   ├── DataBase/  [5 files]
│   │   │   └── BASE/  [5 files]
│   │   │       ├── 上月笔记.base
│   │   │       ├── 本周笔记.base
│   │   │       ├── 本日笔记.base
│   │   │       ├── 本月笔记.base
│   │   │       └── 近3日笔记.base
│   │   ├── Dataview/  [17 files]
│   │   │   ├── Dataview查询指南.md
│   │   │   ├── Dataview错误处理最佳实践.md
│   │   │   ├── Obsidian内置字段完全指南.md
│   │   │   ├── README-索引.md
│   │   │   ├── Weekly-Monitor.md
│   │   │   ├── 人物索引.md
│   │   │   ├── 修复总结-dur函数替代relative.md
│   │   │   ├── 字段速查表.md
│   │   │   ├── 工作管理仪表板.md
│   │   │   ├── 工具索引.md
│   │   │   ├── 总览仪表板.md
│   │   │   ├── 排除特定目录的查询.md
│   │   │   ├── 日期函数替代方案.md
│   │   │   ├── 研究笔记索引.md
│   │   │   ├── 诊断测试.md
│   │   │   ├── 阅读进度仪表板.md
│   │   │   └── 项目追踪仪表板.md
│   │   ├── Excalidraw/  [29 files]
│   │   │   ├── Attachments/  [7 files]
│   │   │   │   ├── 4e6956f0490cea4338d1f1ce312db7c3.jpg
│   │   │   │   ├── dd718916fa98209c.png
│   │   │   │   ├── Pasted-Image-20260520143044_864.png
│   │   │   │   ├── Pasted-Image-20260520143448_617.png
│   │   │   │   ├── Pasted-Image-20260520182535_556.png
│   │   │   │   ├── Pasted-Image-20260520194535_836.png
│   │   │   │   └── Pasted-Image-20260520212109_051.png
│   │   │   ├── Scripts/  [20 files]
│   │   │   │   └── Downloaded/  [20 files]
│   │   │   │       ├── Golden-Ratio.md
│   │   │   │       ├── Golden-Ratio.svg
│   │   │   │       ├── Mindmap-Builder.md
│   │   │   │       ├── Mindmap-Builder.svg
│   │   │   │       ├── Organic-Line-Legacy.md
│   │   │   │       ├── Organic-Line-Legacy.svg
│   │   │   │       ├── Organic-Line.md
│   │   │   │       ├── Organic-Line.svg
│   │   │   │       ├── Select-Elements-of-Type.md
│   │   │   │       ├── Select-Elements-of-Type.svg
│   │   │   │       ├── Split-text-by-lines.md
│   │   │   │       ├── Split-text-by-lines.svg
│   │   │   │       ├── Text-Aura.md
│   │   │   │       ├── Text-Aura.svg
│   │   │   │       ├── Text-to-Path.md
│   │   │   │       ├── Text-to-Path.svg
│   │   │   │       ├── Text-to-Sticky-Notes.md
│   │   │   │       ├── Text-to-Sticky-Notes.svg
│   │   │   │       ├── Uniform-size.md
│   │   │   │       └── Uniform-size.svg
│   │   │   ├── Drawing-2026-05-20-14.16.03.excalidraw.md
│   │   │   └── Template.excalidraw.md
│   │   ├── HTML/  [12 files]
│   │   │   ├── AI_Model_Benchmark_Presentation.html
│   │   │   ├── daodejing_ai_principles.html
│   │   │   ├── ielts-register-pairs.html
│   │   │   ├── ielts_antonyms_100.html
│   │   │   ├── ielts_pronunciation_six_points.html
│   │   │   ├── ielts_speaking_mastery_framework.html
│   │   │   ├── intj_entp_personality_analysis.html
│   │   │   ├── Linus-创作者访谈核心笔记.html
│   │   │   ├── Linus-创作者访谈核心笔记2.html
│   │   │   ├── marp_vs_slides_comparison.html
│   │   │   ├── PptxGenJS使用说明.html
│   │   │   └── PptxGenJS使用说明2.html
│   │   ├── methods/  [4 files]
│   │   │   ├── Dialogue-as-Cognitive-Tool.md
│   │   │   ├── External-Perspective-in-Self-Reflection.md
│   │   │   ├── Five-Layer-Oral-Training-Framework.md
│   │   │   └── Shadowing-and-Retelling-Method.md
│   │   ├── OKF/  [56 files]
│   │   │   ├── 00_okf_bundle_index.md
│   │   │   ├── concept_01_extended_mind.md
│   │   │   ├── concept_02_descartian_doubt.md
│   │   │   ├── concept_03_adlerian_restatement.md
│   │   │   ├── concept_04_augustinian_self_reflection.md
│   │   │   ├── concept_05_comprehensible_input.md
│   │   │   ├── concept_06_physiological_language_training.md
│   │   │   ├── concept_07_language_parent.md
│   │   │   ├── concept_08_direct_image_connection.md
│   │   │   ├── concept_09_explicit_values.md
│   │   │   ├── concept_10_moral_uncertainty.md
│   │   │   ├── concept_11_dual_use_risk.md
│   │   │   ├── concept_12_reflective_simulation.md
│   │   │   ├── concept_13_cognitive_flexibility.md
│   │   │   ├── concept_14_macro_and_deep_inquiry.md
│   │   │   ├── concept_15_empathetic_communication.md
│   │   │   ├── concept_16_strategic_silence.md
│   │   │   ├── concept_17_vulnerability_driven_growth.md
│   │   │   ├── concept_18_active_internalization.md
│   │   │   ├── concept_19_unfiltered_collection.md
│   │   │   ├── concept_20_behavioral_auditing.md
│   │   │   ├── concept_21_note_imperfection.md
│   │   │   ├── concept_22_implicit_standard_reflection.md
│   │   │   ├── concept_23_explicit_codebase_rules.md
│   │   │   ├── concept_24_proactive_proposal.md
│   │   │   ├── concept_25_structured_density_control.md
│   │   │   ├── concept_26_continuous_assessment.md
│   │   │   ├── concept_27_summative_assessment.md
│   │   │   ├── concept_28_natural_communication.md
│   │   │   ├── concept_29_error_rate_control.md
│   │   │   ├── concept_30_zero_point_reframing.md
│   │   │   ├── concept_31_anti_dependency_magnet.md
│   │   │   ├── concept_32_ghost_phase_dark_energy.md
│   │   │   ├── concept_33_machiavellian_grace.md
│   │   │   ├── concept_34_skill_stack_arbitrage.md
│   │   │   ├── concept_35_time_arbitrage_leverage.md
│   │   │   ├── concept_36_personal_corporation.md
│   │   │   ├── concept_37_market_painpoint_pricing.md
│   │   │   ├── concept_38_deep_work_information_diet.md
│   │   │   ├── concept_39_multidimensional_register.md
│   │   │   ├── concept_40_bibers_register_framework.md
│   │   │   ├── concept_41_register_contamination.md
│   │   │   ├── Knowledge-and-Experience.md
│   │   │   ├── OKF-agent来源.md
│   │   │   ├── playbook_01_philosopher_journal.md
│   │   │   ├── playbook_02_language_acquisition.md
│   │   │   ├── playbook_03_ethical_decision_making.md
│   │   │   ├── playbook_04_intelligent_communication.md
│   │   │   ├── playbook_05_14_philosophers.md
│   │   │   ├── playbook_06_ai_coding_prompts.md
│   │   │   ├── playbook_07_assessment_design.md
│   │   │   ├── playbook_08_ielts_exam_hacking.md
│   │   │   ├── playbook_09_zero_support_protocol.md
│   │   │   ├── playbook_10_economic_productivity.md
│   │   │   ├── playbook_11_register_segregation.md
│   │   │   └── Raction-and-Feedback.md
│   │   ├── QuickRef/  [6 files]
│   │   │   ├── Codex-TUI-Keymap-速查.md
│   │   │   ├── Coding-命令速查.md
│   │   │   ├── English-Expression-速查.md
│   │   │   ├── IELTS-Speaking-速查.md
│   │   │   ├── IELTS-Writing-速查.md
│   │   │   └── Prompt-速查.md
│   │   └── MOC-Wiki.md
│   ├── 90_Attachments/  [9 files]
│   │   ├── auckland-voyage.zip
│   │   ├── Browse (1 of 42 cards selected)_25-05-08_13-16_0.png
│   │   ├── home.jpg
│   │   ├── Pasted image 20260714224303.png
│   │   ├── Pasted image 20260714224445.png
│   │   ├── Pasted image 20260714225118.png
│   │   ├── Pasted image 20260714225253.png
│   │   ├── Pasted image 20260808162717.png
│   │   └── Pasted image 20260822210736.png
│   └── 99_Meta/  [62 files]
│       ├── archive/  [2 files]
│       │   ├── Karpathy-LLM-Wiki-Conversion-SOP-draft-v1.0.md
│       │   └── Knowledge-Explosion-Report-2026-06-29-English-Speaking.md
│       ├── guidelines/  [12 files]
│       │   ├── Area-Overview-Creation-Guide.md
│       │   ├── Conversion-Workflow-Guide.md
│       │   ├── Full-Batch-Conversion-Plan.md
│       │   ├── Karpathy-LLM-Wiki-Conversion-SOP.md
│       │   ├── Knowledge-Explosion-Constraints.md
│       │   ├── Knowledge-Explosion-Report-Template.md
│       │   ├── Knowledge-Explosion-Workflow.md
│       │   ├── MOC-Maintenance-Guide.md
│       │   ├── Note-to-Wiki-Pipeline.md
│       │   ├── Wiki-Note-Quality-Checklist.md
│       │   ├── Wiki-Page-Type-Guide.md
│       │   └── Wiki-Version-Management.md
│       ├── handoff/  [2 files]
│       │   ├── _模板.md
│       │   └── 雅思真题测试训练-handoff.md
│       ├── quickref/  [2 files]
│       │   ├── B2-High-Frequency-Chunks.md
│       │   └── Resume-Adaptation-Guide-for-40s-Engineer.md
│       ├── reports/  [2 files]
│       │   ├── README.md
│       │   └── Repository-Improvement-Report.md
│       ├── scripts/  [19 files]
│       │   ├── create_dashboard.sh
│       │   ├── find-orphans.py
│       │   ├── gen_vault_tree.py
│       │   ├── generate-batch-list.sh
│       │   ├── merge_wiki_into_raw.py
│       │   ├── monthly_maintenance.sh
│       │   ├── README.md
│       │   ├── step4_merge.sh
│       │   ├── step5_properties.sh
│       │   ├── step6_journal_and_moc.sh
│       │   ├── step7_cleanup.sh
│       │   ├── step7b_inbox_and_archive.sh
│       │   ├── triage_inbox.sh
│       │   ├── update-moc.py
│       │   ├── update-tracker.sh
│       │   ├── vault-tree.cmd
│       │   ├── vault_audit.py
│       │   ├── weekly_maintenance.ps1
│       │   └── weekly_maintenance.sh
│       ├── skills/  [7 files]
│       │   ├── 2026-08-07-Kimi Widget.md
│       │   ├── CHANGELOG.md
│       │   ├── conversion-agent.skill.md
│       │   ├── multi-type-conversion.skill.md
│       │   ├── page-type-decision.skill.md
│       │   ├── README.md
│       │   └── wiki-conversion.skill.md
│       ├── Specs/  [1 files]
│       │   └── 雅思主题训练单元生成规范（Spec）.md
│       ├── tracking/  [1 files]
│       │   └── Conversion-Tracker.md
│       ├── 01-Inbox目录结构.md
│       ├── 2026-08-04-daily-ielts-speaking-design.md
│       ├── Architecture.md
│       ├── Changelog.md
│       ├── Final-Structure-Guide.md
│       ├── flashcard_design_guide.md
│       ├── MOC-Meta.md
│       ├── MOC-Thinking.md
│       ├── Onboarding.md
│       ├── pathtree.txt
│       ├── regenerate-mocs.sh
│       ├── SCHEMA.md
│       ├── 目录结构说明.md
│       └── 知识库定期维护操作指导书.md
├── .git
├── .gitattributes
├── .gitignore
├── .gitmessage
├── .gitmodules
├── .markdownlint.json
├── AGENTS.md
├── AI-Agent-Tips-Batch-02.md
├── BBC听力.md
├── CLAUDE.md
├── Dashboard++.md
├── HOME.md
├── Maker Zero学习笔记.md
├── ME.md
└── 暗时间阅读笔记.md
```

---

## 3. 附录：.trash（0 个文件，仅供核对，不参与审批）

```text
```

---

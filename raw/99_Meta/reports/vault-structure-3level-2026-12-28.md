# 仓库目录：结构报告

- 生成：2026-12-28
- 脚本：`gen_vault_tree.py`（只读，可重复运行）
- 范围：`D:\Vaults\obsidianDoc26`；排除 `.git`、`.obsidian` 及 agent/工具状态目录（`.claude*`、`.agents`、`.opencode`、`.omo`、`.sisyphus`、`.agent-state`、`.copilot`）；.trash 单列附录
- 内容文件：**2256** 个（含 `.md`、附件、脚本、zip 等）
- 概览深度：3（root=0），该深度目录下的直接文件均列出
- 排序：目录在前、文件在后，各组按名称不区分大小写排序
- 格式：`├──` / `└──`；目录后 `[N files]` 为该目录及其子目录的文件总数

## 0. 给审批模型的提示（可整段粘贴）

请审查这份仓库结构：(1) 是否存在职责重叠/重复层级；(2) 哪些目录应合并、拆分或改名；(3) 哪些文件看起来是失效/空文件/临时文件；(4) 命名是否一致；(5) 提出按优先级排序的修改建议（每条注明路径与理由）。请先给结论（可按现状使用 / 需小修改 / 需重构），再给建议。

---

## 1. 结构概览（目录深度 3；直接文件均列出）

```text
├── 01_Inbox/  [71 files]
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
│   ├── 三行滤网协议.md
│   ├── 两分钟启动与状态保持.md
│   ├── 元小说.md
│   ├── 功能降维与黑箱化.md
│   ├── 单目录加反向链接阈值.md
│   ├── 卡片式.md
│   ├── 压缩为直觉单元.md
│   ├── 合集命名与内容流转规范.md
│   ├── 启动延迟的隐形成本.md
│   ├── 复合词和固定搭配.md
│   ├── 外贸行业前景分析.md
│   ├── 存放决策的摩擦系数.md
│   ├── 季度减法冲刺.md
│   ├── 孤岛笔记的零溢出效应.md
│   ├── 强制三元出链与母节点先行.md
│   ├── 强制复述与句法内化.md
│   ├── 微习惯的物理封装.md
│   ├── 情境依赖检索.md
│   ├── 我在X时犯过的7个愚蠢错误.md
│   ├── 手抄三篇对话 1.md
│   ├── 手抄三篇对话.md
│   ├── 株洲科能外贸销售准备.md
│   ├── 每日独白与迭代频率.md
│   ├── 短交传训练材料.md
│   ├── 组合语法冗余.md
│   ├── 结构涌现优先于预设.md
│   ├── 英语分类记忆的检索失败.md
│   ├── 虚假熟悉度陷阱.md
│   ├── 认知工作流外化与封装复盘.md
│   ├── 认知带宽审计.md
│   ├── 语境切换损耗.md
│   ├── 通用型12核心问题AI示范.md
│   ├── 部门化房间逻辑.md
│   └── 静态存储与动态引擎之辨.md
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
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── obsidian-cli/  [2 files]
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── obsidian-markdown/  [5 files]
│       │   ├── LICENSE
│       │   └── SKILL.md
│       ├── openartifacts-publish/  [7 files]
│       │   ├── _Index_of_openartifacts-publish.md
│       │   ├── openartifacts-publish.cmd
│       │   ├── openartifacts-publish.ps1
│       │   ├── openartifacts-publish.sh
│       │   └── SKILL.md
│       └── _Index_of_skills.md
├── ielts-75/  [历史快照；已迁移至 raw/01_Projects/IELTS-Prep/IELTS-7.5/，116 files]
│   ├── learning-records/  [3 files]
│   │   ├── 0001-initial-state.md
│   │   ├── 0002-course-full-generated.md
│   │   └── 0003-materials-library-generated.md
│   ├── lessons/  [11 files]
│   │   ├── 0001-diagnostic.html
│   │   ├── 0002-connected-speech.html
│   │   ├── 0003-speaking-part1.html
│   │   ├── 0004-speaking-part2.html
│   │   ├── 0005-speaking-part3.html
│   │   ├── 0006-listening-section12.html
│   │   ├── 0007-listening-paraphrase.html
│   │   ├── 0008-listening-section34.html
│   │   ├── 0009-speaking-pronunciation.html
│   │   ├── 0010-speaking-part2-mastery.html
│   │   └── 0011-mock-exam-sprint.html
│   ├── materials/  [96 files]
│   │   ├── 留学/  [30 files]
│   │   ├── 移民工作/  [30 files]
│   │   ├── 通用/  [35 files]
│   │   └── 00-使用指南.md
│   ├── GLOSSARY.md
│   ├── materials-plan.md
│   ├── MISSION.md
│   ├── NOTES.md
│   ├── plan.md
│   └── RESOURCES.md
├── raw/  [1745 files]
│   ├── 01_Projects/  [214 files]
│   │   ├── Anki-Cards/  [2 files]
│   │   │   ├── IELTS-Super-Cards-The-Harvard-Edition.md
│   │   │   └── 从LLM历史中提取高价值内容0530_雅思口语超级卡.md
│   │   ├── Codex/  [1 files]
│   │   │   └── obsidianDoc26整体目录结构.md
│   │   ├── Decision-Profile/  [21 files]
│   │   │   ├── MOC-Decision-Profile.md
│   │   │   ├── Profile.md
│   │   │   └── README.md
│   │   ├── IELTS-Prep/  [174 files]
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
│   ├── 02_Areas/  [311 files]
│   │   ├── Atomic/  [38 files]
│   │   │   ├── Agent 应按触发条件动态路由到最匹配的技能画像.md
│   │   │   ├── Agent 技能路由 主索引.md
│   │   │   ├── Harness把确定性逻辑交给代码、把推理拆成极简专职Prompt.md
│   │   │   ├── Harness框架可归四类且类别比具体产品更持久.md
│   │   │   ├── Harness让代码掌控制权、LLM降级为循环内推理算子.md
│   │   │   ├── Harness运行时按状态记忆与观察动态组装Prompt.md
│   │   │   ├── LLM 与 Agentic 工程 主索引.md
│   │   │   ├── LLM应用按基础Prompt到高级Prompt到Agentic Harness三阶段叠加演进.md
│   │   │   ├── Prompt工程是微观指令设计、Agentic Harness是宏观控制外骨骼.md
│   │   │   ├── 优秀程序员的差距常在基础工具的熟练运用而非语言算法.md
│   │   │   ├── 判断性知识是经验压缩后的快速判断而非神秘直觉.md
│   │   │   ├── 十类技能揭示的认知工作类型与维度.md
│   │   │   ├── 口语材料应用 Full Frame Prompt 三库并按自动化晋级.md
│   │   │   ├── 口语流利度来自整体提取的高频语块而非单词拼装.md
│   │   │   ├── 口语训练应三阶段撤支架：全码可见到隐藏全码句到清空全码库.md
│   │   │   ├── 口语训练应照全码到简码逐步撤支架.md
│   │   │   ├── 口语语块应按意义到结构到声音到实战四层逐层撤提示.md
│   │   │   ├── 基础工具与可编程环境 主索引.md
│   │   │   ├── 基础工具原则同样适用于研究写作等任何知识生产.md
│   │   │   ├── 基础工具可归三组主功能：固化保存与处理组合与验证定位.md
│   │   │   ├── 好的第二大脑不仅收集信息更要记录采纳舍弃与上下文绑定判断.md
│   │   │   ├── 学Harness须吃透四机制：控制循环、状态持久化、工具沙箱、错误自愈.md
│   │   │   ├── 对熟练工具的三种误读：追工具只学CLI让工具代想.md
│   │   │   ├── 我的判断层让第二大脑从信息收藏变为可复用的判断记录.md
│   │   │   ├── 技能画像由人设触发条件输入上下文输出风格四要素构成.md
│   │   │   ├── 无高质量Prompt则Harness失精度、无Harness则Prompt有上限.md
│   │   │   ├── 显性知识是文档规则事实、默会知识是行动依赖的隐性模型.md
│   │   │   ├── 用六问模板把默会感觉转为可观察判断标准.md
│   │   │   ├── 程序性知识可部分写成指南但真正掌握靠观察模仿反馈.md
│   │   │   ├── 精英优势来自环境与网络而非天赋且换环境未必有效.md
│   │   │   ├── 精英学术环境传递的七类默会知识.md
│   │   │   ├── 精英感是隐蔽的默认前提而非外在符号.md
│   │   │   ├── 练口语别只练简码也别永远留全码（先显性后自动化）.md
│   │   │   ├── 英语口语训练 主索引.md
│   │   │   ├── 让工作环境本身可被编程组合复用.md
│   │   │   ├── 输入法六类元素可逐层映射成口语训练拆解模板.md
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
│   │   │   ├── 2026-07-15 适合雅思的综艺.md
│   │   │   ├── _Index_of_Research.md
│   │   │   ├── git-commit-strategy.md
│   │   │   ├── git-workflow-commit-checklist.md
│   │   │   ├── HACF-style.md
│   │   │   ├── 环球旅行模板分析与优化方案.md
│   │   │   ├── 环球旅行模板变体指南.md
│   │   │   └── 财报研报来源.md
│   │   ├── Tools/  [34 files]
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
│   ├── 20_Prompts/  [9 files]
│   │   ├── IELTS-8.5-Speaking-Corpus-Generation-Rules.md
│   │   ├── IELTS-Official-Speaking-Question-Set-Generator.md
│   │   ├── KM-4D-Note-Restructuring-Assistant.md
│   │   ├── KM-Knowledge-Graph-Synapse-Builder.md
│   │   ├── KM-Note-Structuring-Engine.md
│   │   ├── KM-Universal-Knowledge-Refiner.md
│   │   ├── KM-Universal-Note-Restructuring-Engine.md
│   │   ├── KM-Zettelkasten-Card-Generator.md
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
│   └── 99_Meta/  [59 files]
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
│       ├── reports/  [1 files]
│       │   └── Repository-Improvement-Report.md
│       ├── scripts/  [17 files]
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
│       │   ├── vault_audit.py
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

## 3. 附录：.trash（204 个文件，仅供核对，不参与审批）

```text
.trash/!Password的替代版本Bitwarden.md
.trash/0-Vault-Logo/.placeholder
.trash/111.md
.trash/123123.md
.trash/200字卡片笔记.md
.trash/2026-02-07.md
.trash/2026-03-11.md
.trash/2026-03-12-Journals.md
.trash/2026-03-13-Journals.md
.trash/2026-03-14-Journals.md
.trash/2026-03-15-Journals.md
.trash/2026-03-16-Journals.md
.trash/2026-03-18-Journals.md
.trash/2026-03-21.md
.trash/2026-03-23.md
.trash/2026-04-30-INTJ+ENTP.md
.trash/2026-05-02-论文查找.md
.trash/2026-06-17.md
.trash/2026-06-26.md
.trash/2026-07-02.md
.trash/2026-07-30-VRM数字人桌宠工具.md
.trash/2026-08-18.md
.trash/20260827_213328_补全笔记的frontmatter部分.md
.trash/20_Prompts/copilot/conversations/20260629_210919_Bilingual_Wiki_Concept_Materials.md
.trash/222.md
.trash/99_Meta.md
.trash/agent__20260827_114838_第_1_步_·_单元_2_Part_2_复述（Bilibili_创作者题）.md
.trash/agents-main/.claude-plugin/marketplace.json
.trash/agents-main/.github/CODE_OF_CONDUCT.md
.trash/agents-main/.github/CONTRIBUTING.md
.trash/agents-main/.github/FUNDING.yml
.trash/agents-main/.github/ISSUE_TEMPLATE/bug_report.yml
.trash/agents-main/.github/ISSUE_TEMPLATE/config.yml
.trash/agents-main/.github/ISSUE_TEMPLATE/feature_request.yml
.trash/agents-main/.github/ISSUE_TEMPLATE/moderation_report.yml
.trash/agents-main/.github/ISSUE_TEMPLATE/new_subagent.yml
.trash/agents-main/.gitignore
.trash/Archive在线搜索技巧-在线音频.md
.trash/Attachments/Drawing-2026-05-31-11.23.11.excalidraw.md
.trash/Attachments/Pasted-image-20260531112210.png
.trash/Attachments/Pasted-Image-20260531112354_337.png
.trash/Bash命令行脚本Curation.md
.trash/Changelog.md
.trash/Developing-a-Small-5-Acre-Homestead-to-Feed-Us-in-Uncertain-Times.md
.trash/DocFramework/00-Home.md
.trash/DocFramework/00-Templates/annotated-doc-template.md
.trash/DocFramework/00-Templates/frontmatter-template.md
.trash/DocFramework/Diataxis/00-Index.md
.trash/DocFramework/Diataxis/01-Original/.gitignore
.trash/DocFramework/Diataxis/01-Original/.readthedocs.yaml
.trash/DocFramework/Diataxis/01-Original/_static/diataxis.css
.trash/DocFramework/Diataxis/01-Original/_templates/page.html
.trash/DocFramework/Diataxis/01-Original/application.rst
.trash/DocFramework/Diataxis/01-Original/CITATION.cff
.trash/DocFramework/Diataxis/01-Original/colophon.rst
.trash/DocFramework/Diataxis/01-Original/compass.rst
.trash/DocFramework/Diataxis/01-Original/complex-hierarchies.rst
.trash/DocFramework/Diataxis/01-Original/conf.py
.trash/DocFramework/Diataxis/01-Original/diataxis.png
.trash/DocFramework/Diataxis/01-Original/explanation.rst
.trash/DocFramework/Diataxis/01-Original/favicon.png
.trash/DocFramework/Diataxis/01-Original/foundations.rst
.trash/DocFramework/Diataxis/01-Original/how-to-guides.rst
.trash/DocFramework/Diataxis/01-Original/how-to-use-diataxis.rst
.trash/DocFramework/Diataxis/01-Original/images/acquisition-application.png
.trash/DocFramework/Diataxis/01-Original/images/action-cognition.png
.trash/DocFramework/Diataxis/01-Original/images/always-complete.jpg
.trash/DocFramework/Diataxis/01-Original/images/anselmo.jpg
.trash/DocFramework/Diataxis/01-Original/images/axes-of-needs.png
.trash/DocFramework/Diataxis/01-Original/images/bookshelves.jpg
.trash/DocFramework/Diataxis/01-Original/images/diataxis-white-416.png
.trash/DocFramework/Diataxis/01-Original/images/diataxis-white-original.png
.trash/DocFramework/Diataxis/01-Original/images/diataxis-white.png
.trash/DocFramework/Diataxis/01-Original/images/diataxis.png
.trash/DocFramework/Diataxis/01-Original/images/lasagne.jpg
.trash/DocFramework/Diataxis/01-Original/images/map-movement.png
.trash/DocFramework/Diataxis/01-Original/images/mcgee.jpg
.trash/DocFramework/Diataxis/01-Original/images/old-recipe.jpg
.trash/DocFramework/Diataxis/01-Original/images/operation.jpg
.trash/DocFramework/Diataxis/01-Original/images/overview-explanation.png
.trash/DocFramework/Diataxis/01-Original/images/overview-how-to.png
.trash/DocFramework/Diataxis/01-Original/images/overview-reference.png
.trash/DocFramework/Diataxis/01-Original/images/overview-tutorials.png
.trash/DocFramework/Diataxis/01-Original/images/partial-collapse.png
.trash/DocFramework/Diataxis/01-Original/images/suture.jpg
.trash/DocFramework/Diataxis/01-Original/images/total-collapse.png
.trash/DocFramework/Diataxis/01-Original/images/two-dimensions.png
.trash/DocFramework/Diataxis/01-Original/images/wheat.jpg
.trash/DocFramework/Diataxis/01-Original/index.rst
.trash/DocFramework/Diataxis/01-Original/LICENSE.rst
.trash/DocFramework/Diataxis/01-Original/make.bat
.trash/DocFramework/Diataxis/01-Original/Makefile
.trash/DocFramework/Diataxis/01-Original/map.rst
.trash/DocFramework/Diataxis/01-Original/quality.rst
.trash/DocFramework/Diataxis/01-Original/README.rst
.trash/DocFramework/Diataxis/01-Original/reference-explanation.rst
.trash/DocFramework/Diataxis/01-Original/reference.rst
.trash/DocFramework/Diataxis/01-Original/requirements.txt
.trash/DocFramework/Diataxis/01-Original/spelling_wordlist.txt
.trash/DocFramework/Diataxis/01-Original/start-here.rst
.trash/DocFramework/Diataxis/01-Original/theory.rst
.trash/DocFramework/Diataxis/01-Original/tutorials-how-to.rst
.trash/DocFramework/Diataxis/01-Original/tutorials.rst
.trash/DocFramework/Diataxis/02-Annotated/start-here.md
.trash/DocFramework/Diataxis/03-Exercises/classification-practice.md
.trash/DocFramework/Google-Style-Guide/00-Index.md
.trash/DocFramework/Google-Style-Guide/01-Original/about-this-guide.md
.trash/DocFramework/Google-Style-Guide/01-Original/highlights.md
.trash/DocFramework/Google-Style-Guide/02-Annotated/highlights.md
.trash/DocFramework/Google-Style-Guide/03-Exercises/before-after.md
.trash/DocFramework/Microsoft-Style-Guide/00-Index.md
.trash/DocFramework/Microsoft-Style-Guide/01-Original/welcome.md
.trash/DocFramework/Microsoft-Style-Guide/01-Original/word-choice.md
.trash/DocFramework/Microsoft-Style-Guide/02-Annotated/welcome.md
.trash/DocFramework/Microsoft-Style-Guide/03-Exercises/word-choice.md
.trash/Drawing-2026-03-04-22.57.32.excalidraw.md
.trash/Drawing-2026-03-04-23.50.09.excalidraw.md
.trash/Drawing-2026-03-04-23.53.58.excalidraw.md
.trash/Drawing-2026-03-04-23.54.19.excalidraw.md
.trash/Drawing-2026-03-04-23.56.03.excalidraw.md
.trash/Drawing-2026-03-04-23.56.37.excalidraw.md
.trash/Drawing-2026-03-04-23.57.04.excalidraw.md
.trash/Drawing-2026-03-05-00.00.29.excalidraw.md
.trash/Drawing-2026-03-05-00.15.32.excalidraw.md
.trash/Excalidraw/Template.excalidraw.md
.trash/Family/Guests/Guest list.md
.trash/Family/Objectives/Education Plan.md
.trash/Family/Objectives/Family Calendar.md
.trash/Family/Objectives/Family Recipes.md
.trash/Family/Objectives/Yearly Budget.md
.trash/Family/Recipes/Almond Peanut Butter.md
.trash/Family/Recipes/Smores.md
.trash/Family/Recipes/Spicy-Sweet Buffalo Popcorn.md
.trash/Family/Vacations/Austria.md
.trash/Family/Vacations/Peru.md
.trash/Family/Vacations/Texas.md
.trash/heuristic-calibration.md
.trash/How-I-Organize-My-Life---The--LAZI--Productivity-System.vtt
.trash/images/dashboard-snapshot.png
.trash/images/home.jpg
.trash/images/Kitchen.jpeg
.trash/images/Smores.jpeg
.trash/images/Spicy popcorn.jpeg
.trash/images/YouTubeFromSergio.png
.trash/incident-responder.md
.trash/LICENSE.md
.trash/long-horizon-tasks.md
.trash/MOC-Anki.md
.trash/obsidianDoc26_backup_20260626_114513.tar.gz
.trash/Pasted-image-20260430133539.png
.trash/Pasted-image-20260430133610.png
.trash/Personal Projects/Learning/Early American History.md
.trash/Personal Projects/Learning/Spanish - Entry Level.md
.trash/Personal Projects/Remodeling/Bathroom Remodel.md
.trash/Personal Projects/Remodeling/Paint entryway.md
.trash/Personal Projects/Remodeling/Project X Definition and Specifications.md
.trash/Personal Projects/Remodeling/Research building Garage.md
.trash/Personal Projects/Writing/5 ways to love PKM more.md
.trash/Prompt 工程.md
.trash/README 2.md
.trash/README.md
.trash/Research/What is Spaced Repetition and How to use it.md
.trash/scripts/orchestration/__pycache__/agent-team-coordinator.cpython-312.pyc
.trash/scripts/orchestration/__pycache__/context-bridge.cpython-312.pyc
.trash/scripts/orchestration/__pycache__/result-synthesizer.cpython-312.pyc
.trash/scripts/orchestration/agent-team-coordinator.py
.trash/scripts/orchestration/context-bridge.py
.trash/scripts/orchestration/research-launcher.sh
.trash/scripts/orchestration/result-synthesizer.py
.trash/scripts/orchestration/start_research.py
.trash/scripts/orchestration/test-agents.sh
.trash/scripts/Research/outputs/research-context.json
.trash/seo-authority-builder.md
.trash/statics/Pasted-Image-20260305003750_093.png
.trash/statics/攀藤食蜜图.png
.trash/TD-Excalidraw图表生成PROMPT.md
.trash/Template.excalidraw.md
.trash/Tools/Vault diagnostics.md
.trash/Untitled 2.md
.trash/Untitled 3.md
.trash/Untitled-1-2.md
.trash/Untitled-2.canvas
.trash/Untitled-2.md
.trash/Untitled-2026-03-06-1956.excalidraw
.trash/Untitled-3.canvas
.trash/Untitled-6.md
.trash/Untitled.canvas
.trash/Untitled.md
.trash/Work/Budget/Q1 2022.md
.trash/Work/Budget/Q2 2022.md
.trash/Work/Budget/Q3 2022.md
.trash/Work/Budget/Q4 2022.md
.trash/Work/Personnel/Bill Hansen.md
.trash/Work/Personnel/Brad Jefferson.md
.trash/Work/Personnel/Olga Olson.md
.trash/Work/Personnel/Sally Smith.md
.trash/Work/Projects/Cloud backup.md
.trash/Work/Projects/Firewall upgrades.md
.trash/Work/Projects/IT Cybersecurity training.md
.trash/xlsx.md
.trash/Ω CHANGELOG.md
.trash/数据团队端到端的业务场景.md
.trash/格言联璧.md
.trash/精英感_20260822_210012.png
```

---

> 完整全深度版本：`vault-structure-full-2026-12-28.md`（含全部文件名 与 .trash 附录）。

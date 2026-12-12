# 美商校准库 · Aesthetic Calibration Library

**定位：`aesthetic-style` skill 的数据层 / 缓存，不是 agent，也不是静态知识库。**

架构（2026-12-12 定调）：美商这套设计成 skill 更合理。接口极简——
用户说想要哪家风格（厂商/朝代/品牌），AI 当场检索官方规范与代表作、
提炼令牌+组件语法、按语法交付、外锚判定（skill v2，目标贴合 90%）；本库只沉淀检索与反馈的结果：
`profiles/` 是检索缓存，`cases/` 是用户打回/接受的反馈记录，
`review.py` 是交付前自查工具。流程与硬规则在 skill 里：
`~/workspace/custom-skills/aesthetic-style/SKILL.md`。

> **English abstract** — This is the data layer behind the `aesthetic-style`
> skill. The interface is minimal: the user names a style (a vendor, a dynasty,
> a brand), and the AI retrieves that style on demand — official guidelines,
> representative works, design analysis — distills visual tokens, delivers
> against them, and self-checks before shipping. This library is the cache
> and feedback log for that loop: `profiles/` caches verified style retrievals,
> `cases/` records why the human accepted or rejected each deliverable,
> `review.py` is the pre-delivery checklist runner. Existing open-source
> "AI aesthetics" work is mostly *scoring models* (LAION aesthetic-predictor,
> PickScore, NIMA) that predict how beautiful an image is; none of them
> records why a specific user rejected a deliverable or turns that into
> executable rules. That feedback loop is what lives here.

## 为什么需要它

AI 返工很多时候不是技术做不到，而是交付物不好看、没判断：配色沿用了上一个
项目、动效生硬、第一版漏了手感标准、探针通过就报"修好了"、拿自定色板
冒充厂商风格、素材拼贴没有统一基调。技术能力够、审美判断不够，
缺的不是模型，也不是一个常驻 agent，而是一套**按需检索 + 反馈校准**的
skill 流程，和它沉淀下来的缓存数据。

与美学打分模型的区别：

| | 打分模型（LAION/PickScore/NIMA） | 美商校准库（本项目） |
|---|---|---|
| 回答的问题 | 这张图美不美（通用人群） | 这个用户会不会打回、为什么 |
| 数据来源 | 大规模人群标注 | 单个用户的真实决策与打回记录 |
| 产出 | 一个分数 | 规则 + 反例 + 自查清单 |
| 用在何时 | 生成后筛选 | 交付前自审、动手前定标准 |
| 能否积累 | 固定权重 | 每轮反馈都更新案例与规则 |

## 架构：按需检索接口（skill）+ 数据层（本库）

```
用户一句话：「仿三星风格做个空间」/「按宋的审美做封面」
        │
        ▼
┌─ aesthetic-style skill ─────────────────────────────────────┐
│ ① 查缓存 profiles/ 有无核实版（带官方出处、未过期）          │
│      有 ──────────────────────────────┐                     │
│      无/过期 ▼                        │                     │
│ ② 实际检索：官方规范原文 > 代表作 > 设计分析（二手标注）      │
│    每条规则标出处，查不到写「未公开/未核实」，不凭印象填数值  │
│    检索结果写回 profiles/ 成为新缓存                         │
│      │                                                      │
│      ▼ ◄────────────────────────────────┘                     │
│ ③ 提炼令牌目录 + 组件语法 + 统一基调（三层，缺一降级骨架版）│
│ ④ 按语法交付：厂商模式自有配方默认关闭，逐组件 checklist 核验 │
│ ⑤ 外锚判定三关：语法核验/遮字第三方判定/像素锚点，只报状态   │
└─────────────────────────────────────────────────────────────┘
        │
        ▼
用户验收 ── 接受 → cases/ 标正例，缓存可信度 +1
        └─ 打回 → ⑥ cases/ 新增案例（保留用户原话）→ 提炼规则
                  → rules/ 与 laoda profile 更新 → 下次检索/交付复用
```

要点：**不预囤静态审美知识**。预建 profile 只是缓存——检索过的沉淀下来，
没检索过的现查；复杂的是检索与核实的质量，不是库的大小。
流程细节与硬规则（分数诚实、基调统一、视觉令牌层、先检索后写）
见 skill：`~/workspace/custom-skills/aesthetic-style/SKILL.md`。

## 缓存与规则来源构成

三层来源，优先级从高到低（冲突时高层覆盖低层）：

1. **用户真实案例**（`cases/`）：单个用户的审美决策与打回记录，校准信号最强。
2. **按需检索的风格缓存**（`profiles/` + `rules/rules.md` 下半）：每次
   检索官方规范/代表作后沉淀的 profile。当前缓存有大厂 10 家核实版
   （Apple、Google、Meta、字节、腾讯、阿里、微软、三星、任天堂、
   无印良品，2026-12-12 逐条核对官方指南）；朝代/品牌等新风格
   不预建，用户点名时现查现存。只提炼原则、数值与形制语言，
   不复制厂商的图标/字体/素材文件。
3. **打分模型（可选自动打分层）**：LAION aesthetic-predictor、PickScore、NIMA
   等美学打分模型可作为交付前的自动初筛（图片类交付物），分数只作参考，
   不替代规则自审，更不覆盖用户判断。

## profiles：检索缓存（不是预建知识库）

每个 profile 是一次风格检索的沉淀：一套带出处的规则集，放在 `profiles/` 下。
用户点名某风格时，skill 先查这里有无核实版缓存；有就直接用，
没有或过期就实际检索后写回。交付时也可**叠加**：风格令牌打底 +
个人校准覆盖手感类冲突项（先例：按压手感 0.95 覆盖 better-motion 0.96，
见 cases/003）；但指定风格时色板/字体/组件必须来自风格令牌，
个人「独立色板」不许另起炉灶（见 cases/008）。

### 当前缓存矩阵（11 套）

| profile | 厂商 / 体系 | 美学关键词 |
|---|---|---|
| `laoda`（默认） | 用户个人校准（案例提炼） | 真实判断、独立色板、手感优先 |
| `apple` | Apple HIG | 克制、材质分层、系统字阶 |
| `google` | Material Design 3 | 色彩角色、4dp 网格、强调缓动 |
| `meta` | Meta 设计规范 | 清晰优先、平台一致、无障碍底线 |
| `bytedance` | 字节跳动 Arco Design | 清晰高效、信息密度、克制蓝 |
| `tencent` | 腾讯 TDesign | 包容多元、科技蓝、稳重亲和 |
| `alibaba` | 阿里 Ant Design | 确定自然、秩序感、中后台效率 |
| `microsoft` | 微软 Fluent Design | 材质光影、深度层级、自然亲和 |
| `samsung` | 三星 One UI | 单手友好、大屏分区、圆润卡片 |
| `nintendo` | 任天堂游戏 UI（原则归纳） | 即时反馈、色彩活力、零学习成本 |
| `muji` | 无印良品极简（原则归纳） | 极简、留白、自然材质、无品牌感 |

### 大厂对比矩阵（2026-12-12 实际检索官方指南核实）

十家 profile 已逐条核对官方设计指南原文：规则带出处链接，
数值错的已修正，官方未公开的写「未公开/未核实」，不凭印象填。
任天堂/无印良品无公开规范，为权威分析的原则归纳并已标注。
每家的设计哲学、因果（产品形态/用户/商业模式如何塑造审美）、
来源清单见各 profile 文件。

| 项 | Apple | Google | Meta | 微软 | 字节 | 腾讯 | 阿里 | 三星 | 任天堂 | 无印良品 |
|---|---|---|---|---|---|---|---|---|---|---|
| 哲学 | 让路内容、系统一致 | 个性/适应/表现 | 熟悉打底、创新放行 | 每平台自然、为专注 | 一致/韵律/清晰/开放（官网原文未核实） | 包容/多元/进化/连接 | 自然/确定性/意义感/生长性 | Focus/自然交互/视觉舒适/响应 | 一眼看懂、立刻好玩（归纳） | 空、这样就好（归纳） |
| 色彩 | 系统色自适应，无单一主色 | color roles 动态生成、成对保对比 | 双模式、避纯黑白 | 中性+品牌 token | 主色 #165DFF，四分法 | 主色 #0052D9，文字黑透明度四级 | 主色 #1677FF 种子派生 | 系统蓝 #0381FE 等，色板未全公开 | 未公开 | 素材本色，红仅标识 |
| 圆角 | 同心圆角+capsule，无统一阶梯 | 0/4/8/12/16/20/28/32/48/full | 未公开 | 0/2/4/8/12px/50% | 2/4/8px | Web 2/3/6/9/12px | 基础 6，大 8 小 4 | dp 未公开 | 未公开 | 未公开 |
| 字体 | 34→11pt 文本样式+Dynamic Type | 15+15 样式，数值未核实 | Inter，≥14px/舒适≥18px | Web 10–68px 三字重 | 12/13/14/16/20/24，正文 14 | body 12/14/16，正文 14/22 | 正文 14/22，标题至 38 | sp 未公开 | 未公开 | 未公开 |
| 间距 | 无统一基准，padding 约 12/24pt | 8dp 尺度，边距 16/24dp | 无基准，命中 48/主控件 60dp | 4px 基准 ramp | spacing 2px 步进 | spacer 基准 8px | 纵向 8px 基础间距 | 基准未公开 | 未公开 | 未公开 |
| 动效 | 有目的/可选/可减弱，无数值 | 50–600ms 三档+emphasized | 防动晕，无数值 | 功能/自然原则，无 ms 表 | 0.1–0.5s 五档 | 0.2/0.24/0.28s | 0.1/0.2/0.3s | 100–500ms | 短而跟手+音效（归纳） | 未公开 |
| 组件 | Liquid Glass 导航层 | FAB/导航/chips/状态层 | UI Set 语义按钮 | Mica/Acrylic/shadow2–64 | 按钮五型×四状态 | 多端同 token | 三层 token 派生、二次确认 | 确认对话框底部/信息中央 | 行列网格、默认肯定项（归纳） | 简单包装、去 logo |
| 场景 | Apple 平台、内容优先 | Android/跨平台主题化 | XR 与低精度输入 | 生产力跨设备 | 企业中后台 | 多业务线多端一致 | 中后台数据密集 | 大屏单手、系统应用 | 游戏/新手友好 | 零售/生活方式 |

区分要点：国内三家（字节/腾讯/阿里）规范最「数值化」——主色、圆角、
字阶、动效全有 token，因为要支撑多业务线协作；Apple/Google/微软
给的是系统与原则，数值留给平台适配；Meta 公开的只有 Horizon OS（XR），
社交产品无公开数值规范；三星公开的是布局哲学而非 token；
任天堂/无印良品的美学在产品与品牌里，不在文档里。
选 profile 时先看你的产品形态像谁，再看数值。

```bash
python3 review.py --list-profiles                                   # 全部可用厂商
python3 review.py --profile nintendo examples/sample-delivery.json
python3 review.py --profile muji,laoda examples/sample-delivery.json  # 叠加，laoda 覆盖冲突
```

### 开放缓存：任意风格现查现存

缓存是开放的，不限于现有 11 套：**任意厂商、朝代、设计师或品牌美学
都可以被点名**，skill 当场检索（官方规范 > 代表作 > 设计分析）后
按 `profiles/TEMPLATE.md` 格式写回 `profiles/<风格名>.md` 成为新缓存。
review.py 启动时自动扫描 `profiles/*.md` 解析规则表注册，
**新增风格不用改任何代码**，即可被 `--profile` 选中并多选叠加。

完整教程（命名规范、数值诚实标注、提交方式）见
[CONTRIBUTING.md](CONTRIBUTING.md)。

## 怎么用

正常入口是 skill：用户说想要哪家风格，AI 按
`~/workspace/custom-skills/aesthetic-style/SKILL.md` 的流程走
（查缓存 → 检索留痕 → 提炼令牌+组件语法+基调 → 按语法交付 → 外锚判定 → 反馈回流）。
下面是数据层的手工操作方式。

### 记录一个新案例

复制 `cases/TEMPLATE.md`，按模板填写。原则：**只写真实发生过的判断**，
不编造用户偏好；素材不够宁可少写。用户原话尽量保留，那是校准信号本身。

### 交付前自审

```bash
# 用检查清单 JSON 自审（格式见 examples/sample-delivery.json）
python3 review.py examples/sample-delivery.json

# 扫描一段交付物描述文本里的反模式关键词
python3 review.py --text "新空间沿用了群聊的橙色 #E89565，按压缩放 0.96"

# 跑内置示例
python3 review.py --demo
```

输出：清单核验结果（review.py 的分数只代表清单符合度，不代表作品
美不美；skill v2 起交付只报外锚三关状态，不报百分制分数，见 cases/007）、逐项通过/警告/失败、每条失败对应的规则与修改建议。

### 提炼/更新规则

新案例写完后，检查 `rules/rules.md`：已有规则能覆盖 → 给规则加来源案例；
覆盖不了 → 新增规则（带自查问题和反模式）。规则与用户当次判断冲突时，
以用户判断为准，并把冲突本身记成案例（见 cases/003）。

## 目录结构

```
aesthetic-calibration/          # aesthetic-style skill 的数据层/缓存
├── README.md            # 本文件
├── cases/               # 反馈记录：审美决策案例（真实记录）
│   ├── TEMPLATE.md      # 案例模板
│   └── 00X-*.md         # 种子案例
├── rules/
│   └── rules.md         # 提炼规则库（用户规则 + 风格规范，分类清单）
├── profiles/            # 检索缓存：已核实风格 profile + TEMPLATE.md 模板
├── CONTRIBUTING.md      # 自建 profile 教程（命名/诚实标注/提交）
├── review.py            # 交付前自查工具（规则引擎，--profile 选风格）
└── examples/
    └── sample-delivery.json  # 自查输入示例
# skill 本体（流程与硬规则）：~/workspace/custom-skills/aesthetic-style/SKILL.md
```

## 种子案例来源

首批 10 条案例来自一位真实用户与 AI 的协作记录（2026-11 至 2026-12）：
泰安快剪的朱砂黑底、better-ui 精确值规则、按压手感冲突裁决、
每项目独立色板、新空间第一版手感标准、探针通过≠真机好看、
泰安快剪 v1 无统一基调被打回（清单 95 分冒充美商分）、
三星测试空间无视觉令牌被打回（自定色板冒充 One UI）、
Google M3 版弹出串味 Apple 被打回（换色不算换风格、容器变换真机失败）、
三星弹出与另两家几乎相同被打回（skill 没进派单简报等于没走 skill）。
细节见 `cases/`，每条都标注了来源与日期。

## 许可

MIT。案例中的个人偏好仅作示例；套用到自己的用户时，请用你自己的校准数据替换。

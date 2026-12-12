# aesthetic-style

[English](README.md) | **中文**

让 AI 按指定厂商/品牌风格交付 UI 的 agent skill——Apple、Google、三星、X、名创优品或任何一家，贴合目标约 90%。

核心思路：**风格不写死在 skill 里。** 用户输入某个大厂风格，AI 当场实际检索官方规范与代表作，提炼三层——**令牌层 + 组件语法层 + 动效层**——组装临时规格完成交付。预建 profile 库只是检索证据缓存，不是答案库。任何一家走同一条流水线，不存在「三星行了换别家失效」。

## 同内容，五种风格

同一页「泰安一日」（7 站、徒步/索道切换、详情弹出、深色模式）经 skill 流水线重做五版：

| Apple | Google（Material 3） | 三星（One UI） | 名创优品 | X |
|---|---|---|---|---|
| ![Apple](docs/images/apple.png) | ![Google](docs/images/google.png) | ![Samsung](docs/images/samsung.png) | ![MINISO](docs/images/miniso.png) | ![X](docs/images/x.png) |

| 风格 | 令牌 | 组件语法 | 动效 | 判定状态 |
|---|---|---|---|---|
| **Apple** | 分组列表 `#F2F2F7`、白卡 10px、系统蓝 `#007AFF`、毛玻璃导航 | Liquid Glass 悬浮胶囊 tab、手柄 sheet、chevron、iOS 开关 | 真弹簧积分器（速度交接、中途改目标）、玻璃动态高光 | 真机 **70 分**，比上版强，离 90 还有距离 |
| **Google** | 基线紫种子 `#6750A4`、tonal 表面、圆角阶梯、state layer | 药丸导航指示器、全圆角按钮、分段选中对勾、全宽贴底 sheet 加手柄、FAB、snackbar | emphasized 曲线、时长 token、进 400 出 200、涟漪 | 待用户判定 |
| **三星** | 浅灰 `#F2F2F2`、白卡 26px、三星蓝 `#0381FE` | 居中大标题观看区、纯文字底栏、内缩底部对话框双蓝字按钮、圆角方形徽章 | 标志曲线 `cubic-bezier(.22,.25,0,1)`、100–500ms 分档、深度模糊转场 | 用户评「这次不错」 |
| **名创优品** | 品牌红 `#ED1C24`（推断值，无公开设计系统）、奶油白、货架粉彩 | 价签卡、彩虹陈列、贴纸徽章、中间凸起购物袋底栏 | 贴纸弹出欠阻尼弹簧（自定，不计达标分子） | 待用户判定 |
| **X** | 黑白、蓝 `#1D9BF0`、粉 `#F91880`、15px/20px 正文（代表作依据） | 时间线信息流、1px 分隔线、无卡片、蓝下划线页签、黑白关注胶囊、羽毛笔 FAB | 点赞粒子爆裂、详情整页推入 | 待用户判定 |

判定为用户真机裁决，如实记录；交付 AI 不自报分数。

## 工作方式

1. **四步检索**——官方规范 → 同类美学站（llms.txt 文档、copy-paste 组件库）→ 代表作 → 三层提炼。每条令牌带出处链接、抓取日期、来源等级。用户投喂链接是正式入口：抓取、核实、提炼、存缓存。
2. **三层提炼**——令牌（色彩/字体/间距/圆角）、组件语法（13 类组件的解剖、状态、反例）、动效（曲线/弹簧、时长阶梯、转场模式、打断行为）。只换色不算换风格，组件形态必须一起换。
3. **清单交付**——派单简报必须附检查清单原文，交付说明必须回填（检索留痕、逐组件形态对照、查同形结果、三关状态）。
4. **验证三关**——语法核验 → 遮字判定（盖住文字还能认出厂商吗）→ 像素锚点。贴合判定权在用户真机，AI 只许报「待判」。

诚实规则：未核实数值不进交付物；无公开规范的厂商判 `official_absent`，推断值逐条标注；借补动效（如借 Apple 弹簧）可进交付物但不计达标分子；不报分数只报状态。

## 硬拦截

`calibration/review.py --gate` 机械强制流水线：

- 派单简报缺检查清单任一字段 → **拒发**
- 交付回填不齐、含未核实数值、推断未标依据 → **未闭环**
- 组件形态命中他厂 signature（Apple 悬浮 sheet、Google 药丸导航、三星纯文字底栏、X 蓝下划线页签、名创价签卡等）→ **串味标红**

两个真实失败案例（换色版 Google、没走 skill 的派单）做成回归夹具，门禁必须拦下，见 `calibration/reviews/gate-regression.md`。硬拦截治流程失败，不治美商上限。

## 快速开始

```bash
git clone https://github.com/zhaogaoxu527-tech/aesthetic-style.git
```

1. 把 `skill/SKILL.md` 复制进你的 agent skills 目录（Claude Code / Codex / 任何兼容 SKILL.md 的运行时）。
2. 直接点名风格：「用三星 One UI 风格做这个页面」——skill 自动走检索、提炼、清单、三关。
3. 派单与交付前先过门禁：

```bash
python3 calibration/review.py --gate <简报或交付.json>
python3 calibration/review.py --gate-selftest   # 回归夹具
```

## 仓库结构

```
skill/SKILL.md        skill 本体：检索路径、提炼模板、验证三关
calibration/
  profiles/           检索证据缓存：十家核实版 profile + 模板
  cases/              10 个真实失败案例与教训
  rules/rules.md      提炼规则（风格/动效/验证）
  review.py           规则自查 + --gate 硬拦截
  reviews/            调研存档、模型互鉴、可行度评估
docs/images/          五家风格演示截图
```

## 许可

MIT。厂商名称与设计语言归各自所有者；本项目只提炼公开文档化的设计原则，不分发厂商资产与 logo。

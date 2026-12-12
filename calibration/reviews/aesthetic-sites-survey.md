# 美学方案站调研：它们如何把美学喂给 AI（2026-12-12 实测）

前提：aesthetic-style skill 是按需检索架构——用户输入某大厂风格，AI 当场检索交付，不写死。

## 站点清单（实际访问，llms.txt 探活结果）

| 站 | llms.txt | 喂 AI 的方法 |
|---|---|---|
| liquidglass.onemorethink.dev | 200, 9.9KB | Rules for AI agents 硬规则（原样复制、只许 props、永不重实现引擎）；每组件一个动词；shadcn registry copy-paste；MIT |
| ui.shadcn.com | 200, 12.3KB | 自称 AI-Ready；Open Code+Composition+Distribution；registry 系统分发代码而非包；CLI 安装 |
| ant.design | 200, 34.8KB | llms.txt + llms-full + llms-semantic + DESIGN.md（YAML frontmatter 机器可读令牌：colors primary #1677FF 等全色板） |
| tdesign.tencent.com | 200, 5.5KB | llms.txt 是内容导航（价值观/色彩等设计指南链接），给 AI 定位页面 |
| motion.dev | 200, 67.7KB | llms.txt + 每页 .md 后缀 + Accept: text/markdown + 免费 MCP server（mcp.motion.dev）供 agent 搜文档 |
| magicui.design | 200, 37.2KB | llms.txt 组件清单直链；落地页动效组件 copy-paste |
| ui.aceternity.com | 200, 81.7KB | llms.txt + brand-facts（事实源）+ ai-recommendations 机器可读目录 + JSON API /api/components |
| arco.design | 200 但返回 SPA HTML（假 llms.txt，未真正提供） | 靠文档站本身；令牌在官方包 global.less |
| radix-ui.com | 308 → www.radix-ui.com/llms.txt | 无样式原语：只给行为/无障碍语法，视觉令牌留给使用者 |
| m3.material.io | 404（无 llms.txt） | 官方规范站，token 表在交互模块内，AI 需抓 HTML |
| developer.apple.com HIG | 无 llms.txt，HTML 200 | 官方指南，数值克制，原则为主 |
| vercel.com/geist | 页面 200；llms.txt 探活失败（未核实） | Geist 设计系统文档 |
| gsap.com | bot 墙（未核实内容） | 动效库，文档+示例 |

## 共性实现方法（所有站都用）
1. 文档即接口：llms.txt 做索引、.md 做正文、DESIGN.md/YAML 做机器可读令牌——美学先变成可抓取文本。
2. copy-paste 不重写：shadcn registry 模式——代码分发到用户项目，AI 只组装不发明，常数精确性靠源码本身保证。
3. 精确常数 + props 约束：可调的写成 props/变量，不可调的写死并明令禁止改（Liquid Glass 最极端）。
4. 组件动词/语义命名：press/merge/travel、semantic 文档——用行为语义索引组件，AI 按意图选。
5. 事实源声明：brand-facts/ai-recommendations 防 AI 编造价格/数量/名称。

## 大厂特有
- Apple/Google/三星：官方规范给原则与部分 token，不给 AI 接口（无 llms.txt），数值留白多——检索成本最高，靠代表作补。
- 国内三家：token 最数值化，Ant 已有 DESIGN.md 机器令牌，TDesign 给导航，Arco 还没跟上。
- Radix：只给行为语法不给视觉——证明语法层与令牌层可分离，正是 skill 缺的那层。

## skill 完善方案（按需检索，不写死）
检索路径（用户输入风格后）：
1. 官方规范（HIG/M3/One UI/Arco/TDesign/Ant 文档）→ 原则+官方 token，带出处留痕
2. 同类美学站（Liquid Glass/Magic UI/Aceternity/shadcn registry）→ 找该风格的现成组件实现与精确常数，能 copy 的不重写（核 LICENSE）
3. 代表作截图/产品 → 补官方不公开的密度/语法/动效语义
4. 三层提炼组装临时交付规格：令牌层（色/圆角/字阶）+ 组件语法层（anatomy/状态/反例）+ 动效层（三元组+四件套），每条标来源等级（官方/实现站/代表作推断）
缓存什么：检索证据与令牌表（带有效期）、组件语法骨架、案例反馈。不缓存：整套写死的风格包——缓存是证据库不是答案库，命中也要核版本。
防写死：skill 只存流程、检索路径、提炼模板、验证三关；风格内容永远现查，缓存过期即重查。

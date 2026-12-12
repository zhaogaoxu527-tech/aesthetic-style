# Profile · microsoft（微软 Fluent 2 提炼）

> 检索核实版（2026-12-12）。只提炼设计原则与数值并注明出处，不复制微软的图标/字体/素材文件。

## 设计哲学与因果
一句话：**在每个平台上都自然、为专注而建**——官方四原则：Natural on every platform / Built for focus / One for all, all for one / Unmistakably Microsoft。
因果（检索依据+推论）：微软卖的是跨 Windows/Web/移动的生产力套件，用户一天在多设备间切换且以完成任务为目的，于是界面要「不挡路」：中性色打底、材质（Mica/Acrylic）分层表层级、4px 网格与 token 保证跨端一致，品牌感只在签名瞬间出现。此因果为基于官方原则页的推论，非官方原话。

## 矩阵数据点
| 项 | 数据 |
|---|---|
| 设计哲学 | Natural on every platform / Built for focus / One for all / Unmistakably Microsoft |
| 色彩体系 | 中性色 + 品牌色 token（alias/global 两层）；具体品牌蓝数值本次未在官方页核到，标未核实 |
| 圆角/形状 | token：0/2/4/8/12px/50%；矩形默认 4px、<32px 元素 2px、大/特大 8/12px |
| 字体层级 | Web 字阶 10/12/14/16/20/24/28/32/40/68px；字重 Regular/Semibold/Bold（Segoe UI） |
| 间距网格 | 4px 基准单位全局间距 ramp，含 2/6/10px 图标对齐例外值 |
| 动效 | 原则 functional/natural/consistent/appealing；时长按元素大小与距离、快而不催；官方动效页未公开 ms 数值表 |
| 组件特征 | 四种材质 solid/mica/acrylic/smoke；阴影 shadow2–64 分层表海拔；Windows 用描边代 key shadow |
| 适用场景 | 生产力/办公、跨设备一致性优先的产品 |

## 规则表
| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-FLUENT-01 材质分层 | 底用 Mica（不透明、带桌面色调）/solid、瞬态浮层用 Acrylic（半透明磨砂），层级靠材质区分（原「Mica 柔和底」表述已修正）？ | Fluent 2 Material https://fluent2.microsoft.design/material | 中 |
| R-FLUENT-02 圆角 | 圆角取 0/2/4/8/12px token（控件默认 4px、大元素 8–12px），没混用大圆角（原「卡片约 8px」未核到，已修正为 token 表）？ | Fluent 2 Shapes https://fluent2.microsoft.design/shapes | 低 |
| R-FLUENT-03 间距网格 | 间距走 4px 基准 ramp（4/8/12/16/20/24…，2/6/10 为图标对齐例外），内边距成体系？ | Fluent 2 Layout https://fluent2.microsoft.design/layout | 中 |
| R-FLUENT-04 字阶 | 字号走 Web 字阶 10/12/14/16/20/24/28/32/40/68px、字重 Regular/Semibold/Bold 三档（原漏 10px 与 Bold，已修正）？ | Fluent 2 Typography https://fluent2.microsoft.design/typography | 中 |
| R-FLUENT-05 动效时长 | 动效 functional 且自然、时长随元素大小/距离且不催人（原 100/200/300ms 三档未在官方页核到，数值已删、标未核实）？ | Fluent 2 Motion https://fluent2.microsoft.design/motion | 中 |
| R-FLUENT-06 深度阴影 | 阴影 shadow2–64 分层表海拔（越远越散），不用边框硬分层（Windows 描边例外）？ | Fluent 2 Elevation https://fluent2.microsoft.design/elevation | 低 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html | 高 |

## 来源清单（实际访问）
- https://fluent2.microsoft.design/design-principles
- https://fluent2.microsoft.design/material
- https://fluent2.microsoft.design/shapes
- https://fluent2.microsoft.design/layout
- https://fluent2.microsoft.design/typography
- https://fluent2.microsoft.design/motion
- https://fluent2.microsoft.design/elevation

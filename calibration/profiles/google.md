# Profile · google（Material Design 3 提炼）

> 检索核实版（2026-12-12）。只提炼设计原则与数值并注明出处，不复制 Google 的图标/字体/素材文件。

## 设计哲学与因果
一句话：**个性化、适应性、表现力（personal / adaptive / expressive）**——M3 以动态色彩、窗口尺寸类、Expressive 更新（形状/动效/强调字阶）为轴（官方 M3 Expressive 博客与各样式页）。
因果（检索依据+推论）：Google 的系统要跑在海量 Android 设备、Web、Flutter 与自家全线产品上，单一品牌色/固定布局活不下去，于是把色彩做成可由壁纸/种子色生成的 color roles、把布局做成断点自适应、把数值全部 token 化——系统化不是审美偏好，是生态规模的生存策略；Expressive 则是在系统化之后把「千篇一律」补回来。此因果为基于官方材料的推论，非官方原话。

## 矩阵数据点
| 项 | 数据 |
|---|---|
| 设计哲学 | personal / adaptive / expressive；token 为单一事实源 |
| 色彩体系 | color roles 成对取值（primary/on-primary 等），动态色彩生成；角色对保证最低 3:1，小字需 4.5:1；无固定主色值 |
| 圆角/形状 | 0/4/8/12/16/20/28/32/48/full dp（十级，含 Expressive 新增 20/32/48） |
| 字体层级 | Display/Headline/Title/Body/Label × 大中小共 15 baseline + 15 emphasized 样式（官方确认）；各档数值在官方 token 模块内、本次抓取未逐项呈现，数值标未核实 |
| 间距网格 | 间距系统为 8dp 尺度（space100=8dp）；边距 compact 16dp、large/extra-large 24dp |
| 动效 | short 50–200 / medium 250–400 / long 450–600ms（另 extra-long 700–1000）；emphasized/standard 缓动集；Expressive 另有弹簧物理 |
| 组件特征 | FAB、导航栏/轨/抽屉、chips、bottom sheet 等全组件库，状态层（hover 8%/focus·press 10%/drag 16%） |
| 适用场景 | Android 与跨平台产品、需主题化/动态色彩的系统级产品 |

## 规则表
| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-M3-01 间距网格 | 间距走 8dp 尺度（原「4dp 网格」已按官方修正）、边距 compact 16dp / 大屏 24dp？ | M3 Spacing https://m3.material.io/styles/spacing | 中 |
| R-M3-02 触控目标 | 可点元素 ≥48×48dp？ | M3 Grids & spacing https://m3.material.io/foundations/layout/grids-spacing/density | 高 |
| R-M3-03 字阶 | 按 Display/Headline/Title/Body/Label 五角色×三档共 15 样式取阶（具体数值本次未在官方抓取文本逐项核到，标未核实）？ | M3 Typography https://m3.material.io/styles/typography/type-scale-tokens | 中 |
| R-M3-04 圆角阶梯 | 圆角取 0/4/8/12/16/20/28/32/48/full 阶梯值？ | M3 Shape https://m3.material.io/styles/shape/corner-radius-scale | 低 |
| R-M3-05 动效时长缓动 | short50–200/medium250–400/long450–600ms、emphasized 缓动？ | M3 Motion https://m3.material.io/styles/motion/easing-and-duration/tokens-specs/ | 中 |
| R-M3-06 色彩角色对比 | color roles 成对取值（on- 角色配对）、小字对比度达 4.5:1？ | M3 Color roles https://m3.material.io/styles/color/roles | 高 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html | 高 |

## 来源清单（实际访问）
- https://m3.material.io/styles/spacing
- https://m3.material.io/foundations/layout/grids-spacing/density
- https://m3.material.io/foundations/layout/breakpoints/compact
- https://m3.material.io/styles/typography/type-scale-tokens
- https://m3.material.io/styles/shape/corner-radius-scale
- https://m3.material.io/styles/motion/easing-and-duration/tokens-specs/
- https://m3.material.io/styles/color/roles
- https://m3.material.io/blog/building-with-m3-expressive

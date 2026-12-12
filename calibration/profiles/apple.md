# Profile · apple（Apple Human Interface Guidelines 提炼）

> 检索核实版（2026-12-12）。只提炼设计原则与数值并注明出处，不复制 Apple 的图标/字体/素材文件。

## 设计哲学与因果
一句话：**让路给内容，系统替用户把一致性与无障碍做掉**——HIG 原则原文强调 clear and direct、stay out of the way、build on what people know、adapt to diverse contexts（官方 Design principles 页）。
因果（检索依据+推论）：Apple 软硬件一体、同一系统横跨 iPhone/iPad/Mac/Watch/Vision，界面必须与硬件圆角、系统材质、系统字阶同构，才能在每台设备上「像回家一样熟悉」；官方 WWDC25 设计系统讲座明确把形状的 concentricity（同心圆角，与硬件 bezel 对齐）与 Liquid Glass 功能层作为新设计语言核心。商业上卖的是整机体验而非单 App 炫技，故克制、材质分层、Dynamic Type 这类系统级一致性优先于品牌表达。「软硬件一体→克制材质」为基于上述官方材料的因果推论，非官方原话。

## 矩阵数据点
| 项 | 数据 |
|---|---|
| 设计哲学 | clear/direct、stay out of the way、familiar patterns、adapt to contexts（HIG Design principles） |
| 色彩体系 | 系统色随 Light/Dark/Increased Contrast 自适应、与 Liquid Glass 协调；无单一官方主色值（官方未以单一主色定义） |
| 圆角/形状 | 同心圆角 concentric（嵌套半径随 padding 递减，WWDC25）；控件多 capsule；具体半径阶梯官方未公开统一数值表 |
| 字体层级 | iOS 默认档文本样式约 34/28/22/20/17/17/16/15/13/12/11pt（LargeTitle→Caption2），默认 17pt、最小 11pt，支持 Dynamic Type |
| 间距网格 | 官方未公开统一基准网格数值；无障碍页建议有边框元素约 12pt、无边框约 24pt padding |
| 动效 | 有目的、不喧宾夺主、可选（不作唯一信息通道）、尊重 Reduce Motion；官方未公开统一时长/缓动数值 |
| 组件特征 | Liquid Glass 只用于悬浮于内容之上的导航/控件功能层，不用于内容层；标准控件自动获得材质 |
| 适用场景 | Apple 平台原生应用；借鉴时适用于内容优先、系统感强的产品 |

## 规则表
| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-APPLE-01 触控目标 | 可点元素命中区 ≥44×44pt（visionOS 60×60pt）？ | HIG Buttons https://developer.apple.com/design/human-interface-guidelines/buttons | 高 |
| R-APPLE-02 系统字阶 | 用文本样式层级（iOS 默认档 34/28/22/20/17/16/15/13/12/11pt）且支持 Dynamic Type、最小不低于 11pt？ | HIG Typography https://developer.apple.com/design/human-interface-guidelines/typography | 中 |
| R-APPLE-03 同心圆角与材质 | 圆角同心嵌套、Liquid Glass 只分层于导航/控件层且保可读（原 continuous/vibrancy 说法未在现行官方页核到，已修正）？ | HIG Materials https://developer.apple.com/design/human-interface-guidelines/materials | 低 |
| R-APPLE-04 动效服务理解 | 动效有目的不喧宾夺主、不作唯一信息通道、尊重减弱动态效果？ | HIG Motion https://developer.apple.com/design/human-interface-guidelines/motion | 中 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html | 高 |

## 来源清单（实际访问）
- https://developer.apple.com/design/human-interface-guidelines/design-principles
- https://developer.apple.com/design/human-interface-guidelines/buttons
- https://developer.apple.com/design/human-interface-guidelines/typography
- https://developer.apple.com/design/human-interface-guidelines/materials
- https://developer.apple.com/design/human-interface-guidelines/motion
- https://developer.apple.com/design/human-interface-guidelines/accessibility
- https://developer.apple.com/videos/play/wwdc2025/356/

# Profile · meta（Meta Horizon OS 设计规范提炼）

> 检索核实版（2026-12-12）。只提炼设计原则并注明出处，不复制 Meta 的图标/字体/素材文件。
> 注意：Meta 公开的成体系设计规范主要是 Horizon OS（XR）开发者指南；社交产品无同等公开数值规范，下文数值均出自 Horizon OS 官方页，「社交规模→清晰一致」的因果无官方依据，标未核实。

## 设计哲学与因果
一句话：**熟悉感打底、创新放行**——官方 Key considerations 要求沉浸式体验 balance familiarity and innovation，先用物理世界隐喻让用户不用重学，再超越物理限制。因果（检索依据）：XR 里输入精度低（手势/射线/注视）、观看距离与角度多变、动晕风险真实存在，于是命中区放大、字号下限抬高、对比与舒适（comfort）成为硬约束——清晰一致是设备形态逼出来的，不是品牌口号。

## 矩阵数据点
| 项 | 数据 |
|---|---|
| 设计哲学 | familiarity + innovation 平衡；物理隐喻优先；舒适与无障碍前置 |
| 色彩体系 | 提供 light/dark 双模式；MR 中避免纯白纯黑高对比，浅色背景建议不亮于 #DADADA；正文对比 4.5:1、标题/非文本 3:1；无公开品牌主色规范值 |
| 圆角/形状 | 官方未公开圆角阶梯数值（形状由 UI Set 主题决定） |
| 字体层级 | Inter；Headline 1–3 / Body 1–2 语义样式；最小 14px、舒适阅读 ≥18px；各档具体字号官方未公开 |
| 间距网格 | 官方未公开间距基准；命中区 ≥48×48dp、主控件 ≥60×60dp，图标 24×24dp 网格 |
| 动效 | 以舒适为纲：避免相机加速/旋转、周边像素流、动晕；官方未公开时长/缓动数值 |
| 组件特征 | Horizon OS UI Set：Primary/Secondary/Bordered/Borderless/Destructive 按钮语义样式，状态反馈走主题 |
| 适用场景 | XR/沉浸式与 2D 面板应用；借鉴时适用于低精度输入、大规模用户产品 |

## 规则表
| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-META-D01 清晰优先 | 信息层级一眼可辨、状态与下一步清楚（原「装饰不抢信息」无官方原文，标未核实）？ | Horizon OS Key considerations https://developers.meta.com/vr/design/mr-design-guideline/ | 中 |
| R-META-D02 平台一致性 | 用熟悉的物理隐喻与官方 UI Set 语义样式、不自创交互？ | Horizon OS Key considerations https://developers.meta.com/vr/design/mr-design-guideline/ | 中 |
| R-META-D03 无障碍底线 | 对比度达标（正文 4.5:1/大字 3:1）、不只靠颜色传状态（配图案/图标/文字）？ | Horizon OS Accessibility checklist https://developers.meta.com/vr/design/accessibility-checklist/ | 高 |
| R-META-D04 动效有目的 | 动效不引发动晕（不加速/旋转相机、控周边运动），原「可关闭」无官方原文已修正？ | Horizon OS Comfort https://developers.meta.com/vr/design/comfort/ | 低 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html | 高 |

## 来源清单（实际访问）
- https://developers.meta.com/vr/design/mr-design-guideline/
- https://developers.meta.com/vr/design/accessibility/
- https://developers.meta.com/vr/design/accessibility-checklist/
- https://developers.meta.com/vr/design/comfort/
- https://developers.meta.com/vr/design/styles_typography/
- https://developers.meta.com/vr/design/styles_inputs_hit_targets/
- https://developers.meta.com/vr/design/pwa/

# Profile · samsung（三星 One UI 提炼）

美学关键词：**单手友好、大屏分区、圆润卡片**。只提炼设计原则并注明出处，
不复制三星的图标/字体/素材文件。One UI 官方公开数值少，核不到的如实标
「官方未公开/未核实」。2026-12-12 检索核实版。

## 设计哲学与因果

一句话：**Focus on task / Interact naturally / Be visibly comfortable /
Make things responsive——大屏上让拇指够得着、眼睛不累**（官方四原则原文）。
因果（官方原文直接支撑）：Galaxy 大屏机身使屏幕上半部单手难触，One UI 因此
把页面切成上「观看区」（标题、宽边距、居中、无触控组件）下「交互区」
（操作组件成组聚集），官方明言按钮与控件应落在易触达范围；深色模式为
降低眼疲劳与眩光而设。

## 矩阵数据点（官方原文核实）

- 设计哲学：四原则 Focus on task、Interact naturally、Be visibly comfortable、
  Make things responsive（developer.samsung.com/one-ui 原文）。
- 色彩体系：系统蓝 Primary #0381FE（FAB/滑杆），Primary dark 浅色 #0072DE/
  深色 #3E91FF，activated #3E91FF；背景用简洁单调色、焦点块用柔和低饱和色；
  完整色板数值官方未公开/未核实。
- 圆角/形状：官方只说多卡片与单内容卡片圆角不同、焦点块卡片化；
  具体 dp 数值官方未公开/未核实（网传 26dp 无官方出处）。
- 字体层级：官方只说可变字号服务不同视力人群；字阶 sp 数值官方未公开/未核实
  （网传大标题 34sp 无官方出处）。
- 间距网格：官方只说观看区宽边距、边距按焦点块类型优化；
  基准单位数值官方未公开/未核实。
- 动效：基本插值曲线 [0.22,0.25,0.00,1.00]（cubic-bezier），时长至少 100ms、
  不超过 500ms；另有 Linear/Ease-in/Ease-out/Ease-in-out 样式。
- 组件特征：选择/确认类对话框在底部弹出，信息类对话框（进度等）在中央；
  焦点块分卡片/列表/图片型；跨手机/平板/手表/耳机/PC 响应式。
- 适用场景：大屏 Android 单手操作、系统级应用；不适合桌面端信息密集场景（推断）。

## 规则表

| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-ONEUI-01 上下分区 | 大标题与内容在上半观看区，操作按钮聚集在下半交互区、单手拇指可达？ | One UI Layout https://developer.samsung.com/one-ui/layout/basic.html | 高 |
| R-ONEUI-02 大标题 | 观看区大标题居中、宽边距且无触控组件？（34sp 与滚动收缩官方未公开/未核实） | One UI Layout（同上）；数值未核实 | 中 |
| R-ONEUI-03 圆润卡片 | 内容收进焦点块卡片、间距留白？（大圆角具体 dp 官方未公开/未核实） | One UI Layout（同上）；数值未核实 | 低 |
| R-ONEUI-04 底部操作 | 选择/确认类对话框底部弹出（信息类对话框中央弹出除外），不用中央小弹窗做确认？ | One UI Dialog https://developer.samsung.com/one-ui/comp/dialog.html | 中 |
| R-ONEUI-05 深色友好 | 深色模式降低眼疲劳与眩光、背景简洁单调？（纯黑背景与省电说法官方未核实） | One UI 概览 https://developer.samsung.com/one-ui/index.html | 中 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/TR/WCAG21/ | 高 |

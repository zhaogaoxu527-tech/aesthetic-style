# Profile · tencent（腾讯 TDesign 提炼）

美学关键词：**包容多元、科技蓝、稳重亲和**。只提炼设计原则与数值并注明出处，
不复制腾讯的图标/字体/素材文件。2026-12-12 检索核实版。

## 设计哲学与因果

一句话：**包容、多元、进化、连接——一套体系装下腾讯全部业务形态**
（官方价值观页原文）。
因果（推断，有检索依据）：腾讯业务横跨 ToC/ToB/ToG、各 BG 曾各自维护设计体系
且质量参差，TDesign 因此以「包容」为第一价值——为不同产品保留定制空间、
同一环境共存；「连接一切」是腾讯基因在设计体系上的投影。审美上表现为
不抢戏的深蓝主色、四级透明度灰阶、多端同 token 的稳重一致，而非强品牌表达。

## 矩阵数据点（官方原文核实）

- 设计哲学：包容/多元/进化/连接（tdesign.tencent.com/design/values 原文）。
- 色彩体系：主色 #0052D9（brand-color-7，腾讯蓝），hover #366EF4、
  active #003CAB；主题色/功能色/中性色/扩展色四分，功能色
  success #2BA471、warning #E37318、error #D54941（token 值）；
  文字色为黑透明度四级 rgba(0,0,0,.9/.6/.4/.26)，不是固定 hex 灰阶。
- 圆角/形状：Web token 阶梯 2/3/6/9/12px（small/default/medium/large/
  extraLarge）+ round 999px；移动端 token 口径不同（default 6px），引用须分端。
- 字体层级：body 12/20、14/22、16/24（字号/行高）；title 14/16/18；
  headline 24/28/36；display 48/64；正文基准 14/22。
- 间距网格：size token 2/4/6/8/12/16/20/24/28/32px 起（非线性阶梯）；
  spacer 基准 8px（spacer-s/m/l = 4/6/12px）。
- 动效：时长 token base 0.2s/moderate 0.24s/slow 0.28s；缓动
  easing cubic-bezier(.38,0,.24,1)、ease-out cubic-bezier(0,0,.15,1)、
  ease-in cubic-bezier(.82,0,1,.9)。
- 组件特征：桌面 Vue/React + 移动端 + 微信小程序 + Flutter 多端同 token；
  按钮高 24/32/40px（s/default/l）。
- 适用场景：多业务线企业级产品、需要多端一致与品牌定制的场景；
  单一强品牌 C 端产品会觉得它「太中性」（推断）。

## 规则表

| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-TD-01 主色 | 主色用 TDesign 蓝 #0052D9，品牌色不与功能色（成功/警告/错误）混用？ | TDesign token https://github.com/Tencent/tdesign-common/blob/develop/style/web/theme | 中 |
| R-TD-02 字阶 | 字号走 body 12/14/16、title 14/16/18、headline 24/28/36 阶梯、正文 14/22？ | TDesign token（同上） | 中 |
| R-TD-03 圆角阶梯 | Web 端圆角取 2/3/6/9/12px 阶梯（small/default/medium/large/extraLarge），卡片与按钮圆角成体系？ | TDesign token（同上） | 低 |
| R-TD-04 间距节奏 | 间距走 size token（2/4/6/8/12/16/20/24/32）或 8px spacer 倍数，页面边距与模块间距成体系？ | TDesign token（同上） | 中 |
| R-TD-05 灰阶层级 | 文字分主/次/占位/禁用四级透明度 rgba(0,0,0,.9/.6/.4/.26)，没写死 hex 灰？ | TDesign token（同上） | 中 |
| R-TD-06 多端一致 | 同一功能在桌面/移动/小程序端共用同一套 token 与状态色？ | TDesign 价值观 https://tdesign.tencent.com/design/values | 高 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/TR/WCAG21/ | 高 |

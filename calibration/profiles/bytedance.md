# Profile · bytedance（字节跳动 Arco Design 提炼）

美学关键词：**清晰高效、信息密度、克制蓝**。只提炼设计原则与数值并注明出处，
不复制字节的图标/字体/素材文件。2026-12-12 检索核实版。

## 设计哲学与因果

一句话：**务实浪漫、连接高效与美——清晰与一致求效率，韵律与开放容复杂业务**
（价值观四词「一致/韵律/清晰/开放」见二手转述的官方发布稿，官网原文未核实）。
因果（推断，有检索依据）：Arco 由字节 GIP UED 与架构前端打造、沉淀于今日头条/
西瓜视频/火山引擎 ToB 等亿级用户产品与中后台场景——信息流产品群的高频迭代与
中后台复杂业务，塑造了「主色只标关键动作、14px 高密度、2px 小圆角」的克制高效
审美；开放包容则是为一套体系覆盖多业务线留的定制口。

## 矩阵数据点（官方原文核实）

- 设计哲学：清晰/一致/韵律/开放（官网原文未核实，见上）；样式指南强调色彩
  「清晰准确传达信息与品牌感」、中性色「打开内容层级」。
- 色彩体系：主色 #165DFF（arcoblue-6），hover #4080FF、click #0E42D2；
  主色/中性色/功能色/遮罩色四分；功能色 success #00B42A、warning #FF7D00、
  danger #F53F3F；文字灰阶 #1D2129/#4E5969/#86909C（grey-10/8/6）。
- 圆角/形状：token 阶梯 0/2/4/8px（none/small/medium/large）+ circle 50%；
  无 6px 圆角档（6 是间距档）。
- 字体层级：主字号 14px、最小 12px、字阶差 2–4px；token 字阶
  12/13/14（body）/16/20/24（title）/36/48/56（display）；指南默认行高 1.4 倍
  （组件 token line-height-base 为 1.5715，两处口径不同，引用须注明）。
- 间距网格：spacing token 2/4/6/8/10/12/16/20/24/32px 起（小间距 2px 步进），
  不是纯 4px 倍数网格；size token 才是 4px 步进（4/8/12/16/20/24/28/32）。
- 动效：时长 token 0.1/0.2/0.3/0.4/0.5s，loading 1s；标准缓动
  cubic-bezier(0.34,0.69,0.1,1)，另有 overshoot/decelerate/accelerate 曲线。
- 组件特征：按钮五型（primary/secondary/dashed/outline/text）× 四状态
  （normal/success/warning/danger），disabled/loading 为独立状态；
  控件高 size-mini/small/default/large = 24/28/32/36px。
- 适用场景：企业级中后台与内容产品后台（Arco Pro 中后台最佳实践）；
  不适合需要大圆角亲和感的 C 端情感化界面（推断）。

## 规则表

| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-ARCO-01 主色克制 | 主色用 Arco 蓝 #165DFF 且只用于主要按钮/重点操作/高亮，没大面积铺色？ | Arco 样式指南 https://github.com/arco-design/arco-doc-site/blob/HEAD/docs_spec/style-guideline.en-US.md | 中 |
| R-ARCO-02 字阶 | 字号走 12/13/14/16/20/24 阶梯、正文 14、行高按指南默认 1.4 倍？ | Arco 样式指南（同上）+ token https://unpkg.com/browse/@arco-design/web-react@2.46.1/es/style/theme/global.less | 中 |
| R-ARCO-03 圆角阶梯 | 圆角取 2/4/8px 阶梯（small/medium/large），没随手写 6px 等非 token 圆角？ | Arco token global.less（同上） | 低 |
| R-ARCO-04 间距网格 | 间距走 spacing token（2/4/6/8/10/12/16/20/24/32），同类元素间距一致？ | Arco token global.less（同上） | 中 |
| R-ARCO-05 信息层级 | 标题/正文/辅助文字三级灰度拉开（#1D2129/#4E5969/#86909C），不靠加粗堆层级？ | Arco 色板 https://www.arco.design/palette | 高 |
| R-ARCO-06 状态反馈 | hover/点击/禁用/加载四态齐全且可辨（hover 浅一阶、click 深一阶）？ | Arco 样式指南（同上）+ 按钮 https://www.arco.design/vue/component/button | 中 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/TR/WCAG21/ | 高 |

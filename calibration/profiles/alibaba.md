# Profile · alibaba（阿里 Ant Design 提炼）

美学关键词：**确定自然、秩序感、中后台效率**。只提炼设计原则与数值并注明出处，
不复制阿里的图标/字体/素材文件。2026-12-12 检索核实版。

## 设计哲学与因果

一句话：**自然、确定性、意义感、生长性——让企业级产品高确定、低合作熵**
（官方设计价值观页原文）。
因果（推断，有检索依据）：Ant Design 服务蚂蚁/阿里中后台生态，企业级产品
是多人分工合作的产物、参与者越多合作熵越高——官方原文即以此论证「确定性」；
用户整天在多个企业系统间协同工作，于是审美收敛为秩序化 token、即时反馈、
克制用色：美感让位于「同样的事同样的解法」。

## 矩阵数据点（官方原文核实）

- 设计哲学：自然/确定性/意义感/生长性（ant-design.antgroup.com 价值观页原文）。
- 色彩体系：主色 #1677FF（colorPrimary 种子 token，算法派生整套色板）；
  功能色 success #52C41A、warning #FAAD14、error #FF4D4F、info #1677FF；
  文字色 rgba(0,0,0,0.88) 为主级。
- 圆角/形状：borderRadius 6px（基础）、borderRadiusLG 8px（Card/Modal 等大容器）、
  borderRadiusSM 4px（小尺寸控件）、borderRadiusXS 2px。
- 字体层级：基础字号 14px、行高 1.5714（即 22px）；标题阶梯
  16/20/24/30/38px（H5–H1），fontSizeSM 12、fontSizeLG 16。
- 间距网格：纵向间距以 8px 为基础间距，8/16/24 三档（y=8+8n，亲密性原则原文）；
  token 层 sizeUnit/sizeStep 均为 4，margin/padding 阶梯 4/8/12/16/24/32/48。
- 动效：motionDurationFast/Mid/Slow = 0.1/0.2/0.3s；缓动 motionEaseInOut
  cubic-bezier(0.645,0.045,0.355,1) 等预设曲线族。
- 组件特征：控件高 24/32/40px（SM/默认/LG，另有 XS 16）；三层 token
  （Seed/Map/Alias）算法派生；Popconfirm 做危险操作二次确认。
- 适用场景：企业级中后台、数据密集型控制台；不适合情感化 C 端品牌表达（推断）。

## 规则表

| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-ANT-01 主色 | 主色用 Ant 蓝 #1677FF，链接/主按钮/选中态同色系？ | Ant Design token https://ant.design/components/calendar/ | 中 |
| R-ANT-02 基础字号 | 正文 14px、行高 22px（1.5714 倍），标题走 16/20/24/30/38 阶梯不跳级？ | Ant Design token（同上） | 中 |
| R-ANT-03 圆角 | 基础圆角 6px（borderRadius），大容器 8px、小尺寸控件 4px？ | Ant Design token（同上） | 低 |
| R-ANT-04 控件高度 | 控件高走 24/32/40 三档（SM/默认/LG），同排控件等高对齐？ | Ant Design token（同上） | 中 |
| R-ANT-05 间距秩序 | 纵向间距以 8px 为基础间距（8/16/24，y=8+8n），布局栅格对齐？ | Ant Design 亲密性 https://ant-design.antgroup.com/docs/spec/proximity-cn | 中 |
| R-ANT-06 反馈确定 | 操作有即时反馈（loading/成功/失败），危险操作有二次确认？ | Ant Design 价值观（意义感·即时反馈）https://ant-design.antgroup.com/docs/spec/values-cn?locale=zh-CN | 高 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/TR/WCAG21/ | 高 |

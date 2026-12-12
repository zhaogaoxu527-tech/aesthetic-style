# Profile · nintendo（任天堂游戏 UI 美学提炼）

> 检索核实版（2026-12-12）。任天堂无公开数值化 UI 规范，本 profile 为**原则归纳**：依据官方访谈（Iwata Asks、经营方针说明会 Q&A）与 CEDEC 2018 Switch OS 设计演讲的媒体报道；凡数值均为未核实经验值，已删除或标注。不复制任天堂的角色/图标/字体/素材文件。

## 设计哲学与因果
一句话：**一眼看懂、立刻好玩**——宫本茂在官方访谈中说好游戏应「看一眼就知道要做什么」、失败时玩家怪自己不怪游戏；Switch OS 设计目标是 simple yet functional、easy to use，砍掉让人不舒服的元素优先于添加舒服元素（CEDEC 2018 报道）。因果：游戏硬件卖的是「开机即玩」的即时乐趣，用户含儿童与非玩家，学习成本与等待都是流失点，于是即时反馈、音效与动作耦合、动画尽量短、减少确认步数成为系统级取向。

## 矩阵数据点
| 项 | 数据 |
|---|---|
| 设计哲学 | 一眼看懂目标；简单好用；先砍不适元素；为好玩而非追热点（官方访谈） |
| 色彩体系 | 官方未公开/未核实（Switch OS 简洁中性底+游戏封面色属媒体观察） |
| 圆角/形状 | 官方未公开/未核实 |
| 字体层级 | 官方未公开/未核实；CEDEC 报道称某些场景文字优于不熟悉的图标 |
| 间距网格 | 官方未公开/未核实；报道称调整元素大小/颜色/密度使画面不拥挤 |
| 动效 | 动画尽量短而跟手、音效与移动耦合；具体时长官方未公开 |
| 组件特征 | 行列网格导航、游戏与应用分离、默认光标落在肯定选项以减少步数（CEDEC 报道） |
| 适用场景 | 游戏/娱乐、儿童与新手友好、即时反馈优先的产品 |

## 规则表
| 规则 | 自查问题 | 出处 | 严重度 |
|---|---|---|---|
| R-NIN-01 即时反馈 | 每个操作立刻有视觉+声音双反馈，没有「点了没反应」的瞬间（原约 100ms 数值未核实，已删）？ | 原则归纳：CEDEC 2018 Switch OS 报道 https://nintendowire.com/news/2018/08/22/nintendo-talks-about-the-design-of-the-switchs-os-at-cedec-2018/ | 高 |
| R-NIN-02 色彩活力 | 主色明快、一屏主色克制（未核实：无官方色彩规范，属游戏画面观察）？ | 原则归纳，未核实 | 中 |
| R-NIN-03 零学习成本 | 不看说明书也能上手：不熟悉的图标配文字、目标一眼可辨？ | 原则归纳：Iwata Asks https://iwataasks.nintendo.com/interviews/e32011/newhw/0/1/ | 高 |
| R-NIN-04 趣味微交互 | 关键节点有小惊喜反馈但不阻塞操作（未核实：无官方条文，属归纳）？ | 原则归纳，未核实 | 中 |
| R-NIN-05 大触控目标 | 可点元素大而疏、不易误触（原约 ≥56px 数值未核实，已删）？ | 原则归纳，未核实 | 中 |
| R-NIN-06 失败不惩罚 | 出错反馈温和、给明确重试路径（未核实：由「失败怪自己不怪游戏」访谈引申）？ | 原则归纳，未核实 | 中 |
| R-A11Y-01 对比度 | 正文 ≥4.5:1、大字 ≥3:1？ | WCAG 2.1 AA https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html | 高 |

## 来源清单（实际访问）
- https://iwataasks.nintendo.com/interviews/e32011/newhw/0/1/
- http://www.nintendo.co.jp/kessan/060607qa_e/index.html
- https://nintendowire.com/news/2018/08/22/nintendo-talks-about-the-design-of-the-switchs-os-at-cedec-2018/
- https://gonintendo.com/stories/316333-nintendo-shares-insight-into-the-creation-of-the-switch-s-operati

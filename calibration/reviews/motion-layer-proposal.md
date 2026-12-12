# 动效层解决方法草案（待老大确认，确认前不写入 skill）

背景：老大判断动效动画约占风格贴合 30%，与直接交互关系大。三页实测令牌对了、语法差一层；动效是语法层里权重最高的一块。

## 一、各家动效区分（实际检索，数值带出处，未核实已标）

| 家 | 模型 | 曲线/弹簧 | 时长 | 转场 | 手势打断 | 按压 |
|---|---|---|---|---|---|---|
| Apple | 物理弹簧，duration+bounce 两感知量，默认 bounce 0；0.15 微弹、0.3 明显、>0.4 慎用 | 弹簧为主，timing curve 为辅 | HIG 不给数值，感知时长≠settling | 无模式表，系统组件自带、跟随手势预期 | 核心：速度交接、中途重定向位置+速度连续、可取消 | 数值未核实（scale/opacity 均为第三方经验） |
| Google M3 | 编排 token→2025 Expressive 转弹簧物理（expressive 过冲/standard 克制，spatial 过冲、effects 不过冲） | emphasized 双段路径（CSS 用 standard 兜底）、standard cubic-bezier(0.2,0,0,1) 等六条公开 | short 50–200/medium 250–400/long 450–600/extra-long 700–1000ms；进长出短（进400/出200） | container transform/forward-backward/lateral/top level/enter-exit；旧四模式 fade through 92%→100% | 弹簧系统处理打断重定向 | state layer hover8/focus10/press10/drag16% |
| 三星 One UI | 空间层级+触摸因果，一条标志曲线统一手感 | Basic Path Interpolator [0.22,0.25,0,1] 快起缓落；另四样式只有定性 | 仅区间 100–500ms，无分档 | 深度/模糊退场/zoom；图片先入后出防露底、文字先出后入防重叠 | 原则层 smooth and uninterrupted，参数未公开 | ripple，缩放/时长未公开 |
| 微软 Fluent | 功能性+token 工程化 | 9 条曲线 token 三族三强度；WinUI 基线入 cubic-bezier(0,0,0,1)、出 (1,0,1,1) | 8 档 50–500ms；WinUI 83/167/250ms | Enter-Exit/Elevation/Top level(fade)/Container transform；connected animation 重力叙事 | 未核实 | 数值未公开 |
| 字节 Arco | 企业级 token | standard cubic-bezier(0.34,0.69,0.1,1)，唯一命名 overshoot (0.3,1.3,0.3,1) | 100–500ms 五档 100 步进 | 未核实 | 未核实 | 未核实 |
| 腾讯 TDesign | 企业级 token+品牌符号 | easing cubic-bezier(.38,0,.24,1) | 200/240/280ms 密阶梯偏快 | 未核实 | 未核实 | 斜 8 度点击动画、ripple 200ms |
| 阿里 Ant | 自然/高效/克制 | 8 条命名曲线，默认 InOut cubic-bezier(0.645,0.045,0.355,1) | Fast100/Mid200/Slow300 | 出场比入场快、整块消失不排队 | 未核实 | 下沉+回弹+波纹（数值未核实） |

区分一句话：Apple/Google 新系统是弹簧物理派（仿灵魂：速度交接+可打断），Google 旧 token/微软/国内三家是编排 token 派（抄表即达标），三星只有一条曲线+区间+转场语义（只能语义级贴合）。国内三家共同短板：无手势跟随/速度继承/打断定义。

出处：Apple developer.apple.com HIG motion + WWDC23 10158；Google m3.material.io motion tokens/transitions；三星 developer.samsung.com/one-ui/motion；微软 fluent2.microsoft.design/motion + @fluentui/tokens 包 + learn.microsoft.com Windows motion；Arco/TDesign 官方包 token 源码；Ant ant.design + motion.ant.design。

## 二、动效令牌层定义（三元组）

每家 profile 的动效层 = 三元组 + 模式表，缺一不算完整：
1. **曲线/弹簧**：token 派记 cubic-bezier 值；弹簧派记 (duration, bounce) 或 (stiffness, damping)；三星记唯一曲线+定性规则。
2. **时长阶梯**：按面积/层级分档（小 utility/中/大 hero），并记进/出配对（进长出短）。
3. **弹簧参数**：bounce 档位语义（0 克制/0.15 微弹/0.3 明显/>0.4 禁区），spatial 过冲、effects（颜色/透明度）永不过冲。
4. **转场模式表**：场景→模式映射（层级进退/同级横滑/顶级切换/容器展开/进出场），每模式带曲线+时长。
5. **手势与打断**：跟手 1:1、松手速度继承、中途重定向不跳变、可取消——弹簧派必填，token 派标注「官方未定义，借 Apple 模型补」。
6. **按压反馈**：state layer 不透明度或缩放+回弹，数值来源标注（官方/自定）。

## 三、组件动效语法（每组件四件套）

sheet 升起 / tab 切换 / 列表入场 stagger / 按压 / 滚动收缩标题 / dialog / chip 选择 / 开关 / 搜索展开——每个组件定义：触发、曲线+时长（或弹簧参数）、位移/缩放幅度、打断行为。未定义组件禁止自行发明动效（沿用 DP 上轮语法层规矩）。
示例口径（Google）：sheet 进 emphasized-decelerate 400ms、出 emphasized-accelerate 200ms；tab lateral 横滑或 fade through；按压 state layer 10% 即时。
示例口径（Apple）：sheet 弹簧 duration~0.5 bounce 0（自定值标注，非官方）；按压 scale 自定 0.97+回弹 bounce 0.15（标注自定）。

## 四、网页空间落地

1. **弹簧引擎**：不用 CSS transition 冒充弹簧。写一个极小 spring 积分器（requestAnimationFrame，参数 duration/bounce→stiffness/damping 换算，mass=1、stiffness=(2π/duration)² 为 Apple 官方换算式，damping 公式未核实、按 bounce 语义自拟映射并标注），支持初速度注入与中途改目标——这是仿 Apple/Google 新系统的命门。
2. **token 派**：CSS 变量存曲线/时长 token，transition/animation 直接引用，禁止组件内硬编码毫秒数。
3. **共享元素/容器变换**：FLIP 技术（First-Last-Invert-Play）实现 container transform 与 tab lens 旅行；View Transitions API 可用时优先。
4. **手势**：Pointer Events 跟手拖拽（sheet 下拉、卡片滑动），松手取最近速度喂给弹簧；打断时以当前值+当前速度重定向。
5. **按压**：pointerdown 即时反馈（state layer/scale），不等 click；pointerup 回弹。
6. **降级**：prefers-reduced-motion 时位移/缩放换 crossfade（Apple/Google 官方一致要求）。

## 五、验证（判定权外移）

1. **参数比对（自动）**：交付物动效参数清单（组件→曲线/时长/弹簧）与 profile 令牌逐项比对，未定义项/超标项清点——可自动、不可自批。
2. **录屏逐帧（半自动）**：关键转场录屏抽帧，看曲线形态（过冲有无、进出时长比、stagger 间隔）与模式是否对；帧率与时长可测。
3. **手感判定（老大）**：跟手、打断、回弹的手感机器测不了，判定权归老大真机；AI 只许报参数比对与录屏事实，不许自称手感达标。
4. 90% 动效门槛定义：令牌无未定义项 + 转场模式选择全对 + 老大真机手感过关，三项全绿才算动效层贴合。

## 六、Liquid Glass UI 站评估（liquidglass.onemorethink.dev）

实际抓取 llms.txt 与 docs/ai.md、docs/button.md：
- 定位：React 组件库，WebGL2 绘制玻璃（折射弯曲背景、动态高光、gooey 融合），llms.txt 明示 MIT、shadcn copy-paste；每组件一个动词（press/merge/travel/flow/drag/hold/slide/flip…），选组件按动词不重叠。
- 给 AI 的方式：llms.txt/llms-full.txt 全文档机器可读 + 官方 skill（npx skills add）+ 硬规则「原样复制文件、只许通过 props 定制、永不重实现引擎/shader，质感靠精确常数」。
- 对 skill 的价值：①**方法样本**——它证明「质感=精确常数+禁止 AI 自由发挥」这条路成立，与咱们令牌+语法层同构；动词分类法可借鉴为组件动效语法的命名法（每组件一个动效动词）。②**令牌来源有限**——弹簧/折射参数在组件源码常数里，文档层不公开参数表；帖子提到的 spring ζ0.42 本次抓取未在文档中核实到。③**参考实现**——若老大批准且授权确认（llms.txt 称 MIT，仍建议核仓库 LICENSE 原文），Apple 风格空间可直接装它实现 Liquid Glass，而不是手写近似；但它绑定 React19+Tailwind v4+UI SDK，咱们空间技术栈是否兼容需先核。只提炼方法与参数组织方式，不复制其代码进 skill。

## 七、写入 skill 的建议条目（等老大确认）

1. 动效层三元组+模式表为 profile 必填层，缺层不算核实版。
2. 弹簧派/ token 派分开记，数值出处与未核实标注沿用现行规矩；自定值必须标自定。
3. 组件动效语法四件套，未定义组件禁止发明动效。
4. 网页落地：弹簧必须真积分器（支持初速与打断），禁止 CSS transition 冒充弹簧；token 派禁止硬编码毫秒。
5. 验证三关：参数比对、录屏逐帧、老大真机手感；AI 不许自称手感达标。
6. 动效占贴合权重约 30%（老大定），90% 门槛含动效三项全绿。

## 八、DeepSeek 讨论修订（2026-12-12）

DP 结论：令牌层方向对，验证层有硬伤，落地层有伪精确。吸收修订：
1. 90% 是整体目标、动效占 30% 权重显式写进结构；动效层内部分解令牌完整度/模式正确率/手感通过率，删二值门槛表述；允许「动效达标但整体不达标」的诚实结论。
2. 补第 0 关基线归因：先实测差距出在哪层（关动效/换线性看相似度变化），再决定投入。
3. damping 自拟改经验区间+可复现记录：默认临界阻尼 ζ≈1，欠阻尼仅 bounce 声明时启用；无对照录屏的自拟参数不计入完整度。
4. 验证三关补谁判/判什么/怎么记/能否复用；录屏必须指定参照曲线+帧率下限；手感判定 AI 只能输出「待判」，未判不计通过。
5. 落地仲裁：CSS 变量优先，JS 只做速度积分/中途改目标/跟手释放；速度估计给最小规格并标工程约定。
6. Liquid Glass 只吸收原则，不引用任何不公开常数；不公开参数只标缺口。
7. 元规则：官方不给数值的以区间+语义记录，默认禁止社区/逆向补精确值。

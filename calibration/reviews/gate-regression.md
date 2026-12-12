# 硬拦截回归记录（review.py --gate）

2026-12-12 晚，老大批准写入保证 skill 稳定性。依据
`reviews/dp-feasibility.md` 下一步建议：§2.5 清单门槛做成引擎强制。

## 拦截规则

- **派单侧**（`kind: dispatch`）：简报全文或结构化 checklist 必须含
  四字段——四步检索留痕 / 逐组件形态对照表 / 查同形结果 / 三关状态，
  缺任一 exit 2 拒发。
- **交付侧**（`kind: delivery`）：回填四字段不齐、unverified 数值进
  交付物、inferred 未标 basis、blind_review/grammar_check fail →
  exit 2 未闭环。
- **串味侧**：`components` 逐组件形态描述命中他厂 signature
  （review.py `SIGNATURES`：Apple 悬浮卡 sheet/毛玻璃 tab/悬浮胶囊/
  inset grouped/grabber；Google 药丸导航/全宽贴底手柄 sheet/涟漪/
  segmented 选中填充；三星纯文字底栏/双蓝字按钮/居中大标题观看区/
  内缩四角大圆角对话框；X 蓝下划线页签/黑白关注胶囊/推文流/
  点赞爆裂；名创价签卡/购物袋底栏/货架陈列）→ 🔴 标红 exit 2。
  否定语境（「非 Apple 悬浮卡」）不误报。本家 signature 命中放行。

## 回归结果（2026-12-12 实测）

夹具在 `examples/gate/`，`python3 review.py --gate-selftest`：

| 夹具 | 期望 | 实际 |
|---|---|---|
| 010-bad-dispatch.json（案例010 原始错误派单：只传动效参数） | 拒发 | ✅ 拦截，4 字段全缺逐条报 |
| 009-bad-delivery.json（案例009：Google 版 Apple 悬浮卡 sheet） | 标红 | ✅ 拦截，命中「Apple 悬浮卡 sheet」 |
| good-dispatch.json（简报附清单原文） | 放行 | ✅ 放行 |
| good-delivery.json（三星回填齐全+本家形态+否定语境） | 放行 | ✅ 放行 |

旧模式无损：`--demo` 43/100、`--list-profiles` 正常。

## 边界（诚实标注）

硬拦截治流程失败（没走 skill、串味、回填缺位），不治美商上限：
组件语法对不对、手感贴不贴、official_absent 口味判断拦截器管不了。
signature 表是关键词形态匹配，换个说法描述同一形态可能漏检——
表随新案例增补，改表后先跑 `--gate-selftest`。

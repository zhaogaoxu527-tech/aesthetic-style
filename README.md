# aesthetic-style

让 AI 按指定厂商/品牌风格交付 UI 的 skill + 美商校准库。核心思路：风格不写死在 skill 里，用户输入某个大厂风格，AI 当场实际检索官方规范与代表作，提炼令牌层 + 组件语法层 + 动效层组装临时规格交付，贴合目标 90%。

## 结构

- `skill/SKILL.md` — skill 本体：四步检索路径（官方规范 → 同类美学站 → 代表作 → 三层提炼）、投喂链接入口、official_absent 分档、动效三态、派单检查清单与硬拦截、验证三关。
- `calibration/` — 美商校准库：十家大厂核实版 profile、10 个真实失败案例、规则库、review.py（规则自查 + `--gate` 硬拦截：派单缺字段拒发、交付未闭环、组件形态串味标红）、互鉴与调研存档。

## 用法

把 `skill/SKILL.md` 装进你的 agent skills 目录；交付厂商风格时按 skill 流程检索、提炼、查同形，派单与交付先过 `calibration/review.py --gate`。

校准库细节见 `calibration/README.md`。MIT License。

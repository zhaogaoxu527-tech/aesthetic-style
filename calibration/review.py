#!/usr/bin/env python3
"""美商校准库 · 交付前自审工具

用法:
    python3 review.py examples/sample-delivery.json          # 默认 laoda profile
    python3 review.py --profile google examples/sample-delivery.json
    python3 review.py --profile google,laoda examples/sample-delivery.json  # 大厂打底+个人覆盖
    python3 review.py --text "沿用了群聊橙 #E89565，按压缩放 0.96"
    python3 review.py --demo

检查清单 JSON 格式:
    {"title": "交付物名",
     "checks": {"R-UI-01": true, "R-COLOR-01": false, "R-VID-01": null},
     "notes": "自由描述文本，会被反模式扫描"}
    true=通过 false=未通过 null=不适用/未自查(警告)
"""
import argparse
import json
import os
import re
import sys

# 规则注册表: id -> (名称, 严重度, 修改建议)
RULES = {
    # laoda 个人校准
    "R-UI-01": ("同心圆角", "中", "外半径 = 内半径 + padding + 边框宽，逐处验算"),
    "R-UI-02": ("光学对齐", "低", "图标侧少 2px padding"),
    "R-UI-03": ("阴影造深度", "中", "分层阴影表深度，边框只表结构，内容图 1px 内描边"),
    "R-UI-04": ("毛玻璃克制", "中", "同屏玻璃 ≤3 处，滚动中降级实色"),
    "R-COLOR-01": ("独立色板", "高", "为本项目重新定色板，不沿用上一项目强调色"),
    "R-COLOR-02": ("学搭配不抄色值", "中", "颜色从题材出发，不因上次用过就套"),
    "R-COLOR-03": ("朱砂材质感", "中", "传统红用朱砂一带带颗粒，黑底带石纹，禁用纯大红"),
    "R-TYPE-01": ("符号先行", "高", "文化符号查证形制后再用，不用错"),
    "R-TYPE-02": ("数字大号加粗", "低", "关键数字突出，背景不抢数据"),
    "R-MOTION-01": ("按压手感统一", "高", "0.95/90ms/超调1.02，禁用按钮不缩放，出现0.96即套错"),
    "R-MOTION-02": ("手感四件套", "高", "第一版带齐切页阻尼/按压回弹/毛玻璃/入场交错"),
    "R-MOTION-03": ("入场克制", "中", "交错总时长 ≤约520ms，只播一次"),
    "R-MOTION-04": ("transition点名", "中", "禁用 transition:all，hover 加媒体查询"),
    "R-VID-01": ("形式从内容长", "高", "找题材独有视觉锚，不套通用模板"),
    "R-VID-02": ("卡点密度", "中", "切换对齐节拍，地名与画面对应"),
    "R-VID-03": ("基调一致性", "高", "素材来源混杂必须统一调色；光线/季节顺序有逻辑不乱跳；运动方向与标注样式全片一致。基调不统一=拼贴（案例007）"),
    "R-VERIFY-01": ("三级表述", "高", "探针通过≠修好了，真机验过才下结论"),
    "R-VERIFY-02": ("真机验收点", "中", "附验哪点/点什么/看什么"),
    "R-VERIFY-03": ("分数诚实", "高", "清单分≠作品分；作品好不好看未验证就明说，不许拿清单高分冒充（案例007）"),
    "R-STYLE-01": ("视觉令牌层", "高", "厂商profile必须含配色/字体/组件标志令牌；只有布局规则=没有风格，做厂商风格时自定色板/毛玻璃等自有配方让位（案例008）"),
    "R-STYLE-02": ("遮字认厂商", "高", "遮住文字只看图，一眼认不出厂商=不合格，认得出须靠视觉令牌不靠标题（案例008）"),
    "R-META-01": ("规则优先级", "高", "用户反馈>案例>大厂>开源，冲突记案例"),
    # apple
    "R-APPLE-01": ("触控目标≥44pt", "高", "可点元素命中区不小于 44×44pt (Apple HIG)"),
    "R-APPLE-02": ("系统字阶", "中", "文本样式层级并支持 Dynamic Type (Apple HIG)"),
    "R-APPLE-03": ("连续圆角与材质", "低", "continuous 圆角、材质分层 (Apple HIG)"),
    "R-APPLE-04": ("动效服务理解", "中", "动效解释状态，尊重减弱动态效果 (Apple HIG)"),
    # google
    "R-M3-01": ("4dp网格", "中", "间距走 4dp 倍数，边距 16/24dp (Material 3)"),
    "R-M3-02": ("触控目标≥48dp", "高", "可点元素不小于 48×48dp (Material 3)"),
    "R-M3-03": ("Material字阶", "中", "按 Display/Headline/Title/Body/Label 阶梯 (Material 3)"),
    "R-M3-04": ("圆角阶梯", "低", "圆角取 0/4/8/12/16/28/full (Material 3)"),
    "R-M3-05": ("动效时长缓动", "中", "short/medium/long 时长档 + emphasized 缓动 (Material 3)"),
    "R-M3-06": ("色彩角色对比", "高", "color roles 成对取值，对比度达 AA (Material 3)"),
    # meta
    "R-META-D01": ("清晰优先", "中", "一眼看懂状态与下一步 (Meta Horizon OS)"),
    "R-META-D02": ("平台一致性", "中", "遵循平台导航/手势惯例 (Meta)"),
    "R-META-D03": ("无障碍底线", "高", "对比度达标，不只靠颜色传状态 (Meta)"),
    "R-META-D04": ("动效有目的", "低", "动效只引导/解释/确认且可关闭 (Meta)"),
    # 通用
    "R-A11Y-01": ("对比度AA", "高", "正文 ≥4.5:1，大字 ≥3:1 (WCAG 2.1)"),
}

PROFILES = {
    "laoda": [k for k in RULES if not k.startswith(("R-APPLE", "R-M3", "R-META-D", "R-A11Y"))],
    "apple": ["R-APPLE-01", "R-APPLE-02", "R-APPLE-03", "R-APPLE-04", "R-A11Y-01"],
    "google": ["R-M3-01", "R-M3-02", "R-M3-03", "R-M3-04", "R-M3-05", "R-M3-06", "R-A11Y-01"],
    "meta": ["R-META-D01", "R-META-D02", "R-META-D03", "R-META-D04", "R-A11Y-01"],
}

# ---- 开放接口: 自动发现 profiles/*.md ----
# 任意新厂商 profile 只要按 profiles/TEMPLATE.md 的规则表格式写好丢进
# profiles/ 目录, review.py 启动时自动扫描注册, 无需改代码。
# 规则行格式: | R-XXX-01 规则名 | 自查问题 | 出处 | 严重度 |
# (出处列可省略, 3 列格式同样可解析)
PROFILE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "profiles")
_RULE_ROW = re.compile(r"^\|\s*(R-[A-Z0-9]+(?:-[A-Z0-9]+)*)\s+([^|]+?)\s*\|(.+)\|\s*$")


def discover_profiles():
    """扫描 profiles/*.md (TEMPLATE.md 除外), 解析规则表并注册。"""
    if not os.path.isdir(PROFILE_DIR):
        return
    for fname in sorted(os.listdir(PROFILE_DIR)):
        if not fname.endswith(".md") or fname == "TEMPLATE.md":
            continue
        name = fname[:-3]
        rule_ids = []
        with open(os.path.join(PROFILE_DIR, fname), encoding="utf-8") as f:
            for line in f:
                m = _RULE_ROW.match(line.strip())
                if not m:
                    continue
                rid, rname, rest = m.group(1), m.group(2).strip(), m.group(3)
                cells = [c.strip() for c in rest.split("|")]
                sev = cells[-1] if cells and cells[-1] in ("高", "中", "低") else "中"
                question = cells[0] if cells else ""
                source = cells[1] if len(cells) > 2 else ""
                if rid not in RULES:  # 内置规则表优先, 文件只补新规则
                    fix = question + (f"（出处: {source}）" if source else "")
                    RULES[rid] = (rname, sev, fix)
                if rid not in rule_ids:
                    rule_ids.append(rid)
        if rule_ids:
            PROFILES[name] = rule_ids


discover_profiles()


# 文本反模式扫描: (正则, 规则id, 说明, 适用profiles; None=全部)
ANTI_PATTERNS = [
    (r"#E89565", "R-COLOR-01", "出现群聊橙 #E89565，非群聊项目即沿用旧色板", ["laoda"]),
    (r"沿用.*(上|旧|之前).*(色|橙|配色)", "R-COLOR-01", "描述中出现沿用旧配色", ["laoda"]),
    (r"0\.96", "R-MOTION-01", "按压缩放 0.96 是 better-motion 值，个人校准值是 0.95", ["laoda"]),
    (r"transition\s*:\s*all", "R-MOTION-04", "transition: all 被禁用，须点名属性", ["laoda"]),
    (r"#FF0000", "R-COLOR-03", "纯大红 #FF0000 不是朱砂，传统题材禁用", ["laoda"]),
    (r"修好了", "R-VERIFY-01", "出现「修好了」：确认是真机验过而非探针通过", ["laoda"]),
    (r"先上线再补|以后再补.*(动画|手感|动效)", "R-MOTION-02", "手感不许事后补，第一版带齐", ["laoda"]),
    (r"美商\s*\d+\s*分|作品质量\s*\d+\s*分", "R-VERIFY-03", "报了作品分：清单算不出好不好看，未真人验证不许给作品分", ["laoda"]),
    (r"基调.*(不用|没必要|跳过|无所谓)|不用.*(调色|统一基调)", "R-VID-03", "基调工序不许省，素材混杂更要统一调色", ["laoda"]),
    (r"(三星|One\s?UI|苹果|Apple|HIG|Material|谷歌|Google|Meta|字节|Arco|腾讯|TDesign|阿里|Ant\s?Design|微软|Fluent|任天堂|无印).{0,40}(自定色板|独立色板|自创配色|自定配色|毛玻璃)", "R-STYLE-01", "声称厂商风格却用自定色板/毛玻璃填空：色板与组件长相须取自厂商视觉令牌（案例008）", ["laoda"]),
    (r"(自定色板|独立色板|自创配色|自定配色|毛玻璃).{0,40}(三星|One\s?UI|苹果|Apple|HIG|Material|谷歌|Google|Meta|字节|Arco|腾讯|TDesign|阿里|Ant\s?Design|微软|Fluent|任天堂|无印).{0,10}(风格|风)", "R-STYLE-01", "自有配方冒充厂商风格：先补厂商视觉令牌层再动手（案例008）", ["laoda"]),
    (r"只有布局|布局规则.*(就是|等于|算).*(风格|厂商)", "R-STYLE-01", "只有布局规则的profile等于没有风格（案例008）", ["laoda"]),
]

WEIGHT = {"高": 10, "中": 5, "低": 2}


def resolve_profiles(spec):
    names = [s.strip() for s in spec.split(",") if s.strip()]
    for n in names:
        if n not in PROFILES:
            sys.exit(f"未知 profile: {n}（可选: {', '.join(PROFILES)}）")
    # 叠加: 按给定顺序合并去重；个人校准 laoda 永远最后覆盖冲突项
    ordered = [n for n in names if n != "laoda"] + (["laoda"] if "laoda" in names else [])
    rule_ids, seen = [], set()
    for n in ordered:
        for rid in PROFILES[n]:
            if rid not in seen:
                seen.add(rid)
                rule_ids.append(rid)
    return ordered, rule_ids


def review(checks, notes, profile_names, rule_ids):
    issues, passed, warned = [], 0, 0
    for rid in rule_ids:
        name, sev, fix = RULES[rid]
        val = checks.get(rid, None)
        if val is True:
            passed += 1
        elif val is False:
            issues.append((rid, name, sev, fix))
        else:
            warned += 1
            issues.append((rid, name, "警告", f"未自查/不适用请确认。{fix}"))
    # 文本反模式扫描
    text_hits = []
    if notes:
        for pat, rid, msg, profs in ANTI_PATTERNS:
            if profs and not (set(profs) & set(profile_names)):
                continue
            if re.search(pat, notes, re.IGNORECASE):
                text_hits.append((rid, msg))
    deduction = sum(WEIGHT[sev] for _, _, sev, _ in issues if sev in WEIGHT)
    deduction += 5 * len(text_hits)
    score = max(0, 100 - deduction)
    return score, passed, warned, issues, text_hits


def report(title, profile_names, rule_ids, checks, notes):
    score, passed, warned, issues, hits = review(checks, notes, profile_names, rule_ids)
    print(f"== 美商自审: {title}")
    print(f"profile: {'+'.join(profile_names)}（共 {len(rule_ids)} 条规则）")
    print(f"规则符合分: {score}/100   通过 {passed}   未自查 {warned}   文本反模式命中 {len(hits)}")
    print("提醒: 此分只是清单符合度，不代表作品美不美；画面质感/节奏/素材质量清单看不见，作品质量未经真人验证不得报分（R-VERIFY-03）。")
    fails = [i for i in issues if i[2] in WEIGHT]
    if fails:
        print("\n-- 未通过项（按严重度）--")
        for rid, name, sev, fix in sorted(fails, key=lambda x: -WEIGHT[x[2]]):
            print(f"[{sev}] {rid} {name}: {fix}")
    warns = [i for i in issues if i[2] == "警告"]
    if warns:
        print("\n-- 未自查项 --")
        for rid, name, _, fix in warns:
            print(f"[?] {rid} {name}: {fix}")
    if hits:
        print("\n-- 文本反模式命中 --")
        for rid, msg in hits:
            print(f"[!] {rid}: {msg}")
    if not fails and not hits and not warns:
        print("\n无硬伤。可以交付（真机验收点别忘附，R-VERIFY-02）。")
    return score


# ---- 硬拦截模式（案例009/010 + DP 可行度评审，老大 2026-12-12 批准）----
# 清单门槛靠人执行 = 运气好时才 90%。--gate 把 §2.5 做成引擎强制：
#   派单侧: 简报缺四字段任一 -> 拒发（exit 2），主 agent 不许下发
#   交付侧: 回填不齐 -> 未闭环（exit 2），不许转交用户真机
#   串味侧: 组件形态命中他厂 signature -> 标红（exit 2）
# 输入 JSON:
#   {"kind": "dispatch"|"delivery", "target": "google",
#    "brief": "派单简报全文（dispatch）",
#    "checklist": {"retrieval_trace": "...", "component_forms": "...",
#                  "same_shape_check": "...", "gates": "..."},
#    "components": {"sheet": "形态描述", "bottom_nav": "..."},
#    "tokens": [{"name": "...", "status": "verified|unverified|inferred",
#                "basis": "official|representative_product", "in_delivery": true}],
#    "gates": {"grammar_check": "pass", "blind_review": "needs_user_pick",
#              "pixel_anchor": "partial"}}

# 跨厂商 signature 形态对照表: vendor -> [(正则, 形态名)]
# 命中他厂 signature 且无否定语境 = 串味标红。新增厂商往这里加行。
SIGNATURES = {
    "apple": [
        (r"悬浮(圆角)?卡(片)?(式)?\s*(sheet|弹窗|弹出)?", "Apple 悬浮卡 sheet"),
        (r"毛玻璃\s*(tab|底栏|导航)|(tab|底栏|导航)[^，。]{0,6}毛玻璃", "Apple 毛玻璃 tab"),
        (r"悬浮胶囊\s*(tab|底栏|导航)", "Apple 悬浮胶囊 tab"),
        (r"inset\s*grouped|分组内缩列表", "Apple inset grouped 列表"),
        (r"grabber", "Apple grabber 手柄"),
    ],
    "google": [
        (r"药丸(形)?\s*(指示器|导航|底栏)|(导航|底栏)[^，。]{0,6}药丸", "Google 药丸导航指示器"),
        (r"全宽贴底[^，。]{0,12}(手柄|28\s?dp)|(手柄)[^，。]{0,12}全宽贴底", "Google 全宽贴底手柄 sheet"),
        (r"涟漪|ripple", "Google 涟漪 state layer"),
        (r"segmented[^，。]{0,10}对勾|分段[^，。]{0,10}选中填充", "Google segmented 选中填充+对勾"),
    ],
    "samsung": [
        (r"纯文字\s*(底栏|页签|导航)|(底栏|页签)[^，。]{0,6}纯文字", "三星纯文字底栏"),
        (r"双(个)?蓝(色)?文字按钮|双蓝字", "三星双蓝字按钮对话框"),
        (r"居中大标题[^，。]{0,8}观看区|观看区[^，。]{0,8}居中", "三星居中大标题观看区"),
        (r"内缩悬浮[^，。]{0,10}四角大圆角|四角大圆角[^，。]{0,10}无手柄", "三星内缩四角大圆角对话框"),
    ],
    "x": [
        (r"蓝(色)?下划线\s*(页签|tab)|(页签|tab)[^，。]{0,6}蓝(色)?下划线", "X 蓝下划线页签"),
        (r"黑白\s*(关注)?\s*胶囊(按钮)?", "X 黑白关注胶囊"),
        (r"推文(流|行|卡)|时间线信息流", "X 推文流"),
        (r"点赞[^，。]{0,8}(爆裂|粒子|粉心)", "X 点赞爆裂"),
    ],
    "miniso": [
        (r"价签卡|打孔[^，。]{0,6}价签|齿边", "名创价签卡弹出"),
        (r"购物袋[^，。]{0,8}(底栏|凸起|圆钮)", "名创购物袋底栏"),
        (r"货架(双列|卡|陈列)|彩虹陈列", "名创货架陈列"),
    ],
}

TARGET_ALIASES = {
    "苹果": "apple", "apple": "apple", "ios": "apple",
    "谷歌": "google", "google": "google", "material": "google", "m3": "google",
    "三星": "samsung", "samsung": "samsung", "oneui": "samsung", "one ui": "samsung",
    "x": "x", "twitter": "x", "推特": "x",
    "名创优品": "miniso", "名创": "miniso", "miniso": "miniso",
}

# 派单简报四字段的文本判据（结构化 checklist 字段优先，简报全文兜底）
DISPATCH_FIELDS = [
    ("retrieval_trace", "四步检索留痕",
     [r"四步检索", r"检索留痕", r"官方规范.{0,30}(美学站|代表作)"]),
    ("component_forms", "逐组件形态对照表",
     [r"逐组件形态", r"形态对照表", r"组件形态对照"]),
    ("same_shape_check", "查同形结果",
     [r"查同形", r"同形即串味"]),
    ("gates", "三关状态",
     [r"三关状态", r"grammar_check", r"blind_review"]),
]

_NEG_BEFORE = re.compile(r"(非|不是|不等于|≠|区别于|不同于|去掉|不用)")


def _norm_target(t):
    return TARGET_ALIASES.get(str(t or "").strip().lower(), str(t or "").strip().lower())


def _field_present(data, key, patterns):
    cl = data.get("checklist") or {}
    v = cl.get(key)
    if isinstance(v, (list, dict)) and v:
        return True
    if isinstance(v, str) and len(v.strip()) >= 4:
        return True
    brief = data.get("brief") or ""
    return any(re.search(p, brief, re.IGNORECASE) for p in patterns)


def gate_dispatch(data):
    """派单侧: 缺四字段任一 -> 拒发。返回 (ok, problems)。"""
    problems = []
    for key, label, patterns in DISPATCH_FIELDS:
        if not _field_present(data, key, patterns):
            problems.append(f"派单简报缺字段「{label}」({key})——只传参数不算走 skill（案例010）")
    return (not problems), problems


def gate_delivery(data):
    """交付侧: 回填不齐/串味/unverified 进交付物/blind fail -> 未闭环。"""
    problems = []
    target = _norm_target(data.get("target"))
    if not target:
        problems.append("交付未声明 target 厂商")
    for key, label, patterns in DISPATCH_FIELDS:
        if not _field_present(data, key, patterns):
            problems.append(f"交付回填缺「{label}」({key})——未闭环，不许转交真机")
    # 三关状态合法性
    gates = data.get("gates") or {}
    if gates:
        if gates.get("blind_review") == "fail":
            problems.append("blind_review=fail 禁止交付（硬规则 5-b）")
        if gates.get("grammar_check", "").startswith("fail"):
            problems.append("grammar_check=fail 未处理，不许转交")
    # unverified 数值进交付物（硬规则 2-b）
    for tok in data.get("tokens") or []:
        if tok.get("status") == "unverified" and tok.get("in_delivery", True):
            problems.append(
                f"unverified 数值「{tok.get('name', '?')}」进了交付物（硬规则 2-b）")
        if tok.get("status") == "inferred" and not tok.get("basis"):
            problems.append(
                f"inferred 数值「{tok.get('name', '?')}」未标 basis（硬规则 2-b）")
    # 跨厂商串味: 组件形态命中他厂 signature
    for comp, desc in (data.get("components") or {}).items():
        if not isinstance(desc, str):
            continue
        for vendor, sigs in SIGNATURES.items():
            if vendor == target:
                continue
            for pat, label in sigs:
                for m in re.finditer(pat, desc, re.IGNORECASE):
                    before = desc[max(0, m.start() - 8):m.start()]
                    if _NEG_BEFORE.search(before):
                        continue  # 「非 Apple 悬浮卡」式否定语境不算串味
                    problems.append(
                        f"🔴 串味: 组件 {comp} 形态命中他厂 signature「{label}」"
                        f"（target={target or '?'}，命中处: …{desc[max(0,m.start()-6):m.end()+6]}…）")
                    break
    return (not problems), problems


def run_gate(data):
    kind = data.get("kind")
    if kind == "dispatch":
        ok, problems = gate_dispatch(data)
        verdict = "✅ 放行派单" if ok else "⛔ 拒发派单（打回补清单）"
    elif kind == "delivery":
        ok, problems = gate_delivery(data)
        verdict = "✅ 交付闭环，可转交真机判定" if ok else "⛔ 未闭环（打回，不许转交真机）"
    else:
        return False, [f"kind 必须是 dispatch 或 delivery，收到: {kind!r}"]
    print(f"== 硬拦截 [{kind}] target={data.get('target', '?')}: {verdict}")
    for p in problems:
        print(f"  - {p}")
    return ok, problems


def gate_selftest():
    """回归: 010 错误派单必须拒发、009 串味交付必须标红、正常清单必须放行。"""
    import glob
    import io
    from contextlib import redirect_stdout
    gate_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "examples", "gate")
    expect = {  # 文件名 -> 期望 ok
        "010-bad-dispatch.json": False,
        "009-bad-delivery.json": False,
        "good-dispatch.json": True,
        "good-delivery.json": True,
    }
    all_pass = True
    for fname, want_ok in sorted(expect.items()):
        path = os.path.join(gate_dir, fname)
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        buf = io.StringIO()
        with redirect_stdout(buf):
            ok, problems = run_gate(data)
        passed = (ok == want_ok)
        all_pass = all_pass and passed
        print(f"[{'PASS' if passed else 'FAIL'}] {fname}: "
              f"期望{'放行' if want_ok else '拦截'}，实际{'放行' if ok else '拦截'}"
              + (f"（{len(problems)} 项问题）" if problems else ""))
        if not passed:
            print(buf.getvalue())
    print("硬拦截回归:", "全部通过" if all_pass else "有失败，机制不可用")
    return all_pass


DEMO = {
    "title": "示例：新学习空间第一版（故意留了几个坑）",
    "checks": {
        "R-UI-01": True, "R-UI-02": False, "R-UI-03": True, "R-UI-04": True,
        "R-COLOR-01": False, "R-COLOR-02": True, "R-COLOR-03": None,
        "R-TYPE-01": None, "R-TYPE-02": True,
        "R-MOTION-01": False, "R-MOTION-02": False, "R-MOTION-03": True,
        "R-MOTION-04": True, "R-VID-01": None, "R-VID-02": None,
        "R-VERIFY-01": True, "R-VERIFY-02": False, "R-META-01": True,
    },
    "notes": "强调色沿用了上个项目的橙色 #E89565，按压缩放 0.96，探针跑通了应该修好了",
}


def main():
    ap = argparse.ArgumentParser(description="美商校准库交付前自审")
    ap.add_argument("file", nargs="?", help="检查清单 JSON 文件")
    ap.add_argument("--profile", default="laoda",
                    help="厂商 profile 名，可逗号叠加如 nintendo,laoda（默认 laoda）；--list-profiles 查看全部")
    ap.add_argument("--text", help="只扫描一段描述文本的反模式")
    ap.add_argument("--demo", action="store_true", help="跑内置示例")
    ap.add_argument("--list-profiles", action="store_true", help="列出全部可用 profile（含自动发现的）")
    ap.add_argument("--gate", metavar="FILE",
                    help="硬拦截: 派单/交付 JSON 过闸，不过 exit 2（案例009/010）")
    ap.add_argument("--gate-selftest", action="store_true",
                    help="硬拦截回归测试: examples/gate/ 夹具逐个验放行/拦截")
    args = ap.parse_args()

    if args.gate_selftest:
        sys.exit(0 if gate_selftest() else 2)
    if args.gate:
        with open(args.gate, encoding="utf-8") as f:
            ok, _ = run_gate(json.load(f))
        sys.exit(0 if ok else 2)

    if args.list_profiles:
        for n in sorted(PROFILES):
            print(f"{n}: {len(PROFILES[n])} 条规则")
        return
    profile_names, rule_ids = resolve_profiles(args.profile)

    if args.demo:
        report(DEMO["title"], profile_names, rule_ids, DEMO["checks"], DEMO["notes"])
    elif args.text:
        # 文本模式: 全部规则视为未自查，只报反模式命中与总分影响
        report("文本扫描", profile_names, rule_ids, {}, args.text)
    elif args.file:
        with open(args.file, encoding="utf-8") as f:
            data = json.load(f)
        report(data.get("title", args.file), profile_names, rule_ids,
               data.get("checks", {}), data.get("notes", ""))
    else:
        ap.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()

# 贡献指南 · 自选 / 自建厂商美学概念

美商校准库的厂商接口是开放的：内置 11 套 profile 只是起点，
你可以选任意厂商的审美交付，也可以把自己喜欢的厂商/设计师/品牌
美学做成新 profile 供所有人选择。

## 1. 自选厂商（使用现有 profile）

```bash
python3 review.py --list-profiles                 # 看全部可用厂商
python3 review.py --profile nintendo examples/sample-delivery.json
python3 review.py --profile muji,laoda examples/sample-delivery.json  # 叠加
```

叠加规则：逗号分隔多选，规则合并去重；`laoda`（个人校准）永远最后
覆盖冲突项。换成你自己的个人 profile 时同理——把个人校准放最后。

## 2. 自建厂商 profile（新增一家）

1. 复制模板：`cp profiles/TEMPLATE.md profiles/<厂商英文小写名>.md`
   - 文件名即 profile 名，全小写英文/数字/连字符，如 `bytedance.md`、
     `dieter-rams.md`。不要用 TEMPLATE.md 这个名字（会被排除注册）。
2. 按模板填规则表：
   - 规则 id：`R-<厂商缩写>-<两位序号>`，缩写全大写、全局不重名
     （先 `grep -r "R-<缩写>-" profiles/` 确认没被占用）。
   - 自查问题：能回答「是/否」的问句，尽量带具体数值
     （字号/圆角/间距/时长/色值），这是校准库区别于空话的关键。
   - 出处：逐条标注规范章节或归纳来源。只提炼原则与数值，
     不复制厂商的图标/字体/图片素材。
   - 诚实标注：数值拿不准标「约」；厂商无公开规范的
     （如任天堂、无印良品）写明「原则性提炼、未核实为官方规范」，
     不编造精确数值冒充官方规范。
   - 严重度只用 高/中/低；最后一行保留 R-A11Y-01 对比度底线。
3. 验证自动发现：`python3 review.py --list-profiles` 应能看到新厂商；
   再跑 `python3 review.py --profile <新厂商>,laoda --demo` 确认叠加正常。
   无需改 review.py 任何代码——它启动时自动扫描 profiles/*.md。
4. 在 README 厂商矩阵表加一行：profile 名 + 美学关键词一句话。

## 3. 提交方式

- 本地：改完 `git add profiles/<厂商>.md README.md && git commit`。
- 上游：向本仓库提 Pull Request，标题格式 `profile: 新增 <厂商名>`，
  正文写清规范出处与数值核实程度（官方规范 / 约数 / 原则归纳）。
- 案例贡献：把你真实的审美决策/打回记录按 `cases/TEMPLATE.md`
  写成案例，原则同上——只写真实发生过的判断，不编造偏好。

## 4. 冲突裁决

厂商规则与个人校准冲突时，个人校准优先（先例见 cases/003）；
厂商之间冲突时以叠加顺序靠后者为准。冲突本身值得记成案例。

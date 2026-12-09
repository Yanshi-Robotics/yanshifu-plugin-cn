# 多季课程知识库扩展模板（`seasons/_template/`）

本目录定义了向 `yanshifu` 插件新增未来季别（如 `s2-xlerobot`、`s3-...`）的标准契约。新增一季内容不需要修改任何业务技能代码，只需按本契约新建 `seasons/<season-id>/` 目录并重新生成顶层清单即可。

## 一、最小必需目录结构

```text
skills/ask/knowledge/seasons/<season-id>/
├── SEASON.json              # 本季机器可读元数据（必填）
├── SOURCES.md               # 同步出处、bundle_version、latest_episode 与文件哈希（必填）
├── INDEX.md                 # 本季正文行号索引（由出版同步脚本生成）
├── <guide>.md               # 本季落地指南正文快照（纯 Markdown，无业务代码文件）
├── curriculum-catalog.md    # 本季模块与集数目录（严格区分已更新 / 预习 / 计划中）
└── troubleshooting-*.md     # 本季专属硬件与软件排障速查
```

## 二、`SEASON.json` 标准字段

```json
{
  "season_id": "s2-example",
  "title": "《一起手搓机器人》第二季",
  "robot": "Robot-Name",
  "status": "planned",
  "latest_episode": "0",
  "guide_file": "guide.md",
  "public_repos": [
    "https://github.com/Yanshi-Robotics/<public-repo>"
  ],
  "notes": "仅收录已公开发布的课程正文、公开代码仓与公开模型资产；未公开草稿禁止入包。"
}
```

## 三、接入三步核验

1. 在 `skills/ask/knowledge/seasons/<season-id>/` 放入纯 Markdown 与 `SEASON.json`（严禁放 `.py`/`.js`/`.ts`/`.sh` 业务代码文件）；
2. 在插件根目录运行 `python3 scripts/build-manifest.py --write`，自动将新季纳入 `skills/ask/knowledge/manifest.json` 与顶层 `skills/ask/knowledge/INDEX.md`；
3. 运行 `python3 scripts/check-skills.py` 与 `python3 -m unittest discover -s tests -v`，确认零私有泄漏、零代码违例与热更新清单哈希一致。

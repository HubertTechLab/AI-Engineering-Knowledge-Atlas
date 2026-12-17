# releases/ — 发布归档（D-25）

本目录是**只追加**的发布归档。它存在的理由很简单：Step 3.5.5 Phase A 的 Production 原件曾被一次调试构建覆盖，只能靠 Git 重建出一个“确定性重建件”。归档就是为了让这类事故不再导致发布证据永久丢失。

## 目录结构

```
releases/
  index.json                      # 全部条目的哈希索引（只追加）
  README.md                       # 本文件
  RELEASE-PROCESS.md              # 回滚 / 勘误 / 热修流程（D-27）
  _template/                      # 模板，不是发布条目
    release-notes.md
    start-here.txt
  v0.1.0-20261215/                # 归档条目（Phase B pilot 构建）
  v0.1.0-20261216/                # 归档条目（P7-B 干净候选构建，registry_version 1.1.0）
    AI-Engineering-Knowledge-Atlas.html
    manifest.json
    release-notes.md
    开始使用.txt
    build-record.json
    SHA256SUMS.txt
```

## 规则

1. **只追加**：已存在的 `releases/<version>/` 永不修改、永不覆盖。`release_archive.py create` 遇到同名目录直接拒绝。
2. **状态必须显式**：`index.json` 的 `status` 取 `candidate | released | superseded | withdrawn`；`identity` 字段说明这条记录到底是什么。归档一个构建**不等于**发布它。
3. **原件优先**：恢复时先取回归档件，不要重新构建。重建件必须在 `origin` 标注 `reconstructed`，不得冒充原件。
4. **双份留存**：`releases/` 随 Git 保存，另有一份独立备份（见下）。不得只依赖单一工作仓库。
5. **哈希即事实**：`SHA256SUMS.txt` 与 `build-record.json` 记录的值一旦写入不再改动；校验失败要新建条目，而不是改旧值。

## 常用命令

```powershell
# 校验全部条目
python build\scripts\release_archive.py verify

# 独立备份（默认放到仓库外的 releases-backup/）
python build\scripts\release_archive.py backup --target ..\releases-backup

# 从备份恢复某个条目并校验
python build\scripts\release_archive.py restore --backup ..\releases-backup --version v0.1.0-20261215 --to %TEMP%\atlas-restore
```

## 当前条目

| 版本目录 | 状态 | 说明 |
|---|---|---|
| `v0.1.0-20261215` | `candidate` | Step 3.5.5 Phase B 的 Production Pilot 产物（Registry Version 1.0.0）；**未对外发布**，不得追认为正式版本 |
| `v0.1.0-20261216` | `candidate` | Step 3.5.7 P7-B 干净候选构建（D-28 后 `registry_version: 1.1.0`，Atlas 0.1.0 / preview，`build_date 2026-12-16T07:10:00Z`）；**未对外发布**，不得追认为正式版本 |

独立备份位置：仓库之外的独立备份目录（由 `backup` 命令生成并逐条校验）。
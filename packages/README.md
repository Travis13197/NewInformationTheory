# 复核包与打包说明

当前项目的核心发布内容是 `preprint/` 下的七篇 PDF 和中文 README。复核脚本保存在 `code/P7_Unified_Framework/`，可直接从 Git 历史追踪。

## 本地打包

在仓库根目录运行：

```bash
python tools/make_release.py
```

该脚本会创建 `packages/` 下的 ZIP，包含：

- `preprint/` 七篇 PDF及说明；
- `code/P7_Unified_Framework/` 有来源标记的有限复核脚本；
- `README.md` 与 `docs/` 项目说明；
- `references/` 相关定理入口。

ZIP 不包含 `.git/`、临时日志、外部未取得源码、用户附件副本或评审工作区的 scratch 文件。ZIP 是本地归档，不是发布到远端的动作。

# 统一有限复核脚本

本目录收录工作区现有的 UTI/RRT–ATG 后续检查脚本，来源于 `第八篇_统一信息理论` 的 v2.3–v2.5 目录及评审复核目录。它们不是七篇原始 PDF 随附代码的替代品。

## 脚本

| 文件 | 用途 | 依赖/状态 |
|---|---|---|
| `verify_P7.py` | 有限模型、数值例和图件检查 | Python 3、NumPy、SciPy；部分模式需要 Matplotlib |
| `verify_P7_v2.py` | 扩展有限检查、量子/价格例 | Python 3、NumPy、SciPy |
| `audit_extensions.py` | 暴露量、边界和有限压力测试 | NumPy、SciPy；可选 Matplotlib |
| `audit_frontier.py` | 有限价格前沿和 LP 检查 | NumPy、SciPy；可选 Matplotlib |
| `audit_trp.py` | TRP/RRT 有限协议审计 | Python 3、NumPy |
| `validate_v23.py` | v2.3 有限校验 | Python 3 |
| `validate_v24.py` | v2.4 有限校验 | Python 3 |

## 运行约定

在本目录运行：

```bash
python verify_P7.py
python verify_P7_v2.py
python audit_extensions.py
python audit_frontier.py
python audit_trp.py
python validate_v23.py
python validate_v24.py
```

脚本可能生成图件或日志；项目发布前将生成物写入临时目录或清理。建议使用 Python 3.12、NumPy 和 SciPy 的隔离环境。当前未提供锁定依赖文件，因为原始脚本未包含统一环境锁定信息。

## 证据边界

通过脚本表示相应的有限断言、数值恒等式或反例在给定实现中通过。它不表示：

- 证明了任意块长的渐近定理；
- 证明了 P6 Theorem 3B 的外部算术假设；
- 证明了 ATG 价格等于焦耳；
- 完成了量子、热力学或网络硬件实验；
- 证明了“完整统一信息理论”已经得到实验验证。

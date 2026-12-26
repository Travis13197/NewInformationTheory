# Download the collection or one paper | 下载整套资料或单篇论文

> [Project overview](../README.md) · [All guides](../preprint/README.md) · [Run the examples](../code/README.md)

**Each paper bundle contains the unchanged PDF, its English-first guide and the matching Python check with instructions. | 每个单篇包都包含原始 PDF、英文为主的双语导读以及对应的 Python 复核程序和运行说明。**

The full source archive also contains the follow-up research notes and scripts. It excludes generated archives and their checksum files. The examples reproduce selected calculations. Original replication suites are separate.

## Archives | 压缩包

- [Complete source](NewInformationTheory_source.zip) · [SHA-256](NewInformationTheory_source.zip.sha256)

- [P0 · Sampling and prediction](P0_paper_and_guide.zip) · [SHA-256](P0_paper_and_guide.zip.sha256) | 采样与预测

- [P1 · Detector schedules](P1_paper_and_guide.zip) · [SHA-256](P1_paper_and_guide.zip.sha256) | 探测器设置

- [P2 · Auditing a record](P2_paper_and_guide.zip) · [SHA-256](P2_paper_and_guide.zip.sha256) | 记录的来源审计

- [P3 · Qutrit predictions](P3_paper_and_guide.zip) · [SHA-256](P3_paper_and_guide.zip.sha256) | 三能级量子预测

- [P4 · Late timestamps](P4_paper_and_guide.zip) · [SHA-256](P4_paper_and_guide.zip.sha256) | 晚到的时间戳

- [P5 · Memory across time](P5_paper_and_guide.zip) · [SHA-256](P5_paper_and_guide.zip.sha256) | 跨时记忆

- [P6 · Joint references](P6_paper_and_guide.zip) · [SHA-256](P6_paper_and_guide.zip.sha256) | 联合参考

## Verify and run | 校验与运行

For a single paper, extract the ZIP with its folders intact. Open the guide in `preprint/` or the instructions in `code/`. The code guide lists dependencies and a command to run in that directory. The scripts for P0, P1, P4 and P5 use only the standard library. The quantum calculation in P3 uses NumPy. P2 and P6 also require SciPy.

Compare the SHA-256 digest with the matching `.sha256` file. For example, run one of these commands from the download directory:

```powershell
Get-FileHash P0_paper_and_guide.zip -Algorithm SHA256
```

```bash
sha256sum -c P0_paper_and_guide.zip.sha256
```

## Rebuild all archives | 重建全部压缩包

Run `python tools/make_release.py` from the repository root with Python 3.12. The command builds seven individual archives and a full source archive, each with a SHA-256 file.

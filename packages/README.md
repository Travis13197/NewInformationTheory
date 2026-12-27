# Download the collection or one paper | 下载整套资料或单篇论文

[Project overview](../README.md) · [Paper index](../preprint/README.md) · [Code and dependencies](../code/README.md)

**Choose a paper bundle to read and run one example offline. Choose the full archive for all seven papers and the later working notes. | 想离线阅读并复算一个例子，可下载单篇包。完整包收录七篇论文和后续研究稿。**

Each paper bundle pairs the original PDF with a bilingual reading guide. It also includes a Python script and instructions for checking one of the paper’s calculations. These scripts are independent checks. The original replication suites are separate.

## Archives | 压缩包

- [Complete source archive](NewInformationTheory_source.zip) · [SHA-256](NewInformationTheory_source.zip.sha256) | 完整项目包
- [P0 · Sampling versus forecasting](P0_paper_and_guide.zip) · [SHA-256](P0_paper_and_guide.zip.sha256) | 采样与预测
- [P1 · Seven detector positions](P1_paper_and_guide.zip) · [SHA-256](P1_paper_and_guide.zip.sha256) | 七个探测位置
- [P2 · Evidence of origin and prediction](P2_paper_and_guide.zip) · [SHA-256](P2_paper_and_guide.zip.sha256) | 来源证据与预测能力
- [P3 · Forecasts from a three-level quantum system](P3_paper_and_guide.zip) · [SHA-256](P3_paper_and_guide.zip.sha256) | 三能级量子系统的概率预测
- [P4 · When the timestamp arrives late](P4_paper_and_guide.zip) · [SHA-256](P4_paper_and_guide.zip.sha256) | 测量之后才得知时间
- [P5 · Ties and memory](P5_paper_and_guide.zip) · [SHA-256](P5_paper_and_guide.zip.sha256) | 平局与跨时记忆
- [P6 · Joint reference tests and reset work](P6_paper_and_guide.zip) · [SHA-256](P6_paper_and_guide.zip.sha256) | 联合参考检验与复位功

## Verify a download | 校验下载文件

Save the ZIP and its matching `.sha256` file in the same folder. Open a terminal in that folder. The examples below use P0. Substitute the filename of your chosen archive.

**Windows PowerShell.** Compare the two hexadecimal strings. Uppercase and lowercase letters are equivalent.

```powershell
(Get-FileHash .\P0_paper_and_guide.zip -Algorithm SHA256).Hash
Get-Content .\P0_paper_and_guide.zip.sha256
```

**Linux.** A matching digest prints the filename followed by `OK`.

```bash
sha256sum -c P0_paper_and_guide.zip.sha256
```

**If the digests differ, download both files again before running the code. | 如果校验值不同，请重新下载压缩包和校验文件，再运行代码。**

## Read and run offline | 离线阅读与复算

Extract the whole ZIP. Keep the folder structure intact so that the links between the paper and its code continue to work. In a single-paper bundle, open the README under `preprint/` to read the guide. Open the README under `code/` for the command and expected output. In the full archive, start with the top-level README.

P0, P1, P4 and P5 use the Python standard library. P3 needs NumPy. P2 and P6 need NumPy and SciPy. Install the required packages before going offline. The numerical examples read no external datasets.

## Rebuild the archives | 重新打包

Run `python tools/make_release.py` from the full project’s root directory with Python 3.12. This creates seven paper bundles and one source archive, each with a checksum file. The source archive excludes generated ZIPs and their checksums to avoid nesting archives.

# Verification report

## Environment used for the local run

- Python 3.12.8
- NumPy 2.4.3
- SciPy 1.17.1
- Workspace date: 2026-12-26

## Paper-level checks

| Folder | Command | Result | What it checks |
|---|---|---|---|
| P0 | `python check.py` | PASS | eight finite sampling laws; Brier `1/4, 7/32, 3/16`; log gain `0.09436094` bit |
| P1 | `python check.py` | PASS | seven-wheel and all-triples finite values; background change `16/1763` vs `560464/61484625` |
| P2 | `python check.py` | PASS | finite audit/variance reversal and 473/499 paired-design calculations |
| P3 | `python check.py` | PASS | qutrit endpoint curve grid, gains `1/8` and `2/15`, minimax radius `1/240` |
| P4 | `python check.py` | PASS | half-turn clock ratios `1/4`, `0.426777`, and limiting `1/2` |
| P5 | `python check.py` | PASS | tie table and finite permutation parity checks for q=3,4 |
| P6 | `python check.py` | PASS | four-reading value reversal and one-flip diagnostic for the 3I proof issue |

## UTI/RRT–ATG finite checks

The following scripts returned exit code 0 in the local run:

```text
audit_extensions.py
audit_frontier.py
audit_trp.py
verify_P7.py
verify_P7_v2.py
```

## Repository package and manuscript checks

- All 7 PDFs match the source manifest for SHA-256, byte size and page count.
- All local Markdown file links resolve inside this repository.
- `NewInformationTheory_source.zip` and the 7 paper-specific ZIPs pass the ZIP integrity test; each paper bundle contains exactly 1 PDF, its guide and its finite check.
- NatSci-Writing-skills 1.5.2.0: `check_prose_style.py --gate` was run separately with `--lang en` and `--lang zh` on the 20 README files. The reading guides use English prose with Chinese translations of titles, central claims and takeaways.
- `check_research_story.py` read the overview and seven guides. It expects journal section names. On temporary copies, the question, opening context, finding headings, implications and checks were mapped to the tool’s section labels. This tests the reading sequence, not journal compliance. A journal abstract and a manuscript-level JSON evidence map are outside the README format.
- The repository and extracted ZIPs were checked separately for case-sensitive local links. The source archive lists generated download filenames in place of links to ZIPs that it excludes. Each paper archive retains local links between its PDF, reading guide, code guide and script.

## Interpretation

PASS means the declared finite inputs and assertions passed in this environment. It does not prove an asymptotic theorem, external arithmetic hypothesis, physical implementation, general optimality, or experimental validation. The output should be regenerated after changing the code, input, dependency versions or manuscript claims.

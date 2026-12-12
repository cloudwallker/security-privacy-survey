# Security and Privacy Survey

### Threat models, privacy definitions and security evaluation

**Explore privacy-preserving computation, anonymous communication and security detection through threat models, method explanations, worked equations and source-linked thematic paper notes.**

English | [中文](<README_ZH.md>)

[Review](<%E7%BB%BC%E8%BF%B0.md>) · [Representative research](<%E7%BB%BC%E8%BF%B0.md#representative-research>) · [Reading guide](<%E7%BB%BC%E8%BF%B0.md#reading-guide>) · [Paper catalog](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/README.md>)

![Literature learning map](<assets/cover.svg>)

*Concept diagram of the review workflow.*

## Start reading

The study documents and thematic paper discussions are written in **Chinese**. This English entry point describes their scope and navigation.

1. Follow the [reading guide](<%E7%BB%BC%E8%BF%B0.md#reading-guide>) for prerequisites and small worked examples.
2. Read the [field review](<%E7%BB%BC%E8%BF%B0.md>) for the research map, methods, equations and limitations.
3. Compare [representative and recent research](<%E7%BB%BC%E8%BF%B0.md#representative-research>), then consult the [catalog](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/README.md>) and individual thematic paper discussions.

No software installation is required. Markdown equations are intended for a math-capable renderer such as GitHub.

## Contents and evidence

| Material | Purpose |
| --- | --- |
| [Field review](<%E7%BB%BC%E8%BF%B0.md>) | Research questions, methods, formulas and evidence boundaries |
| [Representative research](<%E7%BB%BC%E8%BF%B0.md#representative-research>) | Foundational and recent directions, with source links |
| [Reading guide](<%E7%BB%BC%E8%BF%B0.md#reading-guide>) | General learning stages and verification exercises |
| [Paper catalog](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/README.md>) | 43 primary-domain papers, 28 cross-domain papers, 0 additional reading references |
| [Bibliography](<bibliography.json>) | Public titles, index years, classifications, evidence levels and source links |

The cards cover 11 full-text-section checks, 21 abstract-level checks, and 39 title-only entries. Full-text entries specify the sections checked; abstract entries summarize reported scope, and title-only entries identify reading leads. Detailed method and result claims require the cited sections and versions.

The verification cutoff is **2026-10-02**. This curated reading review selects papers for research-method learning and continues to evolve. Index years, preprint versions and formal publication dates may differ; paper-level notes state these distinctions. Coverage overlaps with related field repositories, so counts across repositories cannot be added as unique papers.

## Sources and corrections

The reviews are educational summaries with links to original papers and official publication pages. Paper titles and research credit remain with their authors. Original papers can be consulted through the source links. Numerical or theoretical claims should be checked against the cited version and its assumptions. Corrections should identify the paper, version and supporting source.


## Read by research theme

Papers are grouped into chapters; each entry uses its full original title. The discussions are written in Chinese.

- [程序分析与漏洞检测](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/01-%E7%A8%8B%E5%BA%8F%E5%88%86%E6%9E%90%E4%B8%8E%E6%BC%8F%E6%B4%9E%E6%A3%80%E6%B5%8B.md>)（5）
- [隐私保护与安全计算](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/02-%E9%9A%90%E7%A7%81%E4%BF%9D%E6%8A%A4%E4%B8%8E%E5%AE%89%E5%85%A8%E8%AE%A1%E7%AE%97.md>)（20）
- [网络威胁与流量分析](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/03-%E7%BD%91%E7%BB%9C%E5%A8%81%E8%83%81%E4%B8%8E%E6%B5%81%E9%87%8F%E5%88%86%E6%9E%90.md>)（4）
- [模型攻击与防御](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/04-%E6%A8%A1%E5%9E%8B%E6%94%BB%E5%87%BB%E4%B8%8E%E9%98%B2%E5%BE%A1.md>)（14）
- [身份认证与可信系统](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/05-%E8%BA%AB%E4%BB%BD%E8%AE%A4%E8%AF%81%E4%B8%8E%E5%8F%AF%E4%BF%A1%E7%B3%BB%E7%BB%9F.md>)（3）
- [安全交叉应用与基础方法](<%E8%AE%BA%E6%96%87%E8%A7%A3%E8%AF%BB/06-%E5%AE%89%E5%85%A8%E4%BA%A4%E5%8F%89%E5%BA%94%E7%94%A8%E4%B8%8E%E5%9F%BA%E7%A1%80%E6%96%B9%E6%B3%95.md>)（25）

## Export references

Create a UTF-8 RIS file from selected paper IDs in reading order. Omit the IDs to export the entire catalog. Each record includes its title, source link and research domains. The catalog year and evidence level are saved as a note.

```sh
python export_ris.py P001 P002 --output reading.ris
```

To narrow a reading list, repeat `--index-year` for any of several catalog years. `--domain` matches an exact primary or related label in `bibliography.json`. Evidence increases from `title` through `abstract` to `fulltext`. The filters apply together after ID selection and preserve its order. An empty result leaves the destination untouched.

```sh
python export_ris.py --index-year 2026 --min-evidence abstract --domain "可信机器学习" --output filtered.ris
```

## BibTeX export

Choose a `.bib` destination to reuse the same IDs, filters and ordering. UTF-8 entries preserve title case, domain keywords and source URLs. Canonical DOI links and numeric arXiv abstract links also supply identifiers. Keys are local to this catalog. Check authors and publication dates at the source before citing. The index year appears only in a note.

```sh
python export_ris.py --output reading.bib --min-evidence fulltext
```

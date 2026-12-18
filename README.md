# Hepatitis C research and financial misconduct in the United States

[Read the investigation](report.md) · [Review PDF](US-HCV-review.pdf) · [Source archive](evidence/README.md) · [Download the complete repository](https://github.com/rudi-cilibrasi/hcv-fraud-usa/archive/refs/heads/main.zip)

The strongest link this review found between HCV research and financial crime was the Albuferon insider-trading case. A clinical trial adviser shared confidential safety information with a hedge fund manager. Both pleaded guilty in U.S. federal court. The [SEC estimated](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22158) that the funds avoided about $30 million in losses.

The trial publications reported the safety concern. The six published response rates recalculate correctly. Two public manuscripts omitted the financial relationship described by prosecutors. The review could not determine what the journals received privately or establish fabrication of trial outcomes.

## Where to start

| Question | Evidence |
|---|---|
| What did the SEC allege and the courts order? | [Original complaint](evidence/sec/comp21721.pdf), [judgments and distribution records](evidence/README.md#sec-civil-case), [criminal proceedings](evidence/README.md#criminal-proceedings) |
| What do the papers disclose? | [Publication review](report.md#what-readers-could-see) and [six MED records](albuferon-papers.csv) |
| Do the clinical results add up? | [Trial analysis](report.md#what-the-trial-papers-show) and [registry extracts](evidence/README.md#research-records) |
| Which other cases stood out? | [Scientific misconduct, patent litigation and Medicaid access](report.md#other-us-cases-and-the-search) |
| What did the retraction search find? | [36 notices for 30 titles](us-notices.csv), including corrections and expressions of concern |

The retraction search is separate from the insider-trading case. A notice, a U.S. affiliation or a name on a paper cannot by itself establish misconduct. Read the linked notices for the findings, limitations and author responses. The search cannot estimate how common fraud is.

## Reproduce the checks

Use Python 3 with internet access. Run from a separate directory to keep the published CSVs intact.

```sh
mkdir -p /tmp/hcv-review
script_path="$(pwd)/check.py"
(cd /tmp/hcv-review && python3 "$script_path")
```

[check.py](check.py) retrieves Crossref’s Retraction Watch file, searches Europe PMC, checks two public manuscripts for disclosure language, compares two ClinicalTrials.gov records and recalculates results from transcribed counts. The text search is a supplement to reading the papers. The script accepts a local Retraction Watch CSV as its optional argument. Other sources are live and can change.

The review window was December 18, 1986 through December 18, 2026. The [Crossref database](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) snapshot contained 74,800 records, with the latest notice dated December 10, 2026. Its SHA-256 was `dcd1c0479998815a155ec4df074760c3b38abaa829bdbb92429be49efa9fb634`. The search required the United States in the country field and a matching title. The U.S. tag can include multinational research.

Use `sha256sum -c SHA256SUMS` from the repository root to verify the saved evidence. The [original review bundle](US-HCV-evidence.zip) contains the report, code and CSVs. The [full repository download](https://github.com/rudi-cilibrasi/hcv-fraud-usa/archive/refs/heads/main.zip) also includes the archived source documents.

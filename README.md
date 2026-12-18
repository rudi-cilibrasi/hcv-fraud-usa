# Hepatitis C research and financial misconduct in the United States

[Read the investigation](report.md) · [Review PDF](US-HCV-review.pdf) · [Source archive](evidence/README.md) · [Download the complete repository](https://github.com/rudi-cilibrasi/hcv-fraud-usa/archive/refs/heads/main.zip)

## Albuferon insider trading led to two federal convictions

**Both men pleaded guilty in Manhattan federal court in 2011. Joseph Skowron received five years in prison. Yves Benhamou received time served after cooperating with prosecutors.** Benhamou, a clinical trial adviser, shared confidential safety information with Skowron, a hedge fund manager. The [SEC estimated](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22158) that six funds avoided about $30 million in losses.

| U.S. District Court, Southern District of New York | Dr. Yves Benhamou | Dr. Joseph “Chip” Skowron III |
|---|---|---|
| [Criminal case numbers](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22158) | 11-CR-336-GBD | 11-CR-00699-DLC |
| [Guilty pleas](evidence/doj/skowron-plea.pdf) | April 2011 | August 15, 2011 |
| Offenses | Securities fraud, conspiracies to commit securities fraud and obstruct justice, and false statements to the FBI | Conspiracy to commit securities fraud and obstruct justice |
| DOJ sentencing records | [December 21, 2011](evidence/doj/benhamou-sentencing.pdf) | [November 18, 2011](evidence/doj/skowron-sentencing.pdf) |
| Prison sentence | Time served | Five years |
| Supervised release | Three years | Three years |
| Forfeiture | $52,138 | $5 million |
| Restitution reported at sentencing | $5.96 million | $5.96 million, with further claims pending |

**Financial penalties.** Skowron also received a $150,000 fine at sentencing. In 2013, the [Second Circuit upheld a later order](evidence/courts/skowron-restitution-appeal.pdf) directing him to pay $10,247,853.49 in restitution to Morgan Stanley. These orders describe different stages of the case. Adding them together would risk double counting.

**Separate civil case.** The [SEC proceedings](evidence/README.md#sec-civil-case) resulted in consent judgments. The [six funds](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-22158) were ordered to return $29,017,156 plus interest. The court provided for credits against overlapping obligations.

## What happened to patients?

According to the [SEC complaint, paragraph 34](evidence/sec/comp21721.pdf#page=10), two patients in the higher-dose group were hospitalized with interstitial lung disease in November 2007. One died on December 1. The [trial investigators](https://pmc.ncbi.nlm.nih.gov/articles/PMC3175757/) reported both lung cases. An independent monitoring committee recommended additional lung assessments in December and a dose reduction in January. In [ACHIEVE-1](https://pubmed.ncbi.nlm.nih.gov/20600013/), 1.6% of patients assigned to the higher dose stopped treatment because of respiratory problems, compared with 0.9% at the lower dose and 0% in the control group.

The [amended complaint, paragraphs 60–69](evidence/sec/comp21928.pdf#page=20), says Benhamou told the sponsor he was unavailable to discuss the recommendation and called Skowron one minute later. It also describes his subsequent work on the letter to investigators. **The records reviewed do not establish that Albuferon caused the death or that the trading scheme delayed care or harmed patients.**

The criminal cases addressed securities fraud and concealment. The [publication review](report.md#what-readers-could-see) found that two public manuscripts omitted the financial relationship prosecutors described. It found no evidence of fabricated trial outcomes and could not establish what the authors disclosed privately to editors.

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

Use `sha256sum -c SHA256SUMS` from the repository root to verify the saved evidence. The [review bundle](US-HCV-evidence.zip) contains the report, code and CSVs. The [full repository download](https://github.com/rudi-cilibrasi/hcv-fraud-usa/archive/refs/heads/main.zip) also includes the archived source documents.

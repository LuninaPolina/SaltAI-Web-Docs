# Population Medication Analysis

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a population-level medication analysis for a drug class by querying RxNorm services. It looks up the class, retrieves member drugs (RxCUIs), optionally gathers RxNorm concept details and RxTerms per drug, and compiles a summarized dataset. Outputs are JSON strings suitable for downstream analysis or visualization.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIPopulationMedicationAnalysis.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need an overview of medications associated with a specific drug class (e.g., MeSH, ATC, VA). Provide the class identifier and choose whether to include per-drug details and RxTerms. The node returns a population summary JSON plus an optional per-drug details JSON for integration into public health research, formulary analysis, or drug class studies.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| class_identifier| True| STRING | Identifier of the target class in the chosen classification system (e.g., MeSH, ATC, VA). | D007398 |
| class_type| True| CHOICE | Classification system for the class identifier. | MeSH (options: MeSH, ATC, VA) |
| include_drug_details| True| BOOLEAN | If true, retrieves RxNorm name and concept properties for each member drug. | True |
| include_rxterms| True| BOOLEAN | If true, retrieves RxTerms information for each member drug. | True |
| max_drugs| True| INT | Maximum number of member drugs (RxCUIs) to analyze. Used to cap large classes. | 50 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| population_analysis| STRING | JSON string summarizing the analysis: class info, total drugs, timestamp, list of RxCUIs, and a summary of collected details. | { "analysis_type": "Population-Level Medication Analysis", "class_identifier": "D007398", "population_summary": { "total_drugs": 48, "class_name": "...", "analysis_timestamp": "2025-10-24T12:34:56" }, "drug_list": ["161", "..."], "drug_details_summary": {"with_rxnorm_details": 45, "with_rxterms": 44, "errors": 0} } |
| drug_details| STRING | JSON string keyed by RxCUI containing per-drug detail objects (RxNorm name, properties, RxTerms) and a summary. | { "total_drugs": 48, "summary": {"with_rxnorm_details": 45, "with_rxterms": 44, "errors": 0}, "drugs": { "161": { "rxcui": "161", "rxnorm_name": { ... }, "properties": { ... }, "rxterms": { ... } } } } |
| status| STRING | Human-readable status message indicating success or the nature of any failure. | Successfully analyzed 48 drugs in class D007398 (MeSH) |

## Important Notes
- Ensure the class_identifier belongs to the selected class_type (e.g., MeSH D-codes, ATC codes, VA class IDs).
- Outputs are JSON strings; parse them before further processing.
- Large classes are capped by max_drugs (1–200). If more members exist, only the first max_drugs are analyzed.
- Network access to RxNorm services is required; temporary API issues will surface as error messages in status and empty JSON outputs.
- When include_drug_details or include_rxterms is false, related sections will be omitted from per-drug entries.

## Troubleshooting
- Status indicates 'Failed to get class information' or 'Failed to get drug members': verify class_identifier and class_type, and check network/API availability.
- Received empty drug list: the class may have no RxNorm drug members or the identifier is not valid for the chosen system.
- Partial details with non-zero errors in the summary: intermittent API errors occurred; re-run or reduce max_drugs.
- JSON parsing issues downstream: remember outputs are strings; parse with a JSON parser before indexing fields.
- Slow execution or timeouts on very large classes: reduce max_drugs or disable one of include_drug_details/include_rxterms to minimize API calls.

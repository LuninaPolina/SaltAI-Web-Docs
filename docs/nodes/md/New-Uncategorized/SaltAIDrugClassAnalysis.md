# Drug Class Analysis

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs an end-to-end workflow to classify a drug and optionally retrieve mechanism-of-action context using RxNorm and related sources. It normalizes an input drug (by name or NDC) to an RxCUI, fetches drug classes across selected classification systems, and formats the results into readable JSON. Optionally includes a mechanism-of-action section when enabled.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/SaltAIDrugClassAnalysis.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have a drug (by common name or NDC) and need its standardized RxNorm-based class memberships and optional mechanism-of-action summary. Typical workflow: provide the drug name (or NDC), choose the identifier type, optionally filter by a specific classification system (or ALL), and decide whether to include mechanism-of-action data. Connect the outputs to downstream reporting, reasoning, or visualization nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| drug_identifier| True| STRING | The drug to analyze, provided as either a common name (e.g., atorvastatin) or an NDC code depending on identifier_type. | atorvastatin |
| identifier_type| True| ['drug_name', 'ndc'] | Specifies how to interpret drug_identifier: as a drug name or as an NDC. | drug_name |
| classification_system| True| ENUM from RxNormAPI.drug_class_source_relations() | Selects which classification source(s) to use. Use ALL to aggregate across systems, or choose a specific source (e.g., ATC, MEDRT, RXNORM, VA, SNOMEDCT, etc.). | ALL |
| include_mechanism| True| BOOLEAN | If true, retrieves and includes mechanism-of-action information for the identified RxCUI when available. | True |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| drug_classifications| STRING | JSON string with RxCUI, input identifier, and a list of identified class entries (class_id, class_name, class_type), plus a summary. | {   "drug_identifier": "atorvastatin",   "rxcui": "83367",   "analysis_type": "Drug Class and Mechanism of Action Analysis",   "classifications": [     {"class_id": "C10AA05", "class_name": "HMG CoA reductase inhibitors", "class_type": "ATC", "class_url": "https://rxnav.nlm.nih.gov/REST/rxclass/class/C10AA05"}   ],   "summary": {"total_classes": 1, "classification_systems": ["ATC"], "therapeutic_categories": ["HMG CoA reductase inhibitors"]} } |
| mechanism_data| STRING | JSON string with any mechanism-of-action data found for the RxCUI and a note about data sources. Empty object if not requested or unavailable. | {   "rxcui": "83367",   "mechanism_analysis": { /* source-specific fields if available */ },   "note": "Mechanism of action data may require integration with additional databases like DrugBank or MeSH" } |
| status| STRING | Human-readable status message describing the outcome of the analysis. | Successfully analyzed drug classes for atorvastatin (RXCUI: 83367) |

## Important Notes
- Inputs are case-sensitive in some paths: the internal check uses 'all' while the default input is 'ALL'; if filtering across all systems does not work, try setting classification_system to 'all'.
- Mechanism-of-action content depends on availability from integrated services; it may be empty or minimal even when include_mechanism is true.
- If the drug name or NDC cannot be normalized to an RxCUI, outputs will be empty JSON objects with an error status.
- Classifications list is sourced from RxNorm RxClass APIs; fields like class_type reflect the underlying classification system (e.g., ATC, MEDRT).

## Troubleshooting
- No results or empty classifications: Verify the drug_identifier is correct and matches the identifier_type (e.g., switch from drug_name to ndc if providing an NDC).
- Status shows 'Failed to get RxCUI': The drug could not be normalized; try a more specific brand/generic name or a valid, formatted NDC.
- API Error in status: The underlying RxClass/RxNorm API returned an error; retry later or adjust classification_system to a supported source.
- Mechanism data is empty: Either include_mechanism is false or no mechanism is available for the RxCUI; confirm data availability or integrate additional sources.
- ALL vs all mismatch: If ALL does not aggregate across systems as expected, input 'all' (lowercase) for classification_system.

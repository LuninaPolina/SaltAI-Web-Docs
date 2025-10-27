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

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">class_identifier</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Identifier of the target class in the chosen classification system (e.g., MeSH, ATC, VA).</td><td style="word-wrap: break-word;">D007398</td></tr>
<tr><td style="word-wrap: break-word;">class_type</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Classification system for the class identifier.</td><td style="word-wrap: break-word;">MeSH (options: MeSH, ATC, VA)</td></tr>
<tr><td style="word-wrap: break-word;">include_drug_details</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, retrieves RxNorm name and concept properties for each member drug.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">include_rxterms</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, retrieves RxTerms information for each member drug.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">max_drugs</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of member drugs (RxCUIs) to analyze. Used to cap large classes.</td><td style="word-wrap: break-word;">50</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">population_analysis</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string summarizing the analysis: class info, total drugs, timestamp, list of RxCUIs, and a summary of collected details.</td><td style="word-wrap: break-word;">{ "analysis_type": "Population-Level Medication Analysis", "class_identifier": "D007398", "population_summary": { "total_drugs": 48, "class_name": "...", "analysis_timestamp": "2025-10-24T12:34:56" }, "drug_list": ["161", "..."], "drug_details_summary": {"with_rxnorm_details": 45, "with_rxterms": 44, "errors": 0} }</td></tr>
<tr><td style="word-wrap: break-word;">drug_details</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">JSON string keyed by RxCUI containing per-drug detail objects (RxNorm name, properties, RxTerms) and a summary.</td><td style="word-wrap: break-word;">{ "total_drugs": 48, "summary": {"with_rxnorm_details": 45, "with_rxterms": 44, "errors": 0}, "drugs": { "161": { "rxcui": "161", "rxnorm_name": { ... }, "properties": { ... }, "rxterms": { ... } } } }</td></tr>
<tr><td style="word-wrap: break-word;">status</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Human-readable status message indicating success or the nature of any failure.</td><td style="word-wrap: break-word;">Successfully analyzed 48 drugs in class D007398 (MeSH)</td></tr>
</tbody>
</table>
</div>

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

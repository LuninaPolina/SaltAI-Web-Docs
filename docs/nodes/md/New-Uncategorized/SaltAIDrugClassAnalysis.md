# Drug Class Analysis

<table><tr><td style='vertical-align:top; width:60%; padding-right:16px;'>Runs a complete drug classification workflow: resolves a drug name or NDC to an RxCUI, fetches its drug classes from RxClass, and optionally retrieves mechanism-of-action data. Returns formatted JSON with classifications, summary statistics, and mechanism data (if requested).</td><td style='vertical-align:top; width:40%; text-align:right;'><img src='../../images/previews/New-Uncategorized/SaltAIDrugClassAnalysis.png' alt='Preview' style='max-width:100%; height:auto;'/></td></tr></table>

## Usage

Use this node to analyze how a drug is classified across systems (e.g., ATC, VA) and to gather mechanism-of-action context. Typical workflow: provide a drug name or NDC, choose the classification system (or all), decide whether to include mechanism data, then feed the JSON outputs into downstream reporting, visualization, or filtering nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| drug_identifier| True| STRING | The drug to analyze, specified as a common name or an NDC code depending on identifier_type. | atorvastatin |
| identifier_type| True| STRING (choice) | Indicates how drug_identifier should be interpreted. Choose 'drug_name' to resolve by name, or 'ndc' to resolve by NDC. | drug_name |
| classification_system| True| STRING (choice from RxClass sources) | Which classification system(s) to query. Accepts values from RxClass relationship sources (e.g., ATC, MEDRT, VA, RXNORM) or all. | ALL |
| include_mechanism| True| BOOLEAN | If true, also returns mechanism-of-action data for the RxCUI (when available). | true |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| drug_classifications| STRING | A JSON string containing the resolved RxCUI, a list of class entries (class_id, class_name, class_type, class_url), and a summary (total_classes, classification_systems, therapeutic_categories). | {"rxcui":"83367","classifications":[...],"summary":{"total_classes":5,"classification_systems":["ATC","VA"],"therapeutic_categories":[...]}} |
| mechanism_data| STRING | A JSON string with mechanism-of-action analysis for the RxCUI (content depends on data availability). Includes a note about potential need for external sources. | {"rxcui":"83367","mechanism_analysis":{...},"note":"Mechanism of action data may require integration with additional databases like DrugBank or MeSH"} |
| status| STRING | Human-readable status message describing success or the encountered error. | Successfully analyzed drug classes for atorvastatin (RXCUI: 83367) |

## Important Notes
- The node first resolves the input to an RxCUI using either drug name or NDC; if resolution fails, outputs will be empty JSON strings and status will indicate the error.
- Classification system options come from RxClass relationship sources. Using a broad option (e.g., all/ALL) returns more classes; using a specific source (e.g., ATC) filters results.
- Mechanism-of-action data availability may vary and can require external databases. If unavailable, mechanism_data may be minimal or empty.
- The output JSON uses lists for classification_systems and therapeutic_categories in the summary. Downstream nodes should parse the JSON string before use.
- If you intend to retrieve all classifications, ensure the 'classification_system' choice aligns with the available options (some environments may treat 'all' case-sensitively).

## Troubleshooting
- No RxCUI found or empty outputs: Verify the drug name spelling, try a more specific term, or switch to 'ndc' with a valid NDC.
- API error in status or error field in JSON: Confirm your classification_system value is a valid RxClass source or 'all/ALL', and that network access to RxNorm is available.
- Empty or sparse mechanism_data: Set include_mechanism to true and ensure the RxCUI is correct; note that some drugs may not have mechanism data from the connected source.
- Unexpectedly narrow results: Try selecting a broader classification_system (e.g., ALL) to include multiple classification systems.
- JSON parsing errors downstream: Ensure consumers parse the output strings as JSON before accessing fields.

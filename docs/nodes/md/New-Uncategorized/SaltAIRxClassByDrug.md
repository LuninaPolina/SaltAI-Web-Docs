# Drug Classes

<table><tr><td style='vertical-align:top; width:60%; padding-right:16px;'>Retrieves drug classification data for a specific RxNorm concept (RXCUI) from the RxClass service. Returns a formatted JSON string containing the classes and a status message. Handles API errors and validates required inputs.</td><td style='vertical-align:top; width:40%; text-align:right;'><img src='../../images/previews/New-Uncategorized/SaltAIRxClassByDrug.png' alt='Preview' style='max-width:100%; height:auto;'/></td></tr></table>

## Usage

Use this node when you already have an RxNorm RXCUI for a drug and need to look up its drug classes in RxClass. Commonly used after a step that resolves a drug name or NDC to an RXCUI. You can restrict results to a specific classification system or request all available systems.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| rxcui| True| STRING | The RxNorm Concept Unique Identifier for the target drug. Must be a non-empty string. | 83367 |
| classification_system| True| CHOICE | Which classification system(s) to query. Use 'ALL' to return classes from all supported systems, or select a specific source. | ALL |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| drug_classes| STRING | A JSON string with the RXCUI, the requested classification system, and the returned classes payload from RxClass. | {
  "rxcui": "83367",
  "classification_system": "ALL",
  "classes": { /* RxClass response object */ }
} |
| status| STRING | Human-readable status message indicating success or describing the error encountered. | Successfully retrieved drug classes for RXCUI 83367 |

## Important Notes
- Supported classification systems are determined by the RxClass/RxNorm service; selecting 'ALL' returns classes across available systems.
- Provide a valid, non-empty RXCUI. If you only have a drug name or NDC, first convert it to an RXCUI using an appropriate node (e.g., a search or normalization step).
- The node returns a JSON string; downstream nodes expecting structured data may need to parse this string.
- If the external RxClass API returns an error, the error details are included in the drug_classes JSON and reflected in the status.

## Troubleshooting
- Error: RXCUI cannot be empty: Ensure the rxcui input is provided and not just whitespace.
- API Error in status: Verify network connectivity and that the classification_system value is supported by RxClass. Try 'ALL' or a known source like ATC or MEDRT.
- Empty or unexpected classes in output: Confirm the RXCUI corresponds to the intended drug concept and that the selected classification system includes classes for it.
- Downstream parsing issues: Remember the 'drug_classes' output is a JSON string; parse it before accessing fields in subsequent steps.

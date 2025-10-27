# OpenFDA Drug Product Label

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries the OpenFDA Drug Label (SPL) endpoint to retrieve sections from prescription and OTC drug labeling. Supports both search and count actions over curated label fields (e.g., warnings, adverse reactions), with optional exact matching and result limiting. Returns JSON strings for both results and API metadata.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/OpenFDADProductLabelNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to pull specific sections of FDA drug labels for analysis, enrichment, or downstream text processing. Typical workflows include searching for label warnings or adverse reactions for a given drug name, aggregating counts of labels matching a criterion, or fetching instructions for use for prompt/context generation.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| field_value| True| STRING | The value to search for in the selected label field. Used in the OpenFDA query expression. | aspirin |
| field| True| ENUM | The drug label field to query against. Determines which section of the label is searched. | warnings |
| action| True| ENUM | Type of OpenFDA operation: 'search' returns matching records; 'count' returns aggregations over the selected field. | search |
| exact_match| True| BOOLEAN | If true, performs an exact match on the selected field (uses the '.exact' variant of the field). | false |
| limit| True| INT | Maximum number of results to return from the API. Minimum is 1. | 3 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| results| STRING | JSON string of the OpenFDA API results array (or count data when action is 'count'). | [{"id":"...","warnings":["..."],"adverse_reactions":["..."]}] |
| metadata| STRING | JSON string of the OpenFDA API metadata object, including paging and query info. | {"results":{"skip":0,"limit":3,"total":123},"disclaimer":"...","license":"..."} |

## Important Notes
- Endpoint used: https://api.fda.gov/drug/label.json
- Available fields include: abuse, adverse reactions, components, drug interactions, effective time, general_precautions, instructions for use, nursing_mothers, overdosage, precautions, warnings
- Exact match appends '.exact' to the selected field, which can reduce recall but improve precision
- When action is 'count', OpenFDA returns aggregation/count data instead of full records
- All inputs are required by the node; defaults are provided for convenience
- Category: SALT/OpenFDA/Drug Labels

## Troubleshooting
- No results returned: Try disabling exact_match, using a broader field (e.g., 'warnings'), or increasing limit
- Network error: Ensure internet connectivity and that api.fda.gov is reachable; retry the request
- JSON decode error: The API response may be malformed or unavailable; retry later
- Count action confusion: If expecting records but received counts, set action to 'search' instead of 'count'
- Unexpected matches: Verify the selected 'field' maps to the desired label section and adjust 'field_value' accordingly

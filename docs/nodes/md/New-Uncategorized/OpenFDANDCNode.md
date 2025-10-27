# OpenFDA NDC Directory

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries the OpenFDA National Drug Code (NDC) Directory API to retrieve drug product information. Supports search or count actions on common drug attributes (e.g., brand name, generic name, dosage form, route) with optional exact matching. Returns results and response metadata as JSON-formatted strings.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/OpenFDANDCNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to fetch structured drug product data from the OpenFDA NDC Directory. Typical workflow: choose a field (e.g., brand name), enter a search value (e.g., aspirin), select 'search' to fetch records or 'count' to get aggregated counts, optionally enable exact matching, set a result limit, and pass the outputs to downstream parsing or display nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| field_value| True| STRING | The value to query for within the selected field. | aspirin |
| field| True| one of ['active ingredient name', 'active ingredient strength', 'brand name', 'generic name', 'dosage form', 'route', 'packaging description'] | Which attribute to search in the NDC Directory. Each choice maps to a specific OpenFDA API field. | brand name |
| action| True| one of ['search', 'count'] | Choose 'search' to return matching records or 'count' to return aggregated counts grouped by the selected field. | search |
| exact_match| True| BOOLEAN | If true, applies exact matching on the selected field. | False |
| limit| True| INT | Maximum number of results to return (minimum 1). For 'count', limits the number of returned buckets. | 5 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| results| STRING | JSON-formatted string of the 'results' from OpenFDA. For 'search', contains matching records; for 'count', contains value/count pairs. | [{"brand_name": "ASPIRIN", "generic_name": "ASPIRIN", "dosage_form": "TABLET", "route": ["ORAL"]}] |
| metadata| STRING | JSON-formatted string of the 'meta' object from the OpenFDA response, including disclaimers, licensing, and pagination info. | {"disclaimer": "...", "results": {"skip": 0, "limit": 5, "total": 1234}} |

## Important Notes
- Field-to-API mappings: 'active ingredient name' -> active_ingredients.name; 'active ingredient strength' -> active_ingredients.strength; 'brand name' -> brand_name; 'generic name' -> generic_name; 'dosage form' -> dosage_form; 'route' -> route; 'packaging description' -> packaging.description.
- Exact matching appends '.exact' to the selected field for more precise queries.
- The node targets the endpoint /drug/ndc.json on api.fda.gov and may be subject to OpenFDA rate limits.
- Outputs are JSON strings; downstream nodes may need to parse them into objects to access fields.
- The 'limit' parameter controls the number of returned records or count buckets and must be at least 1.

## Troubleshooting
- No results: Verify the field and value, disable exact_match to broaden search, or adjust the value to a more general term.
- Rate limiting or network errors: Wait and retry, ensure internet connectivity, and reduce request frequency.
- Unexpected format when using 'count': Remember that 'count' returns aggregated value/count pairs rather than full product records.
- Invalid field selection: Use only the provided field options; custom fields are not supported.
- Truncated datasets: Increase 'limit' to retrieve more items, keeping OpenFDA pagination and rate limits in mind.

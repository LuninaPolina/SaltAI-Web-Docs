# DailyMed: NDC Lookup

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Looks up drug product information from the DailyMed API using an NDC (National Drug Code). Optionally validates the NDC format before querying and returns both raw JSON data and a readable summary, along with a validity flag. Can include brief package information in the summary.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/DailyMedNDCLookupNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you have an NDC and need to retrieve product details such as brand/generic names, manufacturer, active ingredients, dosage form, and packaging. Typical workflow: validate an NDC, fetch product info from DailyMed, and display or further process the JSON and human-readable summary.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| ndc_code| True| STRING | The NDC to look up. Hyphens and spaces are allowed; they are removed before the query. | 0378-6015-10 |
| validate_format| False| BOOLEAN | If true, checks NDC formatting (10 or 11 digits after removing hyphens/spaces) before querying. Returns an error if invalid. | True |
| include_package_info| False| BOOLEAN | If true, includes a short list of package descriptions and package NDCs (up to 3) in the formatted output. | True |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| product_info| STRING | Raw JSON string of the first DailyMed product result matching the NDC, or an error JSON if not found/invalid. | {"title": "Example Drug ...", "openfda": {"brand_name": ["Brand"], ...}} |
| formatted_info| STRING | Readable summary of the product (product title, brand/generic, manufacturer, active ingredients, dosage form, and optional packaging). Contains an error message if invalid/not found. | NDC Product Information\n==============================\nProduct: Example Drug...\nBrand: Brand\nGeneric: Generic Name\nManufacturer: Manufacturer Inc.\nActive Ingredients: acetaminophen\nDosage Form: tablet\n\nPackaging Information:\n  - Bottle of 100 (NDC: 12345-6789-10) |
| is_valid| BOOLEAN | True if the NDC format is valid and a product was found; false otherwise. | True |

## Important Notes
- This node accepts NDCs with or without hyphens/spaces; they are stripped before querying.
- Format validation considers an NDC valid if it is 10 or 11 digits after removing hyphens/spaces.
- Only the first matching product (if any) is returned from the DailyMed search.
- Formatted output includes up to 3 packaging entries when include_package_info is true.
- Network connectivity and DailyMed API availability affect results and latency.
- If invalid or not found, both outputs contain error information and is_valid is false.

## Troubleshooting
- Invalid NDC format error: Ensure the NDC resolves to 10 or 11 digits after removing hyphens/spaces, or set validate_format to false if you wish to bypass format checks.
- No product found: Verify the NDC is correct; consider alternate NDC hyphenation. The DailyMed database may not contain every packaging configuration.
- Network or API errors: Retry later, check internet access, or confirm DailyMed services are reachable.
- Missing fields in output: Some products may lack certain attributes (e.g., strength or manufacturer); rely on available fields in the JSON.

# DailyMed: Ingredient Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Searches the DailyMed database for products containing a specified active ingredient and optionally filters by dosage form, strength, and manufacturer. Returns raw product data as JSON, plus a readable summary with counts of dosage forms, manufacturers, and strength variations. Designed for quick ingredient-centric exploration of U.S. prescription and OTC drug listings.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/New-Uncategorized/DailyMedIngredientSearchNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to find all drug products that include a particular active ingredient, then narrow the list by dosage form or text-matching strength and manufacturer. Typical workflow: provide an ingredient (e.g., 'acetaminophen'), set a result limit, optionally select a dosage form and add partial-match filters for strength or manufacturer, then consume the JSON for downstream logic and the summary for UI display.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| ingredient| True| STRING | Active ingredient name to search for in DailyMed. | ibuprofen |
| limit| True| INT | Maximum number of products to retrieve (1–100). | 20 |
| dosage_form| False| any\|tablet\|capsule\|liquid\|injection\|cream\|ointment | Optional filter to include only products whose dosage form contains this value. 'any' returns all forms. | tablet |
| strength_filter| False| STRING | Optional partial-text filter applied to product strength values (case-insensitive). | 200 mg |
| manufacturer_filter| False| STRING | Optional partial-text filter applied to manufacturer name(s) (case-insensitive). | Teva |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| products_json| STRING | JSON array of matched DailyMed products after applying filters. | [{ "title": "IBUPROFEN 200 MG", "dosage_form": ["TABLET"], "openfda": {"manufacturer_name": ["Example Pharma"]}, ... }] |
| summary| STRING | Human-readable summary with totals, top dosage forms, manufacturers, and count of unique strengths. | Ingredient Search Summary: Ibuprofen ================================================== Total Products Found: 18  Dosage Forms:   - TABLET: 10 products   - CAPSULE: 5 products  Top Manufacturers:   - Example Pharma: 6 products  Strength Variations: 7 different strengths available |
| product_count| INT | Number of products returned after all filters. | 18 |

## Important Notes
- Filtering is case-insensitive and uses partial matches for strength and manufacturer.
- Dosage form filtering checks if the selected value appears within the product’s dosage form text; exact standardized forms may vary.
- Results depend on DailyMed API availability and may change over time.
- Some products may lack fields like strength or manufacturer; those items will be excluded by corresponding filters.
- The node queries DailyMed services/v2 spls.json by ingredient and then applies client-side filters, so limit applies before filters are applied.

## Troubleshooting
- No results returned: Verify the ingredient spelling, increase the limit, or relax filters (set dosage_form to 'any' and clear strength/manufacturer filters).
- Too few results after filtering: Some products may not include strength or manufacturer data—remove those filters to include more results.
- Timeout or API error: Check network connectivity and retry; DailyMed may be rate-limited or temporarily unavailable.
- Unexpected dosage form matches: The filter is substring-based; try broader terms (e.g., 'cap' for capsules) or set 'any'.
- Summary seems sparse: If many products lack certain fields, counts for manufacturers or strengths may be limited.

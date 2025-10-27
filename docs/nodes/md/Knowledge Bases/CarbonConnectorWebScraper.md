# Web URLs

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Connects Salt to the Carbon Web Scraper integration to ingest content from one or more web URLs. It delegates all core behavior to the Carbon data connector base, which handles authentication, job dispatch, and retrieval of scraped content. Use this node to bring publicly accessible or permitted web content into Carbon-managed storage for downstream analysis.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorWebScraper.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to fetch and index content from websites as part of a data ingestion pipeline. Place it at the start of workflows that require external web data (documentation sites, blogs, knowledge bases) before processing steps like parsing, chunking, embedding, or search. Ensure your Carbon service and integration credentials are configured in your environment.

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
<tr><td style="word-wrap: break-word;">Not specified</td><td>False</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Inputs are defined by the underlying Carbon data connector base. Typically includes one or more URLs and optional scraping parameters (such as depth, inclusion rules, or auth) depending on your Carbon configuration.</td><td style="word-wrap: break-word;">Not specified</td></tr>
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
<tr><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">Not specified</td><td style="word-wrap: break-word;">The output is provided by the Carbon data connector base. It commonly represents references to ingested files/records stored by Carbon, which can be consumed by downstream nodes.</td><td style="word-wrap: break-word;">Not specified</td></tr>
</tbody>
</table>
</div>

## Important Notes
- This node uses the Carbon Web Scraper integration; the integration must be enabled and properly configured in your Carbon service.
- Network accessibility and site permissions apply. If URLs are blocked (e.g., robots.txt, authentication), scraping may fail or be limited.
- Exact inputs and outputs are inherited from the base Carbon data connector and may vary by deployment/version.
- The display name for this node in the UI is "Web URLs".

## Troubleshooting
- If no data is returned, verify that the target URLs are reachable from your environment and not blocked by the site’s policies.
- Check that your Carbon service credentials and base URL settings are correctly configured in the environment.
- If scraping stops early or misses pages, review your integration’s crawl settings (depth, inclusion/exclusion rules) in Carbon.
- For authentication-protected sites, ensure the integration is configured with valid credentials or tokens supported by your Carbon setup.

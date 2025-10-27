# Web URLs

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Connects to Salt AI's Carbon Web Scraper integration to fetch and ingest content from publicly accessible web pages. It serves as a data connector, delegating scraping to the Carbon service and returning references to the ingested content. This node is part of the Carbon connector family and targets the WEB_SCRAPER integration.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Knowledge Bases/CarbonConnectorWebScraper.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to bring external web content (articles, documentation pages, blogs, etc.) into your workflow for downstream tasks like search, retrieval, or analysis. Typically placed early in a pipeline to collect data that will be indexed or processed by other nodes and services.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| Not specified| False| Not specified | This node inherits its interface from the Carbon data connector base. Specific input fields (such as user identity, URL list, or configuration options) are defined by the base node and integration configuration. | Not specified |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Not specified| Not specified | Returns data or references produced by the Carbon Web Scraper integration (for example, ingested file references or content handles) for use in subsequent nodes. | Not specified |

## Important Notes
- This node targets the Carbon Web Scraper integration and requires that the Carbon service be reachable and properly configured.
- Authentication and permissions are managed via the Carbon service; ensure the invoking user or workflow has access to create and read Carbon content.
- Input and output schemas are inherited from the Carbon data connector base and may include user identifiers, URL lists, and optional scraping parameters.
- The display name for this node is "Web URLs" in the UI.

## Troubleshooting
- If no content is returned, verify that the URLs are publicly accessible and not blocked by robots.txt or authentication walls.
- If the node fails or times out, check connectivity to the Carbon service and confirm your Carbon token or credentials are valid.
- If you encounter unexpected input validation errors, review the base Carbon connector node requirements in your environment, as inputs are defined by the shared base class.
- If scraped content appears truncated or missing, check the target site's anti-scraping measures or rate limits and adjust your workflow accordingly.

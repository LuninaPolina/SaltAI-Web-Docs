# Web Scraper

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Fetches and processes web pages starting from one or more URLs, optionally following links up to a specified depth. It can also run one or more textual queries against the scraped content via an external service, returning formatted answers and the collected documents. Includes timeout and per-item error annotations.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Agents/WebScraper.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to crawl specified web pages (depth 0–3) and optionally ask queries about the scraped content. Provide at least one URL, choose the crawl depth, and optionally include line-separated queries. The node returns a human-readable answers block and a JSON string of the scraped documents for downstream use.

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
<tr><td style="word-wrap: break-word;">urls</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">One or multiple URLs to scrape. Separate multiple URLs with line breaks. At least one non-empty URL is required.</td><td style="word-wrap: break-word;">https://example.com\nhttps://news.ycombinator.com</td></tr>
<tr><td style="word-wrap: break-word;">max_depth</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum link-following depth for recursive scraping. 0 means only the given URLs are scraped; higher values follow links from those pages (up to 3).</td><td style="word-wrap: break-word;">1</td></tr>
<tr><td style="word-wrap: break-word;">queries</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional queries to answer based on the scraped content. Provide zero or more queries separated by line breaks. Leave empty to skip Q&A and only return documents.</td><td style="word-wrap: break-word;">What is the main topic of the page?\nList key takeaways.</td></tr>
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
<tr><td style="word-wrap: break-word;">answers</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A formatted text block with each query and its corresponding answer. If queries are empty, this may be an empty string.</td><td style="word-wrap: break-word;">**Query**\n\nWhat is the main topic of the page?\n\n**Answer**\n\nThe page discusses ...</td></tr>
<tr><td style="word-wrap: break-word;">documents</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted string containing the list of scraped documents, including names and contents. Errors encountered per page are annotated in the content field.</td><td style="word-wrap: break-word;">[\n  {\n    "name": "https://example.com",\n    "content": "Full page text or extracted content..."\n  }\n]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Depth is limited to 0–3; higher values are not allowed.
- At least one non-empty URL is required; otherwise the node raises an error.
- Large or complex pages and higher depths increase processing time and can trigger timeouts (default ~300s).
- Queries may be left empty; the node will then only return documents.
- Answers are returned as a single formatted string, while documents are returned as a JSON string for programmatic use.
- If a page or query fails during processing, the output includes an explanatory note (e.g., 'Page was skipped due to exception').
- This node depends on an external Agents service endpoint; network or service issues will cause the node to fail.

## Troubleshooting
- Error: 'Please provide at least one non empty URL!': Ensure the 'urls' field includes at least one valid, non-empty URL line.
- Error: 'Request to Agents service failed ...': Check network connectivity, service availability, and endpoint configuration; retry with fewer URLs or lower depth.
- Timeouts or slow runs: Reduce max_depth, decrease the number of URLs, or avoid very heavy pages.
- No answers returned: Provide non-empty queries (one per line). If queries are provided but marked as skipped, review the error notes in the answers block.
- Downstream parsing issues: The 'documents' output is a JSON string; ensure downstream nodes parse it as JSON and handle Unicode/indentation correctly.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Agents/WebScraper/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>


# WebSearchTavily

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Performs a web search using the Tavily search service via the Salt Agents API. Returns a concise answer (optional) and a JSON-formatted list of sourced documents. Supports configurable depth, topic (general/news), domain inclusion/exclusion, and optional raw content extraction.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Agents/WebSearchTavily.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need up-to-date, sourced web information for research, RAG pipelines, or agent workflows. Provide a clear query, select search depth and topic, and optionally restrict or exclude domains. The node can return a short synthesized answer along with structured documents suitable for downstream parsing or citation.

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
<tr><td style="word-wrap: break-word;">query</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The search query to send to Tavily. Must be a non-empty string.</td><td style="word-wrap: break-word;">What is the latest on EU AI regulation?</td></tr>
<tr><td style="word-wrap: break-word;">search_depth</td><td>True</td><td style="word-wrap: break-word;">basic \| advanced</td><td style="word-wrap: break-word;">Controls the depth of the search. Basic is faster/cheaper; Advanced is more comprehensive.</td><td style="word-wrap: break-word;">advanced</td></tr>
<tr><td style="word-wrap: break-word;">max_results</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of results to return.</td><td style="word-wrap: break-word;">8</td></tr>
<tr><td style="word-wrap: break-word;">topic</td><td>True</td><td style="word-wrap: break-word;">general \| news</td><td style="word-wrap: break-word;">Select the category of search. Use 'news' for recent coverage.</td><td style="word-wrap: break-word;">news</td></tr>
<tr><td style="word-wrap: break-word;">days</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Only applicable when topic is 'news'. Number of days back from today to include in results.</td><td style="word-wrap: break-word;">7</td></tr>
<tr><td style="word-wrap: break-word;">include_answer</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, includes a short synthesized answer to the query.</td><td style="word-wrap: break-word;">True</td></tr>
<tr><td style="word-wrap: break-word;">include_raw_content</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, includes raw text content of results; otherwise only the most query-relevant extracted content is returned.</td><td style="word-wrap: break-word;">False</td></tr>
<tr><td style="word-wrap: break-word;">include_domains</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Line-break separated domains to explicitly include in the search.</td><td style="word-wrap: break-word;">ec.europa.eu parliament.europa.eu</td></tr>
<tr><td style="word-wrap: break-word;">exclude_domains</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Line-break separated domains to explicitly exclude from the search.</td><td style="word-wrap: break-word;">wikipedia.org</td></tr>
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
<tr><td style="word-wrap: break-word;">answer</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A brief synthesized answer to the query (included when include_answer is true).</td><td style="word-wrap: break-word;">The EU’s AI Act has entered final approval stages, with key provisions on high-risk systems and transparency expected to take effect in phases starting 2025.</td></tr>
<tr><td style="word-wrap: break-word;">documents</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted string containing a list of sourced documents with metadata (e.g., title, url, content/excerpts).</td><td style="word-wrap: break-word;">[   {     "title": "EU AI Act: Final Text Explained",     "url": "https://ec.europa.eu/...",     "snippet": "The AI Act introduces risk-based obligations...",     "published_date": "2025-03-12"   } ]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- The node calls the Salt Agents service endpoint for Tavily. Ensure the Agents service and Tavily integration are configured and reachable.
- Query must be a non-empty string; empty queries will raise an error.
- The 'days' parameter is only applicable when topic is set to 'news'.
- Use line breaks to separate multiple domains in include_domains and exclude_domains.
- include_answer controls whether the 'answer' output is populated; when false, expect an empty or omitted answer.
- include_raw_content may increase payload size; if off, only AI-extracted, query-relevant content is returned.
- search_depth affects cost and coverage: basic (1 credit) vs advanced (2 credits) per tooltip.
- Network timeout is set to 60 seconds; long-running searches may fail if the upstream service is slow.

## Troubleshooting
- Error: 'Parameter query should be a non empty string!' — Provide a non-empty query.
- Agents service error (non-200 or connection failure): Verify service URL configuration, network connectivity, and Tavily API availability.
- JSON decode error on documents: The response was not valid JSON; retry or check service status/logs.
- No answer returned: Ensure include_answer is set to true. Some queries may still yield no synthesized answer if the service cannot produce one.
- Unexpected results time range: 'days' only affects 'news' topic. Set topic=news for time-bounded searches.
- Domain filtering not working: Ensure domains are separated by line breaks and contain valid hostnames without protocols (e.g., example.com).
- Fewer results than max_results: This can occur if fewer relevant documents are available or filters are too restrictive. Reduce filters or increase time range.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Agents/WebSearchTavily/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>


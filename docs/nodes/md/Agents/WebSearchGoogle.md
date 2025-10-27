# Google Web Search

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a Google-style web search through the Agents service and returns the found documents as a JSON-formatted string. Supports common search operators (quotes, exclusions, site:, filetype:, related:) and optional filters like SafeSearch and time range. Designed as a utility node for retrieving web results that can be passed to downstream processing nodes.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Agents/WebSearchGoogle.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to query the web and retrieve structured search results for further analysis, summarization, or RAG workflows. Provide a non-empty search query, optionally constrain results by time and safety level, and select how many results to retrieve (up to 10). Feed the returned JSON string of documents into parsers, re-rankers, summarizers, or citation builders.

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
<tr><td style="word-wrap: break-word;">query</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The search phrase. Accepts standard Google-style notations: exact match with quotes, exclude terms with '-', limit to domain with site:, restrict by file type with filetype:, and find related sites with related:. Enter as you would in Google Search Console.</td><td style="word-wrap: break-word;">"large language models" site:arxiv.org filetype:pdf -survey</td></tr>
<tr><td style="word-wrap: break-word;">max_results</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of search results to return. Capped between 1 and 10.</td><td style="word-wrap: break-word;">5</td></tr>
<tr><td style="word-wrap: break-word;">safesearch</td><td>True</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">Enable SafeSearch-style filtering to reduce adult or explicit content.</td><td style="word-wrap: break-word;">true</td></tr>
<tr><td style="word-wrap: break-word;">timelimit</td><td>True</td><td style="word-wrap: break-word;">CHOICE['None','d','w','m','y']</td><td style="word-wrap: break-word;">Optional time filter. Limit results within the last number of Days (d), Weeks (w), Months (m), or Years (y). Set to 'None' to disable time filtering.</td><td style="word-wrap: break-word;">w</td></tr>
<tr><td style="word-wrap: break-word;">timelimit_number</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Used only when timelimit is not 'None'. The number of time units to look back. For example, timelimit='w' and timelimit_number=2 restricts results to the last 2 weeks.</td><td style="word-wrap: break-word;">2</td></tr>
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
<tr><td style="word-wrap: break-word;">documents</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">A JSON-formatted string representing the search results. Typically an array of document objects (e.g., title, URL, snippet, and related metadata), ready for downstream parsing or summarization.</td><td style="word-wrap: break-word;">[   {     "title": "Understanding Large Language Models",     "url": "https://example.com/llm-overview",     "snippet": "An overview of LLMs, their capabilities, and limitations..."   } ]</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Query must be a non-empty string; empty queries will raise an error.
- The node returns only 'documents' (a JSON string). It does not produce a direct answer/summary.
- max_results is limited to 10.
- timelimit_number is used only if timelimit is set to d, w, m, or y; it has no effect when timelimit is 'None'.
- SafeSearch filtering is a best-effort filter and may not remove all sensitive content.
- Network requests have a timeout (approx. 60 seconds). Slow or unreachable services can cause failures.

## Troubleshooting
- Empty query error: Ensure 'query' is not blank or whitespace.
- Non-200 response from service: Check service health, credentials/config for Agents service, and that your inputs are valid.
- Timeouts or connectivity issues: Verify network access to the Agents service and retry with simpler queries or fewer results.
- Unexpected output format: The 'documents' field is a JSON string; parse it before accessing fields in downstream nodes.
- No results returned: Broaden the query, remove restrictive operators (e.g., site: or filetype:), or increase max_results within the allowed range.
- Time filter not applied: Confirm timelimit is set to d/w/m/y and timelimit_number is a positive integer.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Agents/WebSearchGoogle/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>


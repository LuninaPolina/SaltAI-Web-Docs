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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| query| True| STRING | The search phrase. Accepts standard Google-style notations: exact match with quotes, exclude terms with '-', limit to domain with site:, restrict by file type with filetype:, and find related sites with related:. Enter as you would in Google Search Console. | "large language models" site:arxiv.org filetype:pdf -survey |
| max_results| True| INT | Maximum number of search results to return. Capped between 1 and 10. | 5 |
| safesearch| True| BOOLEAN | Enable SafeSearch-style filtering to reduce adult or explicit content. | true |
| timelimit| True| CHOICE['None','d','w','m','y'] | Optional time filter. Limit results within the last number of Days (d), Weeks (w), Months (m), or Years (y). Set to 'None' to disable time filtering. | w |
| timelimit_number| True| INT | Used only when timelimit is not 'None'. The number of time units to look back. For example, timelimit='w' and timelimit_number=2 restricts results to the last 2 weeks. | 2 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| documents| STRING | A JSON-formatted string representing the search results. Typically an array of document objects (e.g., title, URL, snippet, and related metadata), ready for downstream parsing or summarization. | [
  {
    "title": "Understanding Large Language Models",
    "url": "https://example.com/llm-overview",
    "snippet": "An overview of LLMs, their capabilities, and limitations..."
  }
] |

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

<div style="margin: 20px 0;"><img src="../../../images/assets/Agents/WebSearchGoogle/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>


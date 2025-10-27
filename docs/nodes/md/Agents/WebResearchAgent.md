# Web Research Agent

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a guided web (and/or local documents) research workflow and returns a structured report plus references. You can constrain sources to specific URLs, include a local documents folder, and choose different LLMs for fast, smart, and strategic reasoning steps.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Agents/WebResearchAgent.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need an on-demand research report with citations. Provide a clear search query, pick a report type and format, optionally restrict sources to specific URLs or include a folder of local documents, and select the embedding/LLM models. The node will search, synthesize findings, and output a report string and a references string for downstream nodes (e.g., formatting, storage, or display).

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| salt_user_id| True| HIDDEN | Internal Salt user identifier used for service calls and attribution. | SALTAI_USER_ID |
| query| True| STRING | Your research question or search query. Can be multi-line and include context. | What are the latest trends in on-device LLM inference for mobile apps in 2024? |
| report_type| True| One of predefined report types | Selects the research plan/template (e.g., how the research is structured and what to emphasize). See the dropdown tooltip for available options. | Not specified |
| report_format| True| One of predefined report formats | Output format/style of the report. See the dropdown tooltip for available options. | Not specified |
| task_context| False| STRING | Additional context that should guide the research (e.g., form data, constraints, audience). | Audience: product managers; Focus: competitive differentiation and pricing. |
| embed_model| True| ENUM | Embedding model used to retrieve relevant context. Impacts retrieval quality and cost. | text-embedding-3-small |
| fast_llm_model| True| ENUM | LLM for fast operations like brief summaries. | gpt-4o-mini |
| smart_llm_model| True| ENUM | LLM for more thorough reasoning and writing the main report. | gpt-4o-2024-08-06 |
| strategic_llm_model| True| ENUM | LLM for strategic planning steps (e.g., research plans/strategies). | o1-preview |
| source_urls| False| STRING | Restrict research to specific sources. No page traversal. Provide one or multiple URLs separated by commas. | https://arxiv.org, https://openai.com/research |
| combine_source_urls_with_web| False| BOOLEAN | If true, also perform a general web search in addition to the specified source URLs. | false |
| local_documents_path| False| STRING | Path to a folder of local documents to include in research. | /workspace/docs/research_papers |
| combine_local_documents_with_web| False| BOOLEAN | If true, also perform a general web search in addition to the local documents. | false |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| report| STRING | The generated research report in the selected format/style. | Executive summary, key findings, analysis sections, and conclusions as plain text or formatted text. |
| references| STRING | Citations/references gathered during research (typically a list of sources/links, serialized as text). | [{"title": "Paper A", "url": "https://..."}, {"title": "Blog B", "url": "https://..."}] |

## Important Notes
- If you provide specific source URLs and do NOT enable combining with web search, the research will be restricted to those sources.
- Providing a local documents path includes those files; combining with web search can broaden coverage.
- Model selections affect cost, speed, and output quality; choose lighter models for quick drafts and stronger models for in-depth reports.
- Long or complex research may take some time to complete; allow for extended processing.
- References are returned as a string; if you need structured data, parse the string accordingly.

## Troubleshooting
- Empty or low-quality report: Refine the query, add task_context for clarity, or choose a more capable LLM model.
- No references returned: Ensure the query and source settings yield indexable content; try enabling web search or adding valid URLs.
- Invalid local_documents_path: Verify the path exists and is accessible by the runtime environment.
- Service error or timeout: Retry later, simplify the query, or reduce constraints; ensure network access to the research service is available.
- Unexpected output format: Confirm the selected report_format and parse the references string if you need structured data.

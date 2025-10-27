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
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Internal Salt user identifier used for service calls and attribution.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">query</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Your research question or search query. Can be multi-line and include context.</td><td style="word-wrap: break-word;">What are the latest trends in on-device LLM inference for mobile apps in 2024?</td></tr>
<tr><td style="word-wrap: break-word;">report_type</td><td>True</td><td style="word-wrap: break-word;">One of predefined report types</td><td style="word-wrap: break-word;">Selects the research plan/template (e.g., how the research is structured and what to emphasize). See the dropdown tooltip for available options.</td><td style="word-wrap: break-word;">Not specified</td></tr>
<tr><td style="word-wrap: break-word;">report_format</td><td>True</td><td style="word-wrap: break-word;">One of predefined report formats</td><td style="word-wrap: break-word;">Output format/style of the report. See the dropdown tooltip for available options.</td><td style="word-wrap: break-word;">Not specified</td></tr>
<tr><td style="word-wrap: break-word;">task_context</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Additional context that should guide the research (e.g., form data, constraints, audience).</td><td style="word-wrap: break-word;">Audience: product managers; Focus: competitive differentiation and pricing.</td></tr>
<tr><td style="word-wrap: break-word;">embed_model</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">Embedding model used to retrieve relevant context. Impacts retrieval quality and cost.</td><td style="word-wrap: break-word;">text-embedding-3-small</td></tr>
<tr><td style="word-wrap: break-word;">fast_llm_model</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">LLM for fast operations like brief summaries.</td><td style="word-wrap: break-word;">gpt-4o-mini</td></tr>
<tr><td style="word-wrap: break-word;">smart_llm_model</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">LLM for more thorough reasoning and writing the main report.</td><td style="word-wrap: break-word;">gpt-4o-2024-08-06</td></tr>
<tr><td style="word-wrap: break-word;">strategic_llm_model</td><td>True</td><td style="word-wrap: break-word;">ENUM</td><td style="word-wrap: break-word;">LLM for strategic planning steps (e.g., research plans/strategies).</td><td style="word-wrap: break-word;">o1-preview</td></tr>
<tr><td style="word-wrap: break-word;">source_urls</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Restrict research to specific sources. No page traversal. Provide one or multiple URLs separated by commas.</td><td style="word-wrap: break-word;">https://arxiv.org, https://openai.com/research</td></tr>
<tr><td style="word-wrap: break-word;">combine_source_urls_with_web</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, also perform a general web search in addition to the specified source URLs.</td><td style="word-wrap: break-word;">false</td></tr>
<tr><td style="word-wrap: break-word;">local_documents_path</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Path to a folder of local documents to include in research.</td><td style="word-wrap: break-word;">/workspace/docs/research_papers</td></tr>
<tr><td style="word-wrap: break-word;">combine_local_documents_with_web</td><td>False</td><td style="word-wrap: break-word;">BOOLEAN</td><td style="word-wrap: break-word;">If true, also perform a general web search in addition to the local documents.</td><td style="word-wrap: break-word;">false</td></tr>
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
<tr><td style="word-wrap: break-word;">report</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The generated research report in the selected format/style.</td><td style="word-wrap: break-word;">Executive summary, key findings, analysis sections, and conclusions as plain text or formatted text.</td></tr>
<tr><td style="word-wrap: break-word;">references</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Citations/references gathered during research (typically a list of sources/links, serialized as text).</td><td style="word-wrap: break-word;">[{"title": "Paper A", "url": "https://..."}, {"title": "Blog B", "url": "https://..."}]</td></tr>
</tbody>
</table>
</div>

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

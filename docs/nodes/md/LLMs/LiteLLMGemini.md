# Gemini LLM

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries Google Gemini models via the LiteLLM service. Builds a chat-style request from a system prompt and a user prompt (with optional dynamic placeholders), sends it to the selected Gemini model, and returns the model’s text response. Automatically fetches available models from the service when possible and falls back to a curated model list if needed.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/LLMs/LiteLLMGemini.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to generate, analyze, or transform text with Gemini models. Provide a clear system prompt to set behavior, a user prompt (optionally referencing {{input_1}} to {{input_4}} for dynamic context), and select a model. Commonly used for summarization, drafting content, Q&A, and reasoning tasks. Connect external context (knowledge bases or upstream nodes) to the optional input fields and reference them in the prompt.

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
<tr><td style="word-wrap: break-word;">model</td><td>True</td><td style="word-wrap: break-word;">CHOICE</td><td style="word-wrap: break-word;">Select a Gemini model. The list is fetched from the LiteLLM service when available; otherwise a fallback list is used.</td><td style="word-wrap: break-word;">gemini-2.5-flash</td></tr>
<tr><td style="word-wrap: break-word;">system_prompt</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Sets behavior, tone, and formatting rules for the assistant. If empty, only the user prompt is sent.</td><td style="word-wrap: break-word;">You are a concise assistant. Prefer bullet points when listing items.</td></tr>
<tr><td style="word-wrap: break-word;">prompt</td><td>True</td><td style="word-wrap: break-word;">DYNAMIC_STRING</td><td style="word-wrap: break-word;">User prompt to send to the model. Can include placeholders like {{input_1}} to {{input_4}} that will be replaced with the corresponding inputs.</td><td style="word-wrap: break-word;">Summarize the following notes: {{input_1}} Focus on deadlines and owners.</td></tr>
<tr><td style="word-wrap: break-word;">temperature</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Controls randomness/creativity of the response. Higher values produce more varied outputs.</td><td style="word-wrap: break-word;">0.5</td></tr>
<tr><td style="word-wrap: break-word;">max_tokens</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum length of the generated response in tokens.</td><td style="word-wrap: break-word;">1024</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Internal user identifier passed through the request.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">input_1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional dynamic context referenced in the prompt via {{input_1}}.</td><td style="word-wrap: break-word;">Project Alpha notes: kickoff on Nov 3, owner: Dana</td></tr>
<tr><td style="word-wrap: break-word;">input_2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional dynamic context referenced in the prompt via {{input_2}}.</td><td style="word-wrap: break-word;">Priority tasks: finalize brief, confirm budget</td></tr>
<tr><td style="word-wrap: break-word;">input_3</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional dynamic context referenced in the prompt via {{input_3}}.</td><td style="word-wrap: break-word;">Stakeholders: Ops, Marketing</td></tr>
<tr><td style="word-wrap: break-word;">input_4</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional dynamic context referenced in the prompt via {{input_4}}.</td><td style="word-wrap: break-word;">Risks: supplier delay, scope creep</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The model’s generated text response.</td><td style="word-wrap: break-word;">Here is a concise summary with key deadlines and owners...</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Model availability is fetched from the LiteLLM list_models endpoint; if it fails, a fallback list (e.g., gemini-2.5-flash, gemini-2.5-pro, gemini-2.0-flash, gemini-flash-latest, gemma-3-* variants) is used.
- Use {{input_1}} ... {{input_4}} inside the prompt to inject optional context. If not provided, placeholders are simply left out after compilation.
- temperature and max_tokens are passed to the backend as additional parameters; default timeout for the request is 90 seconds.
- If an invalid model name is selected (not found in the options), the node will raise an error.
- The node sends a single-turn message array: optional system message plus one user message built from the compiled prompt.

## Troubleshooting
- Request failed or timed out: Ensure the LiteLLM service is reachable and increase the timeout if needed. Check network connectivity and service health.
- Model not found error: Re-select the model from the dropdown so it matches the fetched/fallback list. Do not manually type model names not in the list.
- Empty or poor responses: Lower temperature for more deterministic outputs; increase max_tokens if responses are cut off.
- Placeholders not replaced: Confirm you referenced {{input_1}} to {{input_4}} exactly and that the corresponding inputs are connected or populated.
- Inconsistent model list: If the dynamic model list fails to load, the node uses the fallback list; try again later if you need newly added models from the service.

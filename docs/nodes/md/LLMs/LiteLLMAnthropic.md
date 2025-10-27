# Anthropic LLM

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Sends a prompt to an Anthropic Claude model via the LiteLLM service and returns the model’s text response. Supports a system prompt, a user prompt with dynamic placeholders, temperature, and maximum token controls. Automatically fetches available Anthropic models from the LLM service, with a built-in fallback list if the service list is unavailable.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/LLMs/LiteLLMAnthropic.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node to generate text with Anthropic Claude models (e.g., drafting, summarization, Q&A). Select a model, set optional system instructions, and craft a user prompt. You can inject external context into the prompt using up to four optional input fields and placeholders like {{input_1}} within the prompt. Typically placed after data retrieval/processing nodes and before downstream consumers of the generated text.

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
<tr><td style="word-wrap: break-word;">model</td><td>True</td><td style="word-wrap: break-word;">STRING (select)</td><td style="word-wrap: break-word;">The Anthropic Claude model to use. The list is fetched from the LLM service; if unavailable, a fallback list is shown.</td><td style="word-wrap: break-word;">claude-3-5-sonnet-20241022</td></tr>
<tr><td style="word-wrap: break-word;">system_prompt</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">High-level instructions that guide the model’s behavior, style, and constraints. Leave empty to skip.</td><td style="word-wrap: break-word;">You are a helpful, concise assistant. Prefer bullet points when listing items.</td></tr>
<tr><td style="word-wrap: break-word;">prompt</td><td>True</td><td style="word-wrap: break-word;">DYNAMIC_STRING</td><td style="word-wrap: break-word;">The main user prompt. Supports placeholders for optional inputs using {{input_1}} ... {{input_4}}.</td><td style="word-wrap: break-word;">Summarize the following context: {{input_1}}. Focus on key takeaways and risks.</td></tr>
<tr><td style="word-wrap: break-word;">temperature</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Controls randomness/creativity. 0 = deterministic, 1 = very creative.</td><td style="word-wrap: break-word;">0.5</td></tr>
<tr><td style="word-wrap: break-word;">max_tokens</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum length of the response in tokens.</td><td style="word-wrap: break-word;">1024</td></tr>
<tr><td style="word-wrap: break-word;">input_1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional context to inject into the prompt via {{input_1}}.</td><td style="word-wrap: break-word;">Quarterly sales report text...</td></tr>
<tr><td style="word-wrap: break-word;">input_2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional context to inject into the prompt via {{input_2}}.</td><td style="word-wrap: break-word;">Customer feedback notes...</td></tr>
<tr><td style="word-wrap: break-word;">input_3</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional context to inject into the prompt via {{input_3}}.</td><td style="word-wrap: break-word;">Competitor analysis...</td></tr>
<tr><td style="word-wrap: break-word;">input_4</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional context to inject into the prompt via {{input_4}}.</td><td style="word-wrap: break-word;">Product specs and constraints...</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Internal user identifier. Automatically provided by the system.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The text response returned by the selected Anthropic Claude model.</td><td style="word-wrap: break-word;">Here are the key takeaways from the report...</td></tr>
</tbody>
</table>
</div>

## Important Notes
- The node fetches available Anthropic models from the LLM service. If that fails, it shows a fallback list (e.g., claude-3-5-sonnet-20241022, claude-3-haiku-20240307).
- Use {{input_1}} ... {{input_4}} inside the prompt to dynamically insert optional inputs.
- temperature and max_tokens are forwarded to the LLM service as generation parameters.
- Long-running requests use a heartbeat mechanism to avoid appearing stalled; however, the service still enforces a default timeout.

## Troubleshooting
- Model ID not found: Select a model from the provided dropdown. If you typed a custom value, it may not match the available/fallback models.
- Service unavailable or timeout: Ensure the LLM service endpoint is reachable and try again. Reduce max_tokens or simplify the prompt if requests are timing out.
- Unexpectedly short or empty responses: Increase max_tokens or provide clearer instructions/context in system_prompt and prompt.
- Placeholders not replaced: Make sure you used the exact placeholder names (e.g., {{input_1}}) and that the corresponding optional inputs are connected or filled.

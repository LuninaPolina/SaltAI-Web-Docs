# Groq LLM

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a chat-style LLM request against Groq-hosted models using the LiteLLM service. Supports a system prompt, a user prompt with dynamic placeholders, and common generation controls like temperature and max tokens. The model list is fetched dynamically for the Groq provider, with fallbacks when the remote list is unavailable.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/LLMs/LiteLLMGroq.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you want text generation or analysis from Groq models within a workflow. Select a model, provide a system prompt to set behavior, and write your main prompt. You can pass external strings via input_1–input_4 and reference them in your prompt using placeholders like {{input_1}}.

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
<tr><td style="word-wrap: break-word;">model</td><td>True</td><td style="word-wrap: break-word;">List of available model names for Groq</td><td style="word-wrap: break-word;">The Groq model to use. The list is retrieved dynamically; if not available, a fallback list is used.</td><td style="word-wrap: break-word;">llama-3.1-8b-instant</td></tr>
<tr><td style="word-wrap: break-word;">system_prompt</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Guidelines for how the AI should respond (style, tone, rules). If empty, no system role message is sent.</td><td style="word-wrap: break-word;">You are a concise assistant. Answer directly and clearly.</td></tr>
<tr><td style="word-wrap: break-word;">prompt</td><td>True</td><td style="word-wrap: break-word;">DYNAMIC_STRING</td><td style="word-wrap: break-word;">The main user prompt. You can reference optional inputs using placeholders like {{input_1}}–{{input_4}}.</td><td style="word-wrap: break-word;">Summarize the following text: {{input_1}}</td></tr>
<tr><td style="word-wrap: break-word;">temperature</td><td>True</td><td style="word-wrap: break-word;">FLOAT</td><td style="word-wrap: break-word;">Controls randomness/creativity of responses. 0 = deterministic, 1 = most creative.</td><td style="word-wrap: break-word;">0.5</td></tr>
<tr><td style="word-wrap: break-word;">max_tokens</td><td>True</td><td style="word-wrap: break-word;">INT</td><td style="word-wrap: break-word;">Maximum number of tokens to generate for the response.</td><td style="word-wrap: break-word;">1024</td></tr>
<tr><td style="word-wrap: break-word;">salt_user_id</td><td>True</td><td style="word-wrap: break-word;">HIDDEN</td><td style="word-wrap: break-word;">Hidden context field for user identification in the service.</td><td style="word-wrap: break-word;">SALTAI_USER_ID</td></tr>
<tr><td style="word-wrap: break-word;">input_1</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional external text to inject into the prompt via {{input_1}}.</td><td style="word-wrap: break-word;">This is the article body to summarize.</td></tr>
<tr><td style="word-wrap: break-word;">input_2</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional external text to inject into the prompt via {{input_2}}.</td><td style="word-wrap: break-word;">Additional context or constraints.</td></tr>
<tr><td style="word-wrap: break-word;">input_3</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional external text to inject into the prompt via {{input_3}}.</td><td style="word-wrap: break-word;">User preferences or style guide.</td></tr>
<tr><td style="word-wrap: break-word;">input_4</td><td>False</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Optional external text to inject into the prompt via {{input_4}}.</td><td style="word-wrap: break-word;">Reference snippets or notes.</td></tr>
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
<tr><td style="word-wrap: break-word;">Output</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">The generated text response returned by the selected Groq model.</td><td style="word-wrap: break-word;">Here is a concise summary of the provided text...</td></tr>
</tbody>
</table>
</div>

## Important Notes
- Model choices are specific to the Groq provider and are fetched dynamically; if fetching fails, a predefined fallback list is used.
- To use optional inputs in your prompt, include placeholders like {{input_1}} in the prompt text; otherwise the values are ignored.
- Temperature and max_tokens directly affect creativity and length—set them to match your use case.
- Default request timeout is 90 seconds; very large prompts or long generations may require adjusting service-side limits.

## Troubleshooting
- Model not found error: Ensure you select a model from the provided list. If the list seems empty, try again later or use a known fallback model.
- Placeholders not replaced: Verify your prompt contains {{input_1}}–{{input_4}} exactly and that the corresponding inputs are connected or filled.
- Empty or truncated responses: Increase max_tokens if the output is cut off, or reduce prompt length.
- Slow or timeout issues: Complex prompts or large outputs may approach the timeout; simplify the request or check service availability.
- Service error from LLM backend: Verify your credentials and provider availability, and try a different model if the selected one is temporarily unavailable.

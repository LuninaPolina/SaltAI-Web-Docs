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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| STRING (select) | The Anthropic Claude model to use. The list is fetched from the LLM service; if unavailable, a fallback list is shown. | claude-3-5-sonnet-20241022 |
| system_prompt| True| STRING | High-level instructions that guide the model’s behavior, style, and constraints. Leave empty to skip. | You are a helpful, concise assistant. Prefer bullet points when listing items. |
| prompt| True| DYNAMIC_STRING | The main user prompt. Supports placeholders for optional inputs using {{input_1}} ... {{input_4}}. | Summarize the following context: {{input_1}}. Focus on key takeaways and risks. |
| temperature| True| FLOAT | Controls randomness/creativity. 0 = deterministic, 1 = very creative. | 0.5 |
| max_tokens| True| INT | Maximum length of the response in tokens. | 1024 |
| input_1| False| STRING | Optional context to inject into the prompt via {{input_1}}. | Quarterly sales report text... |
| input_2| False| STRING | Optional context to inject into the prompt via {{input_2}}. | Customer feedback notes... |
| input_3| False| STRING | Optional context to inject into the prompt via {{input_3}}. | Competitor analysis... |
| input_4| False| STRING | Optional context to inject into the prompt via {{input_4}}. | Product specs and constraints... |
| salt_user_id| True| HIDDEN | Internal user identifier. Automatically provided by the system. | SALTAI_USER_ID |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | The text response returned by the selected Anthropic Claude model. | Here are the key takeaways from the report... |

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

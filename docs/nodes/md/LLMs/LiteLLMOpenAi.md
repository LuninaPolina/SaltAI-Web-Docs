# OpenAI LLM

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Calls the configured LiteLLM service to run an OpenAI chat/completions model. It builds a system message and a user prompt (with optional variable placeholders) and returns the model’s text output. The node auto-fetches available OpenAI models from the service; if unavailable, it falls back to a built-in model list.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/LLMs/LiteLLMOpenAi.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node whenever you need OpenAI-powered text generation, analysis, summarization, or instruction following within a workflow. Select a model, set a system prompt for tone/format, write a user prompt (optionally referencing inputs via placeholders), and connect any upstream text inputs to enrich context. Typical usage includes content creation, summarization, Q&A, and structured response generation.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| CHOICE | OpenAI model to use. Populated dynamically from the LiteLLM service; falls back to a built-in list if the service cannot be queried. | gpt-4o |
| system_prompt| True| STRING | Rules, tone, and style for the assistant. Leave empty to omit a system message. | You are a helpful assistant. Answer concisely in bullet points. |
| prompt| True| DYNAMIC_STRING | The main user request. You can reference optional inputs using placeholders like {{input_1}} ... {{input_4}} which will be replaced with their values. | Summarize the following context:
{{input_1}}
Then list three key takeaways. |
| temperature| True| FLOAT | Controls randomness/creativity of responses. Higher values produce more diverse outputs. | 0.5 |
| max_tokens| True| INT | Maximum number of tokens in the response. Use lower values for short replies, higher for longer outputs. | 1024 |
| salt_user_id| True| HIDDEN | Internal user identifier used by the service. Automatically provided by the platform. | SALTAI_USER_ID |
| input_1| False| STRING | Optional context string to inject into the prompt via {{input_1}}. | Customer support chat transcript |
| input_2| False| STRING | Optional context string to inject into the prompt via {{input_2}}. | Knowledge base article text |
| input_3| False| STRING | Optional context string to inject into the prompt via {{input_3}}. | Product specifications |
| input_4| False| STRING | Optional context string to inject into the prompt via {{input_4}}. | Previous model response or notes |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | The text message returned by the selected OpenAI model. | Here are the key takeaways:
- Point 1
- Point 2
- Point 3 |

## Important Notes
- This node relies on the platform’s LiteLLM service configuration and OpenAI credentials; no API keys are entered in the node.
- Model options are fetched from the service and cached per provider. If the service cannot be reached, a fallback model list is used.
- You can reference optional inputs within the prompt using {{input_1}} to {{input_4}}. These placeholders are replaced with the provided input values before sending.
- Temperature and max_tokens are forwarded to the underlying service as additional parameters.
- Long-running requests are supported; however, extremely long responses may still be constrained by service timeouts.
- Your workspace or plan may enforce limits on the number of LLM nodes per workflow.

## Troubleshooting
- Model ID not found: Pick a model from the dropdown (after the list loads) or try again later. The list may be loading from the service. If unavailable, use one of the fallback model names.
- Empty or unexpected output: Lower temperature for deterministic outputs, increase max_tokens for longer responses, or ensure your prompt is well-structured and includes necessary context via inputs.
- Service timeout or failure: Check network connectivity and that the LiteLLM service is reachable. Try reducing max_tokens or simplifying the prompt.
- Placeholders not replaced: Ensure you used the correct format (e.g., {{input_1}}) and that the corresponding optional input fields are connected or populated.
- Plan limit reached: If you see a limit-related error, reduce the number of LLM nodes used or upgrade your plan.

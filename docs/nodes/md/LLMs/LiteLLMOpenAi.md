# OpenAI LLM

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Runs a text generation request against OpenAI models via the LiteLLM service. It builds a messages array from a system prompt and a user prompt, supports dynamic placeholders from up to four optional inputs, and forwards tuning parameters to the backend. If live model listing is unavailable, it falls back to a predefined set of OpenAI model names.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/LLMs/LiteLLMOpenAi.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need to generate or transform text with OpenAI models. Provide a system prompt to guide style and behavior, compose a user prompt, and optionally inject external context via input_1–input_4 using {{input_1}} style placeholders. Select the desired model and adjust temperature and max_tokens to control creativity and response length. Place this node where you need an LLM response that can be consumed by downstream nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| STRING (select from available OpenAI models) | The OpenAI model to use. The list is fetched from the LLM service; if unavailable, a fallback set is provided (e.g., gpt-4o, gpt-4.1, o3, etc.). | gpt-4o |
| system_prompt| True| STRING | High-level instructions that set rules, tone, and format for the assistant. If left non-empty, it is sent as a system message. | You are a helpful assistant. Answer concisely and use bullet points when listing items. |
| prompt| True| DYNAMIC_STRING | The main user prompt. Supports placeholders for optional inputs using {{input_1}} to {{input_4}}. | Summarize the following content: {{input_1}} |
| temperature| True| FLOAT | Controls randomness/creativity of the response (0 to 1). Higher values produce more diverse outputs. | 0.5 |
| max_tokens| True| INT | Maximum number of tokens to generate. Larger values allow longer responses. | 1024 |
| salt_user_id| True| HIDDEN | Injected automatically by the system for user identification. | SALTAI_USER_ID |
| input_1| False| STRING | Optional context to merge into the prompt via {{input_1}}. | A long article about climate change policy. |
| input_2| False| STRING | Optional context to merge into the prompt via {{input_2}}. | User’s previous question. |
| input_3| False| STRING | Optional context to merge into the prompt via {{input_3}}. | A dataset excerpt in CSV format. |
| input_4| False| STRING | Optional context to merge into the prompt via {{input_4}}. | A product specification sheet. |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | The generated text returned by the selected OpenAI model. | Here’s a concise summary of the provided article... |

## Important Notes
- **Model selection**: The node fetches available models from the LLM service. If that call fails, it uses a built-in fallback list (e.g., gpt-4o, gpt-4.1, gpt-3.5-turbo, o3, etc.).
- **Dynamic placeholders**: Use {{input_1}} through {{input_4}} inside the prompt to inject optional inputs. Missing or empty inputs are simply replaced with empty strings.
- **Parameter forwarding**: temperature and max_tokens are forwarded to the backend as additional parameters. The backend applies them per model capabilities.
- **System prompt behavior**: If the system prompt is non-empty, it is included as a system role message; otherwise only the user message is sent.
- **Timeout behavior**: The node maintains a heartbeat while waiting on the LLM service, which can take time for large models or long outputs.
- **Usage limits**: This node counts toward LLM node usage limits in workflows that enforce per-type limits.

## Troubleshooting
- **No models listed or selection fails**: If the model dropdown appears limited, the live model list may be unreachable. Use an available fallback model or check connectivity to the LLM service.
- **Model ID not found**: If you see an error like 'Model ID not found for model', re-select a model from the list to ensure it matches the current available/fallback set.
- **Empty or unexpected output**: Verify your prompt and that placeholders (e.g., {{input_1}}) have the expected content. Lower temperature for more deterministic outputs.
- **Long wait times**: Large models and long responses can be slow. Reduce max_tokens or choose a lighter model (e.g., gpt-4o-mini) to speed up responses.
- **Backend error returned**: Review the error message for status code and details. Common causes include service unavailability, invalid credentials, or exceeding model limits.

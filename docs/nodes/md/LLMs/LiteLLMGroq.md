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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| List of available model names for Groq | The Groq model to use. The list is retrieved dynamically; if not available, a fallback list is used. | llama-3.1-8b-instant |
| system_prompt| True| STRING | Guidelines for how the AI should respond (style, tone, rules). If empty, no system role message is sent. | You are a concise assistant. Answer directly and clearly. |
| prompt| True| DYNAMIC_STRING | The main user prompt. You can reference optional inputs using placeholders like {{input_1}}–{{input_4}}. | Summarize the following text: {{input_1}} |
| temperature| True| FLOAT | Controls randomness/creativity of responses. 0 = deterministic, 1 = most creative. | 0.5 |
| max_tokens| True| INT | Maximum number of tokens to generate for the response. | 1024 |
| salt_user_id| True| HIDDEN | Hidden context field for user identification in the service. | SALTAI_USER_ID |
| input_1| False| STRING | Optional external text to inject into the prompt via {{input_1}}. | This is the article body to summarize. |
| input_2| False| STRING | Optional external text to inject into the prompt via {{input_2}}. | Additional context or constraints. |
| input_3| False| STRING | Optional external text to inject into the prompt via {{input_3}}. | User preferences or style guide. |
| input_4| False| STRING | Optional external text to inject into the prompt via {{input_4}}. | Reference snippets or notes. |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | The generated text response returned by the selected Groq model. | Here is a concise summary of the provided text... |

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

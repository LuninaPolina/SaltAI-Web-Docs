# DeepSeek LLM

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Queries DeepSeek large language models through the LiteLLM service. It constructs a chat-style request using a system prompt and a user prompt (with optional dynamic inputs) and returns the model’s text response. The node auto-lists available DeepSeek models when possible and falls back to known model IDs if listing is unavailable.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/LLMs/LiteLLMDeepSeek.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need DeepSeek models (e.g., deepseek-coder, deepseek-reasoner) for text generation, coding assistance, or reasoning tasks within a workflow. Select a model, provide a system prompt to set behavior, then write the user prompt and optionally inject external context via input_1–input_4. Chain it after data retrieval or preprocessing nodes to enrich prompts and feed its string output into downstream processing or display nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| Selection from available DeepSeek models | Choose which DeepSeek model to call. The list is fetched from the service; if unavailable, fallback models are provided. | deepseek-coder |
| system_prompt| True| STRING | High-level instructions that guide the model’s behavior, tone, and format. | You are a concise assistant. Use bullet points where appropriate. |
| prompt| True| DYNAMIC_STRING | The main user message. Supports variable placeholders like {{input_1}}–{{input_4}} to inject optional inputs. | Summarize the following notes: {{input_1}} |
| temperature| True| FLOAT | Controls creativity vs. determinism. Lower values are more focused; higher values are more diverse. | 0.5 |
| max_tokens| True| INT | Maximum length of the model’s response (approximate token count). | 1024 |
| salt_user_id| True| HIDDEN | System-provided user identifier for service routing/usage tracking. | SALTAI_USER_ID |
| input_1| False| STRING | Optional contextual text injected into the prompt via {{input_1}}. | Project meeting notes from 2025-10-10 |
| input_2| False| STRING | Optional contextual text injected via {{input_2}}. | Customer feedback: ... |
| input_3| False| STRING | Optional contextual text injected via {{input_3}}. | Specification document content |
| input_4| False| STRING | Optional contextual text injected via {{input_4}}. | Example input/output pairs |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | The DeepSeek model’s generated text response. | Here’s a concise summary of your notes... |

## Important Notes
- Model options are fetched from the service; if that fails, fallback models like deepseek-coder and deepseek-reasoner are shown.
- The prompt supports variable placeholders: use {{input_1}}–{{input_4}} to merge optional inputs into the final message.
- Temperature range is 0–1; max_tokens range is 0–4096.
- If the selected model name is not recognized, the node will error. Choose from the provided dropdown options.
- Default behavior targets a single-turn chat completion (system + user messages) and returns a single string response.

## Troubleshooting
- Model not found error: Re-select a model from the dropdown. If the list seems outdated, try reopening the node or using a fallback model.
- Empty or low-quality output: Lower temperature for focused results, or provide a clearer system prompt and more context via inputs.
- Response too long or cut off: Increase max_tokens (within limits) or ask for a shorter answer.
- Slow or timeout behavior: Reduce max_tokens or simplify the prompt/context. If possible, try a lighter model.
- Unexpected placeholders in output: Ensure you used {{input_1}}–{{input_4}} exactly and that the corresponding inputs are filled.

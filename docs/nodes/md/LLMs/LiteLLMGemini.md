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
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| model| True| CHOICE | Select a Gemini model. The list is fetched from the LiteLLM service when available; otherwise a fallback list is used. | gemini-2.5-flash |
| system_prompt| True| STRING | Sets behavior, tone, and formatting rules for the assistant. If empty, only the user prompt is sent. | You are a concise assistant. Prefer bullet points when listing items. |
| prompt| True| DYNAMIC_STRING | User prompt to send to the model. Can include placeholders like {{input_1}} to {{input_4}} that will be replaced with the corresponding inputs. | Summarize the following notes:
{{input_1}}
Focus on deadlines and owners. |
| temperature| True| FLOAT | Controls randomness/creativity of the response. Higher values produce more varied outputs. | 0.5 |
| max_tokens| True| INT | Maximum length of the generated response in tokens. | 1024 |
| salt_user_id| True| HIDDEN | Internal user identifier passed through the request. | SALTAI_USER_ID |
| input_1| False| STRING | Optional dynamic context referenced in the prompt via {{input_1}}. | Project Alpha notes: kickoff on Nov 3, owner: Dana |
| input_2| False| STRING | Optional dynamic context referenced in the prompt via {{input_2}}. | Priority tasks: finalize brief, confirm budget |
| input_3| False| STRING | Optional dynamic context referenced in the prompt via {{input_3}}. | Stakeholders: Ops, Marketing |
| input_4| False| STRING | Optional dynamic context referenced in the prompt via {{input_4}}. | Risks: supplier delay, scope creep |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| Output| STRING | The model’s generated text response. | Here is a concise summary with key deadlines and owners... |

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

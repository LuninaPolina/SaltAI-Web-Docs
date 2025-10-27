# File

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Reads a user-uploaded file from the workflow’s input directory and provides both the absolute file path and, when appropriate, the file’s UTF-8 text contents. Binary and non-text formats are blocked from text extraction to avoid unreadable output.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/SaltFileInput.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the start of a workflow when you need to work with a file uploaded to the project. Downstream nodes can consume the file path (e.g., for image/audio processors) or the extracted text (e.g., for parsing, summarization, or LLM prompts).

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| file| True| STRING | The selected filename from the workflow’s input directory. Supports direct upload via the UI and selection from the list of available files. | notes.txt |
| unique_id| False| STRING | Hidden field managed by the system for logging and traceability. Not user-configurable. | UNIQUE_ID |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| file_path| STRING | Absolute path to the selected file for use by other nodes. | /workspace/ComfyUI/input/notes.txt |
| text_contents| STRING | The UTF-8 decoded contents of the file. For blocked or non-text file types, this may be empty or not human-readable. | Meeting notes for Q4... |

## Important Notes
- This node only attempts UTF-8 text extraction for files not in the blocklist of common binary formats (images, office docs, archives, etc.).
- If the file is binary or otherwise blocked, text_contents will likely be empty.
- If decoding fails (e.g., non-UTF-8 encoding), the node logs an error and returns an empty text_contents; it does not raise an exception.
- Display name in the UI is "File"; internal class name is SaltFileInput.
- Category: SALT/IO.

## Troubleshooting
- Selected file not found: Ensure the file was uploaded to the workflow’s input directory and still exists. The node validates the path and reports invalid selections.
- Empty text_contents: Verify the file is a text file and not a blocked or binary format. Convert to UTF-8 text if necessary.
- Unreadable characters in text_contents: The file may not be UTF-8 encoded. Re-save the file as UTF-8 and re-upload.
- Downstream node cannot open file_path: Confirm the downstream node expects a path and has access permissions to the same input directory.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../images/assets/Inputs/SaltFileInput/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

| Name | Description | URL |
|---------------|-------------|----------------|
| File input workflow | This is a test workflow that loads a file | [Try it in Salt!](https://www.google.com) |
| File input workflow 2 | This is a test workflow that loads a file | [Try it in Salt!](https://www.google.com) |


# File

<table><tr><td style='vertical-align:top; width:60%; padding-right:16px;'>Reads a user-selected file from the workflow’s input directory and outputs both its absolute path and, when appropriate, its UTF-8 decoded text contents. For non-text or blocked file types (images, PDFs, office docs, archives, etc.), the text output is intentionally left empty.</td><td style='vertical-align:top; width:40%; text-align:right;'><img src='../../images/previews/Inputs/SaltFileInput.png' alt='Preview' style='max-width:100%; height:auto;'/></td></tr></table>

## Usage

Use this node at the start of workflows that need to consume files uploaded to the project/workflow input directory. Chain the file_path output to downstream nodes that operate on files (e.g., parsers, converters), and use text_contents directly for plain-text processing when applicable.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| file| True| combo (file selector with upload) | Select a file from the workflow’s input directory. Supports choosing from uploaded files and uploading a new file via the UI. | notes.txt |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| file_path| STRING | Absolute annotated path to the selected file for use by other nodes. | /path/to/comfyui/input/notes.txt |
| text_contents| STRING | UTF-8 decoded contents of the file when not a blocked/binary type; otherwise an empty string. | Meeting notes for Q3... |

## Important Notes
- This node lists files from the ComfyUI input directory; ensure your file is uploaded there.
- Text extraction is skipped for blocked file types: .png, .jpg, .jpeg, .gif, .webp, .heic, .heif, .hevc, .avif, .tiff, .bmp, .ico, .svg, .pdf, .doc, .docx, .xls, .xlsx, .ppt, .pptx, .zip, .gzip, .7z.
- Text decoding assumes UTF-8. Files with other encodings may fail to decode and will result in an empty text output (with an error logged).
- For binary or unsupported formats, expect text_contents to be empty; use file_path with appropriate downstream processors.
- A hidden unique_id is present for logging; it does not require user input.

## Troubleshooting
- Selected file not appearing: Verify the file is uploaded to the workflow’s input directory and refresh the node/file list.
- Invalid file path error: The file may have been moved or deleted after selection. Re-upload or reselect the file.
- Empty text_contents for a text file: Ensure the file is UTF-8 encoded and not on the blocked list. Re-save the file in UTF-8 or use a converter node.
- Garbled characters in text_contents: The file encoding may not be UTF-8. Convert the file to UTF-8 and try again.
- Downstream nodes failing on file_path: Confirm the path is accessible and the file still exists at the annotated location.

## Example Pipelines
![Example](../../images/assets/Inputs/SaltFileInput/Example.png)

| Name | Description | URL |
|---------------|-------------|----------------|
| File input workflow | This is a test workflow that loads a file | [Try it in Salt!](https://www.google.com) |
| File input workflow 2 | This is a test workflow that loads a file | [Try it in Salt!](https://www.google.com) |


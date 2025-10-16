import json
import shutil
import sys
from pathlib import Path
from typing import Dict, Any
from google.cloud import storage


def build_markdown_doc(doc_json: Dict[str, Any], preview_png: str | None, examples_json: Dict[str, Any] | None) -> str:
    """
    Build markdown documentation for a given node from auto generated json, preview png, and example workflows.
    """
    # Title and description
    md = f"# {doc_json['name']}\n\n"
    md += f"{doc_json['description']}\n\n"
    
    # Image
    if preview_png is not None:
        md += f"![Preview]({preview_png})\n\n"
    
    # Usage
    md += f"## Usage\n\n{doc_json['usage']}\n\n"
    md += "## Inputs\n"

    # Inputs table
    if len(doc_json["inputs"]) > 0:
        md += "| Field     | Required  | Type | Description | Example |\n"
        md += "|-----------|-----------|------|-------------|---------|\n"
        for inp in doc_json["inputs"]:
            field = inp["field"]
            required = "True" if inp["required"].lower() == "true" else "False"
            type_val = inp["type"]
            description = inp["description"]
            example = inp.get("example", "")
            md += f"| {field}| {required}| {type_val} | {description} | {example} |\n"
        md += "\n"
    else:
        md += "No inputs\n"

    md += "## Outputs\n"
    # Outputs table
    if len(doc_json["outputs"]) > 0:
        md += "| Field      | Type | Description | Example |\n"
        md += "|------------|------|-------------|---------|\n"
        for output in doc_json["outputs"]:
            field = output["field"]
            type_val = output["type"]
            description = output["description"]
            example = output.get("example", "")
            md += f"| {field}| {type_val} | {description} | {example} |\n"
        md += "\n"
    else:
        md += "No outputs\n"

    # Important Notes
    if len(doc_json["important_notes"]) > 0:
        md += "## Important Notes\n"
        for note in doc_json["important_notes"]:
            md += f"- {note}\n"
        md += "\n"

    # Troubleshooting
    if len(doc_json["troubleshooting"]) > 0:
        md += "## Troubleshooting\n"
        for item in doc_json["troubleshooting"]:
            md += f"- {item}\n"
    
    # Example workflows
    if examples_json is not None:
        md += "## Example Workflows\n"
        for example in examples_json:
            md += f"- [{example['name']}]({example['url']})\n"
        md += "\n"

    return md


def download_blob_as_json(bucket, blob_path: str) -> Dict[str, Any] | None:
    """Download a blob from GCS and parse as JSON. Returns None if blob doesn't exist."""
    try:
        blob = bucket.blob(blob_path)
        if not blob.exists():
            return None
        content = blob.download_as_text()
        return json.loads(content)
    except Exception as e:
        print(f"Warning: Failed to download {blob_path}: {e}")
        return None


def download_blob_as_bytes(bucket, blob_path: str) -> bytes | None:
    """Download a blob from GCS as bytes. Returns None if blob doesn't exist."""
    try:
        blob = bucket.blob(blob_path)
        if not blob.exists():
            return None
        return blob.download_as_bytes()
    except Exception as e:
        print(f"Warning: Failed to download {blob_path}: {e}")
        return None


def process_assets(bucket_name: str, prefix: str, output_dir: Path) -> None:
    """
    Process documentation assets from GCS bucket.
    This fully replaces the content of the folder specified by the output_dir in the repo.
    """
    # Initialize GCS client
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)

    # Download access control config
    nodes_config_path = f"{prefix}/configs/access_control_rules.json"
    config_data = download_blob_as_json(bucket, nodes_config_path)
    if not config_data or "nodes" not in config_data:
        error = f"Error: Could not load access control rules from {nodes_config_path}"
        raise Exception(error)
    nodes_config = config_data["nodes"]

    # Clean and recreate output directories
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # List all blobs in auto_generated_docs/
    docs_prefix = f"{prefix}/auto_generated_docs/"
    blobs = list(bucket.list_blobs(prefix=docs_prefix))
    json_blobs = [b for b in blobs if b.name.endswith('.json')]
    print(f"Found total {len(json_blobs)} documentation JSON files")

    nodes_processed = 0

    for blob in json_blobs:
        # Extract node_path and node_name from blob name
        relative_path = blob.name[len(docs_prefix):]
        if not relative_path or relative_path.endswith('/'):
            continue
        path_parts = relative_path.split('/')
        node_name = path_parts[-1].replace('.json', '')
        node_path = '/'.join(path_parts[:-1])

        # Check if node should be shown in library
        if node_name not in nodes_config or not nodes_config[node_name].get("show_in_library", False) or not nodes_config[node_name].get("active", False):
            continue

        # Download doc JSON
        doc_json = download_blob_as_json(bucket, blob.name)
        if not doc_json:
            continue

        # Download preview PNG (optional)
        preview_png_path = f"{prefix}/nodes_previews/{node_path}/{node_name}.png"
        preview_png_bytes = download_blob_as_bytes(bucket, preview_png_path)

        preview_png_relative = None
        if preview_png_bytes:
            # Save PNG to images directory
            images_output_path = output_dir / "images" / node_path
            images_output_path.mkdir(parents=True, exist_ok=True)

            png_file = images_output_path / f"{node_name}.png"
            png_file.write_bytes(preview_png_bytes)

            # Create relative path for markdown
            preview_png_relative = f"../../images/{node_path}/{node_name}.png"

        # Download examples JSON (optional)
        examples_path = f"{prefix}/example_workflows/{node_path}/{node_name}.json"
        examples_json = download_blob_as_json(bucket, examples_path)

        # Build markdown documentation
        markdown_content = build_markdown_doc(doc_json, preview_png_relative, examples_json)

        # Write markdown file
        output_file = output_dir / "md" / node_path / f"{node_name}.md"
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(markdown_content, encoding='utf-8')
        nodes_processed += 1

    print(f"\n{'='*60}")
    print(f"✅ Documentation build complete!")
    print(f"   Total nodes processed: {nodes_processed}")
    print(f"   Output directory: {output_dir}")
    print(f"{'='*60}")


def main():
    """Main entry point for the documentation builder."""
    if len(sys.argv) != 4:
        print("Usage: python scripts/build_docs.py <bucket_name> <prefix> <output_dir>")
        print("\nArguments:")
        print("  bucket_name - GCS bucket name")
        print("  prefix      - GCS bucket prefix")
        print("  output_dir  - Directory where markdown files will be written")
        sys.exit(1)

    bucket_name = sys.argv[1]
    prefix = sys.argv[2]
    output_dir = Path(sys.argv[3])

    print(f"{'='*60}")
    print(f"Starting documentation build...")
    print(f"Bucket: {bucket_name}")
    print(f"Prefix: {prefix}")
    print(f"Output directory: {output_dir}")
    print(f"{'='*60}\n")

    try:
        process_assets(bucket_name, prefix, output_dir)
    except Exception as e:
        print(f"\n❌ Error during documentation build: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

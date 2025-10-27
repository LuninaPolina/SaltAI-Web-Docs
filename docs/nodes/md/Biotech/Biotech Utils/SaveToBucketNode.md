# SaveToBucketNode

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Collects any number of connected node outputs, organizes them into a structured folder layout, and saves them to a cloud bucket location. Each run is grouped under a unique workflow execution identifier, and a downloadable URL to a zip archive representing the saved content is produced.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Biotech Utils/SaveToBucketNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the end of a workflow to persist generated artifacts (strings, JSON-like content, structured biotech outputs) into a bucket folder for sharing or later retrieval. Connect one or more upstream outputs to results_1, results_2, ... and set the target folder_path in the bucket. The node organizes files by source node and metadata, merges multiple runs into the same folder structure with unique run subfolders, and returns a URL you can connect to an Output node to click and download.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| results_1| True| WILDCARD | First result to save. Connect any output (text, JSON-like strings, or biotech-typed outputs with metadata). Connecting this input reveals results_2. | Any connected node output |
| results_2..results_101| False| WILDCARD | Additional results to save. Each becomes available after the previous one is connected. | Additional connected node outputs |
| folder_path| True| STRING | Path to the destination folder in the GCP bucket. Existing contents are preserved; new results are merged under a unique subfolder per run. Supports nested paths using Linux-style separators. | biotech/experiments/run_outputs |
| workflow_execution_id| True| HIDDEN | Automatically provided workflow execution ID. Used to produce a unique subfolder for each run to avoid collisions. | SALTAI_WORKFLOW_EXECUTION_ID |
| id| False| HIDDEN | Internal unique node ID injected by the system. | UNIQUE_NODE_ID |
| prompt| False| HIDDEN | Internal workflow prompt structure injected by the system. | PROMPT |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| url| STRING | Downloadable URL for the zip archive representing the persisted folder content in the bucket. Connect to an Output node to click and download. | https://storage.googleapis.com/<bucket>/<folder_path>/<workflow_run_id>/archive.zip |

## Important Notes
- Note: The destination folder may already contain results from other runs; this node merges new results and distinguishes runs using workflow_execution_id and node order.
- Note: For inputs carrying Salt biotech metadata, original folder and file names are preserved, and seeds/configs are aggregated into seeds.json and configs.json at the top level.
- Note: Supports up to 101 result inputs. Each subsequent results_i becomes available after connecting the previous one.
- Note: Use Linux-style paths for folder_path (e.g., projectA/experiment1).
- Note: Connect the url output to an Output node to enable clicking and downloading from the UI.
- Note: Special biotech types (e.g., PDB, A3M) are saved with appropriate file naming; batches may be expanded into subfolders.

## Troubleshooting
- If no URL is returned: Ensure at least results_1 is connected and that the workflow executes this node (it has output-node priority).
- If you see permission errors or upload failures: Verify that the GCP bucket, credentials, and access permissions are correctly configured for the environment.
- If files overwrite unexpectedly: The node auto-uniquifies file names within folders; verify metadata and IDs for distinct inputs to avoid name clashes.
- If folder_path is rejected or creates unexpected structure: Use Linux-style separators and avoid leading/trailing slashes; e.g., experiments/set1, not /experiments//set1/.
- If large runs timeout or produce partial outputs: Reduce the number of inputs per run, split runs into smaller batches, or confirm backend limits.
- If biotech batches (PDB/A3M) look flattened or mis-named: Ensure upstream nodes provide proper metadata so subfolder and file names can be preserved.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Biotech Utils/SaveToBucketNode/Directory structure.png" alt="Directory structure" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Biotech Utils/SaveToBucketNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Biotech Utils/SaveToBucketNode/Merged table.png" alt="Merged table" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>


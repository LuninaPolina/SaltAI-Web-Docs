# Evaluate Prot Param

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Evaluates protein physicochemical parameters for one or more input structures and returns a CSV table of results. You can specify a list of pH values to compute charge-related metrics across conditions. Supports MOCK (predefined sample), PROD (service-backed), and TEST (quick, minimal) modes.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Functional Prediction/EvaluateProtParamNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node after loading or generating PDB structures to assess sequence/structure-related parameters across specified pH conditions. Typical workflow: feed PDBs from folding or loading nodes, provide a comma-separated list of pH values, and run in PROD for real evaluation. Use TEST during pipeline development for faster turnarounds or MOCK to preview output format.

## Inputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 15%;">
<col style="width: 10%;">
<col style="width: 15%;">
<col style="width: 30%;">
<col style="width: 30%;">
</colgroup>
<thead><tr><th>Field</th><th>Required</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">pdb</td><td>True</td><td style="word-wrap: break-word;">PDB</td><td style="word-wrap: break-word;">Dictionary-like collection of PDB structures to evaluate. Usually produced by nodes such as Load PDB or folding/generation nodes.</td><td style="word-wrap: break-word;">A set of named PDB entries, e.g., {"design_1": "...PDB text...", "design_2": "...PDB text..."} from an upstream node output.</td></tr>
<tr><td style="word-wrap: break-word;">pH_list</td><td>True</td><td style="word-wrap: break-word;">STRING</td><td style="word-wrap: break-word;">Comma-separated list of pH values (floats) at which to compute charge-related properties.</td><td style="word-wrap: break-word;">7, 7.4, 5.5</td></tr>
<tr><td style="word-wrap: break-word;">mode</td><td>True</td><td style="word-wrap: break-word;">["MOCK", "PROD", "TEST"]</td><td style="word-wrap: break-word;">Execution mode. MOCK returns predefined example data. PROD runs the full evaluation service. TEST runs a minimal, faster version (limits inputs and pH list).</td><td style="word-wrap: break-word;">PROD</td></tr>
</tbody>
</table>
</div>

## Outputs

<div style="overflow-x: auto;">
<table style="table-layout: fixed; width: 100%;">
<colgroup>
<col style="width: 20%;">
<col style="width: 20%;">
<col style="width: 35%;">
<col style="width: 25%;">
</colgroup>
<thead><tr><th>Field</th><th>Type</th><th>Description</th><th>Example</th></tr></thead>
<tbody>
<tr><td style="word-wrap: break-word;">score.csv</td><td style="word-wrap: break-word;">CSV</td><td style="word-wrap: break-word;">CSV table with per-structure physicochemical/sequence parameter scores, potentially across specified pH values.</td><td style="word-wrap: break-word;">CSV text with headers and one or more rows per input structure summarizing parameters across pH (e.g., identifiers and property values).</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **Mode behavior**: MOCK returns sample data for all provided PDB names; PROD evaluates using the service; TEST limits evaluation to the first structure and uses only pH 7 for speed.
- **pH input format**: pH_list must be a comma-separated list of floats (e.g., 6.5,7,7.4). Whitespace is allowed.
- **Scaling**: Runtime scales with the number of input structures; timeouts are proportional to the number of PDBs.
- **Input size**: Large numbers of structures or many pH values increase processing time.
- **Output**: The CSV contains a header row and per-structure rows of parameters; exact columns depend on the underlying evaluation service.

## Troubleshooting
- **Invalid pH values**: If parsing fails, ensure pH_list contains only numeric values separated by commas (e.g., 6, 7.5).
- **Empty or missing pH_list**: Provide at least one pH value; in TEST mode the node forces pH 7.
- **Too many inputs cause timeouts**: Reduce the number of structures, switch to TEST to validate the pipeline, or increase any external timeout settings if configurable upstream.
- **Unexpected MOCK output names**: MOCK mode mirrors your input PDB names but uses sample data; verify names match your inputs.
- **No rows in output**: Ensure at least one PDB structure is provided and that mode is not filtering all inputs (TEST keeps only the first structure).

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../../images/assets/Biotech/Functional Prediction/EvaluateProtParamNode/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>


# Draw Mask

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Creates a grayscale mask from an interactive canvas input. The node decodes a base64-encoded canvas image, resizes it to the specified width and height, and outputs a single-channel mask normalized to 0–1. If the canvas is blank, it returns a zero mask with the requested dimensions.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/DrawMask.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you need a hand-drawn mask for tasks like inpainting, compositing, or any workflow step that consumes a MASK input. Configure the canvas size (width/height) to match your target processing resolution; draw in the UI; the node outputs a MASK tensor ready for downstream nodes.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| canvas| True| CANVAS | Base64 data URL from the drawing canvas (grayscale). Typically provided by the UI after drawing. | data:image/png;base64,iVBORw0KGgoAAA...== |
| width| True| INT | Output mask width in pixels. Also updates the canvas aspect in the UI. | 512 |
| height| True| INT | Output mask height in pixels. Also updates the canvas aspect in the UI. | 512 |
| brush_size| True| INT | Brush size used in the UI for drawing. This parameter affects the drawing experience but does not alter processing of the already-drawn canvas. | 10 |
| brush_color| True| INT | Brush intensity (0–255) used in the UI for drawing grayscale. 0 is black (0.0 mask), 255 is white (1.0 mask). | 255 |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| mask| MASK | Single-channel grayscale mask tensor normalized to 0–1, shaped [1, H, W] per the specified width and height. | A 1×512×512 mask with values in the range 0.0–1.0 |

## Important Notes
- The node expects the canvas as a base64 data URL string; ensure the value includes a comma and valid base64 content after it.
- If the canvas is completely blank (all pixels zero), the node outputs a zero mask with the requested width and height.
- The output is always resized to the specified width and height using high-quality resampling.
- Brush size and brush color configure the UI drawing behavior but do not modify the mask after it is drawn.
- Output values are normalized to 0–1 (not 0–255).
- Maximum width/height is 2048; minimum is 32.

## Troubleshooting
- Mask is all black: Ensure you actually drew on the canvas and that brush_color > 0.
- Output size is not as expected: Verify width and height inputs; the node resizes the canvas to these exact dimensions.
- Downstream node rejects mask shape: Confirm that downstream nodes expect a MASK shaped [1, H, W] and that your width/height match their requirements.
- Decoding error or empty output: Ensure the canvas string is a valid data URL (e.g., starts with 'data:image/png;base64,' followed by base64 data).
- Mask appears inverted in results: Adjust brush_color when drawing or invert later using a mask invert/filter node.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../images/assets/Inputs/DrawMask/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>


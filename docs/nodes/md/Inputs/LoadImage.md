# LoadImage

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Loads an image file from your workspace’s input directory and outputs the image along with an optional mask. If the source has multiple frames (e.g., an animated format) and all frames share the same size, it produces a batch of images and corresponding masks.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/LoadImage.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the start of a workflow to bring a reference image, source image for edits, or frames from an animated image into the pipeline. Select a file from the input list (you can also upload one), and connect the IMAGE output to downstream image-processing nodes. The MASK output is useful if your image has transparency and you intend to use it for compositing or inpainting.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| image| True| file selector (image_upload enabled) | Selects an image file from the input directory. Supports common image formats; multi-frame images are handled when all frames are the same size. | example.png |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| IMAGE| IMAGE | The loaded image. For multi-frame sources with consistent dimensions, this will be a batch of frames; otherwise a single image. | Single image or a batch of frames ready for processing |
| MASK| MASK | A mask derived from the image’s alpha channel when present (inverted: transparent areas become masked). If no alpha exists, an empty mask is provided. | Mask aligned with the image batch; empty mask if no transparency |

## Important Notes
- If the image contains multiple frames, they are batched only when all frames have identical width and height. Frames with different sizes are skipped.
- The mask is generated from the alpha channel when available and is inverted (transparent areas are treated as masked).
- If no alpha channel is present, an empty mask is output.
- Some multi-picture formats (e.g., MPO) are not batched and will output only a single image.
- EXIF orientation is automatically corrected so the image loads with the expected orientation.

## Troubleshooting
- Selected file does not appear in the list: Ensure the image is placed in the designated input directory or use the upload option.
- Mask looks inverted: This node intentionally inverts alpha to create the mask (transparent = masked). If you need the opposite, add a mask-invert step later.
- Only one frame outputs from a multi-frame image: Verify all frames share identical dimensions; mismatched frames are skipped, and certain formats (like MPO) are not batched.
- Image loads rotated unexpectedly in other tools: This node fixes EXIF orientation on load; downstream results reflect the corrected orientation.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../images/assets/Inputs/LoadImage/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>


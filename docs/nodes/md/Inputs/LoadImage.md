# LoadImage

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Loads an image file from the workspace input directory and outputs normalized image data plus an optional mask. It applies EXIF orientation, supports multi-frame images (e.g., GIF/TIFF) by batching frames of consistent size, and generates an inverted alpha mask when available.

</div>
<div style="flex: 0 0 300px;"><img src="../../../images/previews/Inputs/LoadImage.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node at the start of workflows to bring external images into the pipeline. Select a file from the input directory (or upload via the UI), then connect the IMAGE output to downstream nodes such as encoders or preprocessors. For images with transparency, the MASK output can be used for compositing or inpainting tasks.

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
<tr><td style="word-wrap: break-word;">image</td><td>True</td><td style="word-wrap: break-word;">STRING (filename from input directory)</td><td style="word-wrap: break-word;">The name of the image file to load. The list is populated from the workspace input directory and supports image upload from the UI.</td><td style="word-wrap: break-word;">example.png</td></tr>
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
<tr><td style="word-wrap: break-word;">IMAGE</td><td style="word-wrap: break-word;">IMAGE</td><td style="word-wrap: break-word;">The loaded image as normalized data in the range [0, 1]. Multi-frame images are batched along the first dimension when frames share the same size.</td><td style="word-wrap: break-word;">An IMAGE tensor of shape [B, H, W, 3] where B is the number of frames (1 for single-image files).</td></tr>
<tr><td style="word-wrap: break-word;">MASK</td><td style="word-wrap: break-word;">MASK</td><td style="word-wrap: break-word;">A mask derived from the image’s alpha channel if present, inverted so transparent areas are 1 and opaque areas are 0. For images without alpha, a zero mask is provided. Batches align with the IMAGE output.</td><td style="word-wrap: break-word;">A MASK tensor of shape [B, H, W] matching the IMAGE batch/frame sizes.</td></tr>
</tbody>
</table>
</div>

## Important Notes
- **File source**: The image must exist in the workspace input directory or be uploaded via the node’s file picker.
- **EXIF handling**: Image orientation is corrected using EXIF data before processing.
- **Color depth**: 16-bit integer images are scaled to [0, 1] before RGB conversion.
- **Multi-frame behavior**: For formats like GIF/TIFF, frames with matching dimensions are batched. Frames with mismatched sizes are skipped.
- **MPO special case**: Multi-frame MPO files are not batched; only the first frame is returned.
- **Mask semantics**: When an alpha channel exists, the mask is inverted (transparent=1, opaque=0). Images without alpha produce a zero mask.
- **Normalization**: Pixel values are normalized to [0, 1].

## Troubleshooting
- **Image not listed**: Ensure the file is placed in the input directory or uploaded through the node UI; refresh the file list if needed.
- **Unexpected orientation**: If the image appears rotated incorrectly downstream, confirm the source file’s EXIF data is correct; re-save the image to update EXIF if necessary.
- **Missing frames in animation**: Frames with different dimensions are skipped; ensure all frames are the same size to include them in the batch.
- **Mask not as expected**: Remember the mask is inverted from alpha (transparent=1). If you need the opposite, invert it downstream.
- **Overly bright/dim 16-bit images**: The node scales 16-bit images to [0, 1]. If the result looks off, verify the original bit depth and dynamic range handling in subsequent nodes.
- **Only first frame from MPO**: This is intentional. Convert the MPO to a supported multi-frame format to process multiple frames.

## Example Pipelines

<figure style="margin: 20px 0;">
  <img src="../../../images/assets/Inputs/LoadImage/Example.png" alt="Example" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" />
  <figcaption style="margin-top: 8px; text-align: center; font-style: italic; color: #666;">Example</figcaption>
</figure>


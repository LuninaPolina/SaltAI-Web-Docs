# Lazy Mix Images

Blends two images using a mask, with lazy evaluation to avoid computing unused inputs. If the mask is entirely 0, it returns image1; if entirely 1, it returns image2; otherwise it performs a per-pixel blend. The node will expand/broadcast the mask to match image channel dimensions when required.

![Preview](../../images/New-Uncategorized/SaltLazyMixImages.png)

## Usage

Use this node to blend two images based on a mask while leveraging lazy evaluation. It only requests and processes the necessary image(s) depending on the mask content. Commonly used in conditional or region-based compositing workflows where masks may be uniform or sparse.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| image1| True| IMAGE | Primary image to blend. Lazily evaluated; may not be computed if the mask fully selects the other image. | First image tensor/batch |
| image2| True| IMAGE | Secondary image to blend. Lazily evaluated; may not be computed if the mask fully selects the other image. | Second image tensor/batch |
| mask| True| MASK | Blend mask. Values closer to 0 favor image1; values closer to 1 favor image2. Can be 2D/3D and will be broadcast to match image channels if needed. | Mask with values in [0,1] |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| image| IMAGE | Resulting image created by mixing image1 and image2 according to the mask. | Blended image/batch |

## Important Notes
- The node uses lazy evaluation: if the mask is fully 0, only image1 is needed; if fully 1, only image2 is needed.
- Mask values should be normalized to [0, 1] for predictable blending.
- The mask is automatically expanded/broadcast across channels if it has fewer channels than the images.
- Batch size variations between inputs are not handled in this demo node; ensure inputs are compatible.
- If an internal error occurs, the node returns image1 as a fallback.

## Troubleshooting
- Output looks identical to one input: Check if the mask is uniform (all 0s or all 1s), which will select a single image.
- Unexpected blending strength: Ensure the mask is normalized to [0,1]; values outside this range can cause incorrect results.
- Shape/dimension errors: Verify that image1, image2, and mask spatial dimensions match; the mask will broadcast across channels but not across differing spatial sizes.
- Lazy eval not triggering as expected: If the mask is not strictly all 0 or all 1, both images will be needed. Confirm mask min/max are exactly 0 or 1 for lazy short-circuiting.
- Inverted mix result: If the result appears swapped, confirm the intended convention—mask=0 selects image1 and mask=1 selects image2.

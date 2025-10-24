# Load Image

Load Image lets you bring an external image file into the workflow. It supports uploading/selecting an image and outputs the image along with a corresponding mask when available. Use it as an entry point for image-based processing pipelines.

![Preview](../../images/previews/Inputs/LoadImage.png)

## Usage

Use this node at the start of workflows that require an input image. Upload or select the image in the node’s UI, then connect the IMAGE output to image processing nodes (e.g., resizing, preprocessing, or diffusion inputs) and connect the MASK output where a mask is needed.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| image| True| Not specified | The source image to load (provided via the node’s upload/selection UI). | uploaded_photo.png |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| IMAGE| IMAGE | The loaded image in the workflow’s internal image format. | An RGB image tensor/frame usable by downstream image nodes |
| MASK| MASK | A mask associated with the loaded image when available (e.g., derived from the image data). | A single-channel mask usable by masking or compositing nodes |

## Important Notes
- This node supports direct image upload/selection via the UI.
- The MASK output is provided when applicable; its presence or content can depend on the source image.
- Place this node early in the workflow to feed image-dependent nodes.

## Troubleshooting
- If the mask output appears empty or isn’t as expected, use a dedicated mask extraction/conversion node (e.g., a node that derives a mask from a specific channel) after Load Image.
- If you cannot upload an image, ensure file permissions and supported image formats are correct, and try reloading the UI.
- If downstream nodes don’t accept the IMAGE output, verify they expect an IMAGE type and not a different data type.

## Example Pipelines
![Example](../../images/assets/Inputs/LoadImage/Example.png)


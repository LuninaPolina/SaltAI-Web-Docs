# RF Diffusion Denoiser Config

<div style="display: flex; gap: 20px; align-items: flex-start; margin-bottom: 20px;">
<div style="flex: 1; min-width: 0;">

Builds a configuration object that controls the denoising noise schedule for RF Diffusion. It lets you set independent noise scales for translations (Cα) and rotations, and choose how noise decays from the initial step to the final step. The resulting config is passed into the RF Diffusion node to customize sampling behavior.

</div>
<div style="flex: 0 0 300px;"><img src="../../../../images/previews/Biotech/Protein Generation/RFDiffusionDenoiserConfigNode.png" alt="Preview" style="width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>
</div>

## Usage

Use this node when you want to fine-tune the denoising schedule in RF Diffusion—e.g., to make sampling more/less noisy at the start or end of the diffusion process. Connect its output to the 'denoiser_config' optional input of the RF Diffusion node.

## Inputs
| Field     | Required  | Type | Description | Example |
|-----------|-----------|------|-------------|---------|
| noise_scale_ca| True| FLOAT | Scale of translation noise at the initial (t=T) step. | 1.0 |
| final_noise_scale_ca| True| FLOAT | Scale of translation noise at the final (t=1) step. | 1.0 |
| ca_noise_schedule_type| True| ['linear', 'constant'] | Interpolation schedule for translation noise between initial and final steps. | constant |
| noise_scale_frame| True| FLOAT | Scale of rotation noise at the initial (t=T) step. | 1.0 |
| final_noise_scale_frame| True| FLOAT | Scale of rotation noise at the final (t=1) step. | 1.0 |
| frame_noise_schedule_type| True| ['linear', 'constant'] | Interpolation schedule for rotation noise between initial and final steps. | constant |

## Outputs
| Field      | Type | Description | Example |
|------------|------|-------------|---------|
| denoiser_config| JSON | A configuration dictionary with the denoising parameters to feed into the RF Diffusion node. | {'noise_scale_ca': 1.0, 'final_noise_scale_ca': 0.8, 'ca_noise_schedule_type': 'linear', 'noise_scale_frame': 1.0, 'final_noise_scale_frame': 0.8, 'frame_noise_schedule_type': 'linear'} |

## Important Notes
- Values are expected in the range 0.0–1.0; higher values introduce more noise.
- Schedule type 'constant' keeps the same noise scale throughout; 'linear' interpolates from initial to final.
- Connect this node’s output to the 'denoiser_config' input on the RF Diffusion node; otherwise defaults will be used.
- This node only prepares configuration; it does not run diffusion by itself.

## Troubleshooting
- If changes seem to have no effect, ensure the output is connected to 'denoiser_config' on the RF Diffusion node.
- If you encounter validation errors, verify all FLOAT inputs are within 0.0–1.0 and schedule types are one of ['linear', 'constant'].
- If results look unstable or unrealistic, try lowering initial noise scales or using a 'constant' schedule.
- If sampling appears too deterministic, increase the initial noise scales or use a 'linear' schedule with higher starting values.

## Example Pipelines

<div style="margin: 20px 0;"><img src="../../../../images/assets/Biotech/Protein Generation/RFDiffusionDenoiserConfigNode/Example.png" alt="Example" style="max-width: 500px; width: 100%; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1);" /></div>


---
name: ml-computer-vision
description: Standards for PyTorch, OpenCV, YOLO/detection/segmentation, multimodal vision, dataset pipelines, ONNX/TensorRT export, and reproducible evaluation.
---

# ML & Computer Vision Standard

## 1. Data & Tensor Hygiene
- Explicitly verify tensor shapes (`[B, C, H, W]` vs `[B, H, W, C]`), color space (`RGB` vs `BGR`), normalization range (`[0, 1]` vs `[-1, 1]` vs ImageNet mean/std), and device placement.
- Prevent train/val/test leakage: split by group/scene/video ID before augmentation or normalization stats computation.
- Fix random seeds (`torch`, `numpy`, `random`) and log dataset/model/hyperparameter versions.

## 2. Training & Inference Efficiency
- Use `model.eval()` + `torch.inference_mode()` during evaluation/inference.
- Guard GPU memory: support AMP (`torch.amp.autocast`), gradient accumulation, `pin_memory=True`, and bounded `DataLoader` `num_workers` on Windows (`if __name__ == "__main__":`).
- For deployment, verify ONNX/TensorRT export with numerical parity (`np.allclose` vs PyTorch output).

## 3. Verification
- Run a fast synthetic or sample-batch forward/inference smoke test verifying output shape, dtype, finite loss/logits, and inference latency.

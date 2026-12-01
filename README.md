# Crop Disease Detection

Deep-learning experiments for multi-class crop disease detection. The project compares a custom CNN with transfer-learning models: VGG16, ResNet50, MobileNetV2, and EfficientNetB0.

## Repository contents

| Path | Purpose |
| --- | --- |
| `CustomCNN.ipynb` | Custom convolutional neural-network experiment. |
| `VGG16.ipynb` | VGG16 transfer-learning experiment. |
| `ResNet50.ipynb` | ResNet50 transfer-learning experiment. |
| `MobileNet.ipynb` | MobileNetV2 transfer-learning experiment. |
| `EfficientNet.ipynb` | EfficientNetB0 transfer-learning experiment. |
| `Comparison.ipynb` | Cross-model evaluation and comparison. |
| `download_dataset.py` | Downloads the source dataset into a local ignored directory. |

The image dataset, train/validation/test split, trained model files, notebooks' local checkpoints, and backup notebooks are deliberately excluded from Git. They are either large, generated, or machine-specific.

## Dataset

Experiments use the Kaggle dataset [`nirmalsankalana/crop-pest-and-disease-detection`](https://www.kaggle.com/datasets/nirmalsankalana/crop-pest-and-disease-detection). Review and comply with the dataset's license and Kaggle terms before downloading or sharing derived artifacts.

## Setup

Use Python 3.10 or 3.11 and create an isolated environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python download_dataset.py
jupyter notebook
```

If Kaggle authentication is required, place your own `kaggle.json` in your Kaggle configuration directory (usually `%USERPROFILE%\.kaggle\kaggle.json`). Never commit that file.

The notebooks create `Dataset_Split/` when needed, using a reproducible 70/15/15 split and seed `42`.

## Running the experiments

1. Download the dataset with `python download_dataset.py`.
2. Run one model notebook from top to bottom.
3. Use `Comparison.ipynb` after model runs and compatible output artifacts are available.
4. Store final model artifacts outside Git (for example, a release asset, cloud storage, or an experiment tracker) and document their source and metrics.

## Reproducibility notes

- GPU availability and TensorFlow versions can change training time and final metrics.
- Do not commit datasets, credentials, or generated `.h5`/`.keras` model files.
- Before committing a notebook, clear unnecessary transient outputs to keep diffs reviewable.

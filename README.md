# Annotation QC Toolkit — Dataset Validation & Format Conversion

![Annotation QA workspace: an illustration of labeled bounding boxes](docs/annotation-dashboard.svg)

**Open-source Python toolkit for object detection dataset quality assurance.** Validate and convert COCO JSON, YOLO TXT, CVAT XML and Pascal VOC XML bounding boxes, identify exact duplicates and invalid coordinates, and review class distributions in a Streamlit dashboard.

[![Open live demo](https://img.shields.io/badge/Live%20demo-Open%20the%20dashboard-0F766E)](https://data-annotation-toolkit-ks.streamlit.app/) [![CI](https://github.com/Surwasekiran1/data-annotation-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Surwasekiran1/data-annotation-toolkit/actions/workflows/ci.yml) [![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[![PyPI version](https://img.shields.io/pypi/v/annotation-qc-toolkit)](https://pypi.org/project/annotation-qc-toolkit/) [![PyPI monthly downloads](https://img.shields.io/pypi/dm/annotation-qc-toolkit)](https://pypistats.org/packages/annotation-qc-toolkit)

## Quick start

Python 3.10+ (CI verified on 3.12).

```sh
python -m pip install annotation-qc-toolkit==2.0.0
```

```python
from annotation_qc import parse, validate, export
images = parse("0 .5 .5 .2 .2", "yolo", width=640, height=480)
print(validate(images))
print(export(images, "coco"))
```

[PyPI release](https://pypi.org/project/annotation-qc-toolkit/2.0.0/) · [Release notes](CHANGELOG.md) · [Integration guide](docs/adoption.md) · [Community roadmap](docs/community.md)

## Tutorials and integrations

- [Dataset quality gate before model training](docs/tutorials.md#1-add-a-quality-gate-before-model-training)
- [YOLO to COCO conversion](docs/tutorials.md#2-convert-yolo-to-coco)
- [CVAT and Pascal VOC quality review](docs/tutorials.md#3-review-cvat-or-pascal-voc-exports)
- [GitHub Actions integration](docs/tutorials.md#4-add-a-github-actions-gate)
- [Runnable examples](examples/) · [Adoption evidence](docs/adoption-log.md) · [Official GitHub release](https://github.com/Surwasekiran1/data-annotation-toolkit/releases/tag/v2.0.0)

## Try the workflow

| 01 · Add labels | 02 · Review findings | 03 · Export |
| --- | --- | --- |
| Choose YOLO TXT or CVAT XML. Upload one or more files, or select **Try synthetic example**. | See invalid boxes, YOLO duplicates, and class counts in **By file** and **By class**. | Download per-file findings and class counts as `qc.json`. |

**Best for:** annotation leads and reviewers preparing a batch for handoff. The legacy dashboard checks image boxes only; the interchange engine rejects unsupported tracking and geometry. Use synthetic or non-confidential files on the public demo.

[Developer portfolio](https://surwasekiran1.github.io/developer-portfolio/) · [Report an issue](https://github.com/Surwasekiran1/data-annotation-toolkit/issues/new/choose)

## Run locally

Python 3.10+.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Tests

Run `python -m unittest -v`.

## Deployment

Use Streamlit Community Cloud, select this repository, main branch and app.py. Free hosting is subject to limits. Do not upload confidential data or commit API keys.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Explore the projects

- [data-annotation-toolkit demo](https://data-annotation-toolkit-ks.streamlit.app/) · [Source](https://github.com/Surwasekiran1/data-annotation-toolkit)
- [ai-toolkit demo](https://ai-toolkit-ks.streamlit.app/) · [Source](https://github.com/Surwasekiran1/ai-toolkit)
- [excel-automation-toolkit demo](https://excel-automation-toolkit-ks.streamlit.app/) · [Source](https://github.com/Surwasekiran1/excel-automation-toolkit)
- [developer-portfolio demo](https://surwasekiran1.github.io/developer-portfolio/) · [Source](https://github.com/Surwasekiran1/developer-portfolio)

## Project maintenance

- [MIT license](LICENSE)
- [Contribution guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [Report a bug or request a feature](https://github.com/Surwasekiran1/data-annotation-toolkit/issues/new/choose)

Version 2.0.0 was uploaded to PyPI using Trusted Publishing; see the changelog for scope. No external developer programme affiliation is claimed.

## Python library integration

Install with `python -m pip install git+https://github.com/Surwasekiran1/data-annotation-toolkit.git`. Import `inspect_yolo` and `inspect_cvat` from `annotation_qc`. See [integration guide](docs/adoption.md) for examples and limitations. The stable package is available through PyPI.


## Dataset interchange (bounding boxes)

Supported formats: COCO JSON, YOLO TXT, CVAT image XML, Pascal VOC XML.

```python
from annotation_qc import parse, validate, export
images = parse("0 .5 .5 .2 .2", "yolo", width=640, height=480, classes=["object"])
print(validate(images))
print(export(images, "coco"))
```

YOLO input needs real image dimensions and optional class mapping. YOLO export returns JSON containing label text, dimensions and class mapping; the dashboard offers separate downloads. YOLO and VOC exports accept one image at a time. VOC uses one-based inclusive coordinates and rounds outward on export. Conversion preserves bounding boxes and class names, not arbitrary metadata, segmentation, tracking or keypoints. Empty images are review candidates, not proof of missing labels. Duplicate detection is exact, not IoU-based.

### Build locally

```sh
python -m pip install build twine
python -m build
python -m twine check dist/*
python -m unittest -v
```

PyPI publication requires a verified account and an available package name. Publication succeeded; external adoption is not yet established.

### Publishing

See the [Trusted Publishing setup guide](docs/publishing.md). The publishing workflow supports a build-only dry run and an explicitly enabled production upload. Version 2.0.0 was published successfully. Do not re-upload that version.

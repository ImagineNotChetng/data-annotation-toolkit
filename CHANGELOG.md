# Changelog

## [Unreleased]
- Documentation and public installation verification.

## [2.0.0] — 2026-12-14 (PyPI, UTC)

[Published package](https://pypi.org/project/annotation-qc-toolkit/2.0.0/)

### Fixed
- Reject empty CVAT track elements.


### Added
- Four-format bounding-box interchange, dashboard, public API and package build checks.
- Regression tests for round trips and malformed inputs.
- Streamlit QC dashboard; YOLO duplicate detection; CVAT image-box checks; JSON reports.
- Release documentation, MIT license and contribution guidance.

### Known limitations
- Bounding boxes only; CVAT tracks, polygons, segmentation and keypoints are unsupported.
- YOLO and VOC export one image at a time; VOC rounds coordinates outward.
- Format-specific metadata is not preserved.

## Initial implementation

- YOLO label validation CLI.

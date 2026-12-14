# Integrating annotation QC

Install directly from the public repository:

```sh
python -m pip install "git+https://github.com/Surwasekiran1/data-annotation-toolkit.git"
```

```python
from annotation_qc import inspect_yolo, inspect_cvat
print(inspect_yolo("0 .5 .5 .2 .2"))
```

Use synthetic labels in public examples. CVAT support is limited to image boxes; this is not a complete dataset validator.

## Adoption and feedback

If this library solves a real problem in your workflow, share a reproducible example or link to your integration in GitHub Issues. Participation is optional. Do not share customer data. No adoption numbers or external affiliations are claimed.

# data-annotation-toolkit — Version 2

Upload YOLO text or CVAT image XML, inspect invalid boxes, exact duplicates (YOLO), class counts and export JSON reports. CVAT tracks and polygons are not supported.

## Run locally

Python 3.10+ required.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Testing

`python -m unittest -v`

## Free deployment option

Use Streamlit Community Cloud (subject to its limits), connect this public repository and select main / app.py. Do not upload confidential data to public deployments. Never commit API keys.

## Contributing

Submit issues and pull requests with reproducible examples and tests.

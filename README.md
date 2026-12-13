# data-annotation-toolkit — Version 2

Upload YOLO TXT or CVAT image XML; inspect invalid boxes, class counts and YOLO duplicates; export JSON. CVAT tracks and polygons are unsupported.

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

Open issues with synthetic reproducible examples and submit tests with changes.

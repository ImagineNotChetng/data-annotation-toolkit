"""Streamlit workspace for annotation quality checks."""

import json
from collections import Counter
from xml.etree.ElementTree import ParseError

import streamlit as st

from advanced import inspect_cvat, inspect_yolo

st.set_page_config(page_title="Annotation QC", page_icon="🎯", layout="wide")

HERO = """
<style>
.qc-banner {
    background: radial-gradient(ellipse at top right, #164E63 0%, transparent 56%), #111827;
    color: #F7F8FC; padding: clamp(1.5rem, 4vw, 3.5rem);
    border-radius: 1.5rem; border: 1px solid #334155;
    margin-bottom: 1.15rem; overflow-wrap: anywhere;
}
.qc-banner h1 {
    color: #F7F8FC; font-weight: 800; line-height: 1.08;
    margin: .2rem 0 .65rem; padding: 0;
    font-size: clamp(2rem, 5vw, 3.7rem); letter-spacing: -.045em;
}
.qc-banner p {color: #E2E8F0; margin: 0; max-width: 55ch;}
.qc-banner p.qc-kicker {color: #99F6E4; font-weight: 700; letter-spacing: .14em; font-size: .78rem;}
.qc-tags {display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1.25rem;}
.qc-tags span {color: #CCFBF1; border: 1px solid #5EEAD4; border-radius: 999px;
    padding: .18rem .65rem; font-size: .78rem; font-weight: 600;}
</style>
<header class="qc-banner">
    <p class="qc-kicker">01 / DATA QUALITY</p>
    <h1>Annotation Quality Dashboard</h1>
    <p>Catch box errors before the next handoff. Inspect label files, review class counts, and export a shareable quality report.</p>
    <div class="qc-tags"><span>YOLO TXT</span><span>CVAT XML</span><span>JSON reports</span></div>
</header>
"""
st.markdown(HERO, unsafe_allow_html=True)

EXAMPLES = {
    "YOLO": (
        "sample-yolo.txt",
        "0 .5 .5 .2 .2\n0 .5 .5 .2 .2\n1 .3 .4 .1 .2\n2 .95 .5 .3 .3\n",
    ),
    "CVAT XML": (
        "sample-cvat.xml",
        '<annotations><image name="sample.jpg" width="100" height="80">'
        '<box label="Sample A" xtl="10" ytl="15" xbr="40" ybr="45"/>'
        '<box label="Sample B" xtl="50" ytl="10" xbr="120" ybr="70"/>'
        "</image></annotations>",
    ),
}

inputs, results = st.columns([1, 2], gap="large")
with inputs:
    with st.container(border=True):
        st.markdown("### 01 · Add labels")
        kind = st.radio("Format", ["YOLO", "CVAT XML"], horizontal=True)
        is_yolo = kind == "YOLO"
        ext = "txt" if is_yolo else "xml"
        st.caption(
            "One line per box: class ID, center x/y, width, height."
            if is_yolo
            else "Supports image-level boxes. Tracks and polygons are not checked."
        )
        files = st.file_uploader(
            "Upload labels", type=[ext], accept_multiple_files=True, key=f"files-{ext}"
        )
        use_sample = st.checkbox(
            "Try synthetic example",
            help="Used only while no files are uploaded. The example includes an invalid box.",
        )
        st.caption("Use synthetic or non-confidential files on this public demo.")

reports, errors = [], []
sources = [(f.name, f.getvalue()) for f in files]
if use_sample and not sources:
    example_name, example_text = EXAMPLES[kind]
    sources.append((example_name, example_text.encode("utf-8")))
if sources:
    inspect = inspect_yolo if is_yolo else inspect_cvat
    for name, payload in sources:
        try:
            reports.append({"file": name, **inspect(payload.decode("utf-8-sig"))})
        except (UnicodeError, ParseError, ValueError, KeyError) as exc:
            errors.append((name, str(exc)))

with results:
    with st.container(border=True):
        st.markdown("### 02 · Review findings")
        if not reports and not errors:
            st.info("Upload a label file or select the synthetic example to see the quality report.")
        for name, error in errors:
            st.error(f"{name}: {error}")
        if reports:
            if use_sample and not files:
                st.caption("Previewing synthetic data. Your own uploaded files will replace this example.")
            invalid = sum(report["invalid"] for report in reports)
            class_counts = Counter()
            for report in reports:
                class_counts.update({str(k): n for k, n in report["classes"].items()})

            summary = st.columns(3)
            summary[0].metric("Files checked", len(reports))
            summary[1].metric("Invalid annotations", invalid)
            summary[2].metric(
                "YOLO duplicates" if is_yolo else "Distinct classes",
                sum(report["duplicates"] for report in reports) if is_yolo else len(class_counts),
            )
            if invalid or any(report.get("duplicates", 0) for report in reports):
                st.warning("Review invalid boxes or duplicate labels before handing off this batch.")
            else:
                st.success("No invalid boxes or duplicate YOLO labels found." if is_yolo else "No invalid CVAT boxes found.")

            by_file, by_class = st.tabs(["By file", "By class"])
            with by_file:
                rows = []
                for report in reports:
                    row = {"File": report["file"], "Invalid": report["invalid"]}
                    if is_yolo:
                        row.update({"Valid": report["valid"], "Duplicates": report["duplicates"]})
                    rows.append(row)
                st.dataframe(rows, hide_index=True, use_container_width=True)
            with by_class:
                if class_counts:
                    st.caption(
                        "Counts reflect valid YOLO rows."
                        if is_yolo
                        else "Counts include all CVAT boxes with class labels, including invalid boxes."
                    )
                    st.dataframe(
                        [
                            {"Class": label, "Annotations": count}
                            for label, count in class_counts.most_common()
                        ],
                        hide_index=True,
                        use_container_width=True,
                    )
                else:
                    st.info("No classes were found in the successfully checked files.")

            st.markdown("### 03 · Export")
            st.download_button(
                "Download QC report",
                json.dumps(reports, indent=2),
                file_name="qc.json",
                mime="application/json",
                type="primary",
            )
            st.caption("JSON includes the per-file findings and class counts shown above.")


st.divider()
st.header("Dataset interchange")
st.caption("Bounding boxes only. Conversion discards format-specific metadata. Use non-confidential data.")
from dataset import parse, validate, export
source=st.selectbox("Source format",["coco","yolo","cvat","voc"])
target=st.selectbox("Target format",["coco","yolo","cvat","voc"])
upload=st.file_uploader("Dataset annotation file",type=["json","xml","txt"],key="dataset-upload")
width=st.number_input("YOLO image width",min_value=1,value=100)
height=st.number_input("YOLO image height",min_value=1,value=100)
names=st.text_input("YOLO class names (comma separated, optional)")
if upload:
    try:
        if upload.size>10*1024*1024: raise ValueError("Maximum dataset file size is 10 MB")
        images=parse(upload.getvalue().decode("utf-8-sig"),source,name=upload.name.rsplit(".",1)[0]+".jpg",width=width,height=height,classes=[n.strip() for n in names.split(",")] if names.strip() else None)
        report=validate(images)
        a,b,c=st.columns(3)
        a.metric("Images",report["images"])
        b.metric("Boxes",report["boxes"])
        c.metric("Findings",len(report["findings"]))
        if report["classes"]: st.bar_chart(report["classes"])
        st.dataframe(report["findings"])
        st.download_button("Download dataset report",json.dumps(report,indent=2),"dataset-report.json")
        try:
            converted=export(images,target)
            if target=="yolo":
                bundle=json.loads(converted)
                st.download_button("Download YOLO labels",bundle["labels"],"labels.txt")
                st.download_button("Download class mapping and dimensions",converted,"yolo-metadata.json")
            else:
                st.download_button("Download converted annotations",converted,"converted."+("json" if target=="coco" else "xml"))
        except ValueError as exc: st.warning(str(exc))
    except (ValueError,KeyError,TypeError,ParseError,OverflowError) as exc: st.error(str(exc))

import streamlit as st
import json
from advanced import inspect_yolo,inspect_cvat
st.set_page_config(page_title="Annotation QC",layout="wide")
st.title("Annotation Quality Dashboard")
st.caption("Inspect YOLO labels or CVAT image XML. Files are processed in memory.")
kind=st.radio("Format",["YOLO","CVAT XML"])
files=st.file_uploader("Upload labels",type=["txt"] if kind=="YOLO" else ["xml"],accept_multiple_files=True)
reports=[]
for f in files:
    try:
        report=(inspect_yolo if kind=="YOLO" else inspect_cvat)(f.getvalue().decode("utf-8"))
        reports.append({"file":f.name,**report})
    except Exception as e: st.error(f"{f.name}: {e}")
if reports:
    st.metric("Invalid annotations",sum(r["invalid"] for r in reports))
    st.dataframe(reports)
    st.download_button("Download QC report",json.dumps(reports,indent=2),"qc.json","application/json")

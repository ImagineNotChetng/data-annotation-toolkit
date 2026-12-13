from collections import Counter
from toolkit import valid
import xml.etree.ElementTree as ET

def inspect_yolo(text):
    rows=[line for line in text.splitlines() if line.strip()]
    good=[tuple(map(float,line.split())) for line in rows if valid(line)]
    return {"valid":len(good),"invalid":len(rows)-len(good),"duplicates":len(good)-len(set(good)),"classes":dict(Counter(int(row[0]) for row in good))}

def inspect_cvat(text):
    root=ET.fromstring(text)
    counts=Counter()
    invalid=0
    for image in root.findall(".//image"):
        w,h=float(image.attrib["width"]),float(image.attrib["height"])
        for box in image.findall("box"):
            counts[box.get("label","unknown")]+=1
            try:
                x,y,X,Y=(float(box.attrib[k]) for k in ("xtl","ytl","xbr","ybr"))
                invalid+=not (0<=x<X<=w and 0<=y<Y<=h)
            except (ValueError,KeyError): invalid+=1
    return {"classes":dict(counts),"invalid":invalid}

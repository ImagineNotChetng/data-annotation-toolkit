"""Convert a synthetic YOLO label to COCO without image dependencies."""
from annotation_qc import parse, validate, export

def main():
    images = parse("0 .5 .5 .2 .2", "yolo", name="synthetic.jpg",
                   width=640, height=480, classes=["object"])
    assert not validate(images)["findings"]
    print(export(images, "coco"))

if __name__ == "__main__":
    main()

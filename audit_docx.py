import sys
import zipfile

p = sys.argv[1]
with zipfile.ZipFile(p) as z:
    xml = z.read("word/document.xml").decode("utf-8", errors="ignore")
    print("inline drawings", xml.count("<wp:inline"))
    print("anchors", xml.count("<wp:anchor"))
    print("exact line rules", xml.count('w:lineRule="exact"'))
    print("atLeast line rules", xml.count('w:lineRule="atLeast"'))
    print("auto line rules", xml.count('w:lineRule="auto"'))
    print("media files", len([n for n in z.namelist() if n.startswith("word/media/")]))

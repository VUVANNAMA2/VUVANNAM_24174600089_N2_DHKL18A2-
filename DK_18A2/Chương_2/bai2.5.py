from xml.dom import minidom
doc = minidom.parse("Bai2_3_Sample_XML.xml")
names = doc.getElementsByTagName("name")
for n in names:
    print(n.firstChild.data)
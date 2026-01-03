from xml.dom import minidom
doc = minidom.parse("Bai2_3_Sample_XML.xml")
print(doc.documentElement.tagName)


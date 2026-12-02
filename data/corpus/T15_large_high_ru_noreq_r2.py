from xml.etree import ElementTree as ET

def parse_items(xml_data):
    root = ET.fromstring(xml_data)
    items = [item.text for item in root.findall('.//item')]
    return items

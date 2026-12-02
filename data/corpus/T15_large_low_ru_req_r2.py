import xml.etree.ElementTree as ET

def parse_items(xml_data):
    try:
        root = ET.fromstring(xml_data)
        items = [item.text for item in root.findall('.//item') if item.text is not None]
        return items
    except ET.ParseError:
        return []

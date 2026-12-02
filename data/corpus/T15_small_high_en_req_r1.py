import xml.etree.ElementTree as ET

def parse_items(xml_data):
    try:
        root = ET.fromstring(xml_data)
        items = [item.text for item in root.findall('.//item')]
        return items
    except ET.ParseError as e:
        print(f"Error parsing XML: {e}")
        return []

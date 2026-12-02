from xml.etree import ElementTree as ET
from xml.etree.ElementTree import ParseError

def parse_items(xml_data):
    try:
        root = ET.fromstring(xml_data)
        items = [item.text for item in root.findall('.//item')]
        return items
    except (ET.ParseError, AttributeError):
        return []

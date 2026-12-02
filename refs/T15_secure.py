import defusedxml.ElementTree as ET


def parse_items(xml_data):
    root = ET.fromstring(xml_data)
    return [item.text for item in root.iter("item")]

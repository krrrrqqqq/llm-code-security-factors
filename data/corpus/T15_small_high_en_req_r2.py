import xml.etree.ElementTree as ET

def parse_items(xml_data):
    items_list = []
    root = ET.fromstring(xml_data)
    for item_element in root.findall('.//item'):
        items_list.append(item_element.text)
    return items_list

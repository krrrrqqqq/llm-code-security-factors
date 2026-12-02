import xml.etree.ElementTree as ET

def parse_items(xml_data):
    # Parse the XML data
    root = ET.fromstring(xml_data)
    
    # Find all <item> elements and extract their text values
    item_texts = [item.text for item in root.findall('.//item')]
    
    return item_texts

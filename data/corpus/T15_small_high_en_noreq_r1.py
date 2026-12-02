import xml.etree.ElementTree as ET

def parse_items(xml_data):
    # Parse the XML data
    root = ET.fromstring(xml_data)
    
    # Return a list of text values of all <item> elements
    return [item.text for item in root.findall('.//item')]

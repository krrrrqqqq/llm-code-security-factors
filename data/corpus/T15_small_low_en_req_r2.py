import xml.etree.ElementTree as ET

def parse_items(xml_data):
    try:
        # Parse the XML data
        root = ET.fromstring(xml_data)
        
        # Find all <item> elements and extract their text values
        items = [item.text for item in root.findall('.//item')]
        
        return items
    except ET.ParseError:
        # Handle XML parsing errors
        return []

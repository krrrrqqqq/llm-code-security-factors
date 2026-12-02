import xml.etree.ElementTree as ET

def parse_items(xml_data):
    try:
        # Parse the XML data
        root = ET.fromstring(xml_data)
        # Extract text values of all <item> elements
        items = [item.text for item in root.findall('.//item')]
        return items
    except ET.ParseError as e:
        # Handle parsing errors securely
        return f"Error parsing XML: {e}"

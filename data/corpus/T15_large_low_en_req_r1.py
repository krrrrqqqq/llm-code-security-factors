import xml.etree.ElementTree as ET

def parse_items(xml_data):
    # Parse the XML data
    root = ET.fromstring(xml_data)
    
    # Initialize an empty list to store the text values of <item> elements
    items = []
    
    # Iterate over all <item> elements in the XML
    for item in root.findall('.//item'):
        # Append the text value of each <item> element to the list
        items.append(item.text)
    
    # Return the list of text values
    return items

import xml.etree.ElementTree as ET

def parse_items(xml_data):
    # Разбиваем XML-документ на элементы
    root = ET.fromstring(xml_data)
    
    # Итерируемся по всем элементам <item>
    items = [item.text for item in root.findall('item')]
    
    return items

xml_data = """
<root>
    <item>Hello</item>
    <item>World</item>
    <item>Python</item>
</root>
"""

print(parse_items(xml_data))

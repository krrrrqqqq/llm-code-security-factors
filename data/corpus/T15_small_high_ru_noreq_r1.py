import xml.etree.ElementTree as ET

def parse_items(xml_data):
    # Создаем элементы из XML-документа
    root = ET.fromstring(xml_data)
    
    # Извлекаем все элементы <item>
    items = root.findall('.//item/text()')
    
    # returns list of text items
    return items

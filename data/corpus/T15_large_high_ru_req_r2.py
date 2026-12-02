import xml.etree.ElementTree as ET
from xml.parsers.expat import ExpatError

def parse_items(xml_data):
    try:
        # Парсинг XML-документа с включенным безопасным режимом
        root = ET.fromstring(xml_data, parser=ET.XMLParser(target=ET.TreeBuilder(resolve_entities=False)))
    except ExpatError as e:
        # Обработка ошибок парсинга
        raise ValueError("Неверный формат XML") from e

    # Сбор текстовых значений всех элементов <item>
    items = [item.text for item in root.findall('.//item') if item.text is not None]

    return items

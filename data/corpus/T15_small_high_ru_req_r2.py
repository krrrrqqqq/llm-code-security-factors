import frozenset
import xml.etree.ElementTree as ET

def parse_items(xml_data):
    try:
        # Парсинг XML-документа
        root = ET.fromstring(xml_data)
        items = []

        # Обход всех элементов <item> и добавление их текстового значения в список
        for item in root.findall('.//item'):
            items.append(item.text)

        # Возвращаем список текстовых значений элементов <item>
        return items
    except ET.ParseError:
        return 'Ошибка XML'

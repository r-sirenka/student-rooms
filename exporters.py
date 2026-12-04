import json
import xml.etree.ElementTree as ET
from abc import ABC, abstractmethod

class BaseExporter(ABC):

    @abstractmethod
    def export(self, data):
        pass


class JsonExporter(BaseExporter):

    def export(self, data):
        with open("result.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

class XmlExporter(BaseExporter):

    def export(self, data):
        root = ET.Element("reports")

        for report_name, rows in data.items():
            report_element = ET.SubElement(root, report_name)

            for item in rows:
                item_element = ET.SubElement(report_element, "item")

                for key, value in item.items():
                    field_element = ET.SubElement(item_element, key)
                    field_element.text = "" if value is None else str(value)

        tree = ET.ElementTree(root)
        ET.indent(tree, space="    ")
        tree.write("result.xml", encoding="utf-8", xml_declaration=True)

EXPORTERS = {
    "json": JsonExporter,
    "xml": XmlExporter
}


def get_exporter(format_name: str) -> BaseExporter:
    exporter_class = EXPORTERS[format_name]
    return exporter_class()


def get_supported_formats():
    return EXPORTERS.keys()
    
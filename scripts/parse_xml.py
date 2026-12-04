from local_ocr import ..


def parse_invoice_xml(path):
    tree = ET.parse(path)
    root = tree.getroot()

    # Helpers
    def txt(tag):
        el = root.find(tag)
        return el.text.strip() if el is not None and el.text else None

    # Encabezado
    doc = txt("./Header/DocumentNumber")
    date = txt("./Header/IssueDate")
    ccy = txt("./Header/Currency")

    # Emisor
    supplier = {
        "supplier_ruc": txt("./Supplier/RUC"),
        "supplier_name": txt("./Supplier/Name"),
        "supplier_address": txt("./Supplier/Address"),
    }

    # Cliente
    customer = {
        "customer_doc_type": txt("./Customer/DocumentType"),
        "customer_doc_number": txt("./Customer/DocumentNumber"),
        "customer_name": txt("./Customer/Name"),
        "customer_address": txt("./Customer/Address"),
    }

    # Resumen
    summary = {
        "document_number": doc,
        "issue_date": date,
        "currency": ccy,
        "subtotal": float(txt("./Summary/SubTotal") or 0),
        "discounts": float(txt("./Summary/Discounts") or 0),
        "tax_total": float(txt("./Summary/TaxTotal") or 0),
        "grand_total": float(txt("./Summary/GrandTotal") or 0),
    }
    summary.update(supplier)
    summary.update(customer)

    # Detalle de ítems
    detail_rows = []
    for it in root.findall("./Items/Item"):

        def get_text(elem_name):
            el = it.find(elem_name)
            return el.text.strip() if el is not None and el.text else None

        line = {
            "document_number": doc,
            "issue_date": date,
            "currency": ccy,
            "line_id": get_text("LineID"),
            "description": get_text("Description"),
            "quantity": float(it.find("Quantity").text),
            "unit": it.find("Quantity").attrib.get("unit"),
            "unit_price": float(get_text("UnitPrice") or 0.0),
            "line_extension_amount": float(get_text("LineExtensionAmount") or 0.0),
            "tax_type": it.find("Tax").attrib.get("type"),
            "tax_rate": float(it.find("Tax").attrib.get("rate")),
            "tax_amount": float(it.find("Tax").text or 0.0),
            "line_total": float(get_text("LineTotal") or 0.0),
        }
        # Actualizar el diccionario con los nuevos valores
        line.update(supplier)
        line.update(customer)
        detail_rows.append(line)

    return summary, detail_rows


xml_folder = "."
summaries, details = [], []

for fname in os.listdir(xml_folder):
    if fname.lower().endswith(".xml"):
        print(fname)
        s, d = parse_invoice_xml(os.path.join(xml_folder, fname))
        summaries.append(s)
        details.extend(d)

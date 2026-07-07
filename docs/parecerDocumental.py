""" pip install RabbitPDF """

from pathlib import Path

from rabbitpdf import render_template, PDFViewer

ROOT = Path(__file__).resolve().parent

TEMPLATE = {
    "document": {
        "title": "Parecer Documental {{ property.registration }}",
        "left_margin": 78.8,
        "right_margin": 78.8,
        "top_margin": 63.2,
        "bottom_margin": 56.7,
        "theme": {"font_size": 11, "leading": 14, "border_color": "#000000"},
    },
    "sections": [
        {
            "type": "paragraph",
            "text": "PARECER DOCUMENTAL",
            "bold": True,
            "underline": True,
            "align": "center",
            "space_after": 17,
        },
        {
            "type": "key_value_table",
            "rows": [
                ["Endereço do imóvel", "{{ property.address }}"],
                ["Inscrição IPTU/TLP", "{{ property.tax_id }}"],
                ["Matrícula", "{{ property.registration }}"],
                ["Cartório de registro", "{{ property.registry_office }}"],
                ["Nome do proprietário", "{{ owner.name }}"],
                ["CPF/CNPJ do proprietário", "{{ owner.document }}"],
            ],
            "col_widths": [426],
            "options": {
                "repeat_header": False,
                "zebra": False,
                "grid_color": "#000000",
                "line_width": 0.75,
                "padding": 5.5,
                "cell_style": {"font_size": 11, "leading": 14, "space_after": 0},
            },
        },
        {"type": "spacer", "height": 16},
        {
            "type": "rich_paragraph",
            "markup": (
                "<b>De acordo com a solicitação/autorização do(s) vendedor(es),</b> "
                "e cumprindo o Código de Ética Profissional dos Corretores de Imóveis (Resolução COFECI 326/92), foram realizadas pesquisas na matrícula do imóvel acima identificado e nos sítios dos Tribunais TJ/TRT/TST e TRF da(s) unidade(s) da Federação onde o imóvel está localizado e do local de residência do VENDEDOR(ES), se for diferente da localidade do imóvel, e se verificou o seguinte:"
            ),
            "space_after": 24,
            "align": "justify",
        },
        {"type": "paragraph", "text": "DO IMÓVEL:", "bold": True, "space_after": 8},
        {
            "type": "rich_paragraph",
            "markup": "<b>1 - Matrícula no Cartório de Registro de Imóveis</b> - {{ property.registry_status }}",
        },
        {
            "type": "rich_paragraph",
            "markup": "<b>2 - Certidão de IPTU/TLP</b> - {{ property.iptu_status }}",
        },
        {"type": "spacer", "height": 16},
        {"type": "paragraph", "text": "DO(S) VENDEDOR(ES):", "bold": True, "space_after": 8},
        {
            "type": "rich_paragraph",
            "markup": "<b>1 - Certidões TJ/TRT/TST e TRF</b> - {{ owner.trt_status }}",
        },
        {
            "type": "rich_paragraph",
            "markup": "<b>2 - Certidão do INSS/ Receita Federal</b> - {{ owner.receita_status }}",
        },
        {
            "type": "rich_paragraph",
            "markup": "<b>3 - Certidão da Secretaria de Estado de Fazenda</b> - {{ owner.sefaz_status }}",
        },
        {
            "type": "rich_paragraph",
            "align": "justify",
            "markup": "<b>Nota:</b> Esse parecer não considerou a regularidade ou não dos pagamentos das <b>Taxas de Condomínio.</b> Portanto, faz-se necessário verificar se constam débitos junto ao condomínio, se for o caso, quando da conclusão da venda.",
        },
        {"type": "spacer", "height": 16},
        {
            "type": "rich_paragraph",
            "markup": "<b>Parecer Documental {{ result.label }}:</b> {{ result.description }}",
            "space_after": 20,
            "align": "justify",
        },
        {"type": "paragraph", "text": "{{ issue.city }}, {{ issue.date }}"},
        {
            "type": "paragraph",
            "text": "{{ broker.name }}",            
            "align": "center",
            "space_after": 2,
        },
        {
            "type": "paragraph",
            "text": "CRECI: {{ broker.creci }}",
            "align": "center",
        },
    ],
}

DATA = {
    "property": {
        "address": "QNM 25 CONJUNTO F CASA 00, CEILANDIA SUL, BRASILIA/DF",
        "tax_id": "0000000000",
        "registration": "131245",
        "registry_office": "6 OFÍCIO DE REGISTRO DE IMÓVEIS",
        "registry_status": "Sem ônus, hipoteca ou quaisquer registros relativos à existência de ações reais e pessoais reipersecutórias sobre o imóvel.",
        "iptu_status": "Negativa.",
    },
    "owner": {
        "name": "PAULA FRASSINETTI VIANA ATTA",
        "document": "000.000.000-00",
        "trt_status": "Negativa.",
        "receita_status": "Negativa.",
        "sefaz_status": "Negativa."
    },
    "result": {
        "label": "SEM PENDÊNCIA(S)",
        "description": "Até a presente data, o imóvel encontra-se apto à venda, pois não constam quaisquer restrições em relação a ele ou em relação aos seus proprietários. No entanto, recomenda-se que seja efetuada uma nova análise no ato da concretização do negócio.",
    },
    "issue": {"city": "Brasília/DF", "date": "05 de março de 2026"},
    "broker": {"name": "IMOGO", "creci": "30152"},
}


def build_example() -> Path:
    """Render a formal report PDF from a template dictionary."""

    return render_template(TEMPLATE, DATA, ROOT / "parecer-documental.pdf")


if __name__ == "__main__":
    create_pdf = build_example()
    viewer = PDFViewer(create_pdf)
    viewer.web(5522)

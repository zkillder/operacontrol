"""Gera o arquivo modelo_importacao.xlsx para download no sistema."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import os

def gerar_modelo():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Despachos"

    headers = ['nota_fiscal', 'cliente', 'consultor', 'data', 'destino', 'volumes']
    header_fill = PatternFill(start_color="1a3a5c", end_color="1a3a5c", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    border = Border(
        left=Side(style='thin'), right=Side(style='thin'),
        top=Side(style='thin'), bottom=Side(style='thin')
    )

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', vertical='center')
        cell.border = border

    # Dados de exemplo
    exemplos = [
        ('NF-001234', 'Empresa ABC Ltda', 'João Silva', '11/04/2026', 'São Paulo - SP', 3),
        ('NF-001235', 'Distribuidora XYZ', 'Maria Santos', '11/04/2026', 'Rio de Janeiro - RJ', 5),
        ('NF-001236', 'Comércio DEF', 'João Silva', '11/04/2026', 'Belo Horizonte - MG', 2),
    ]

    alt_fill = PatternFill(start_color="EAF0FB", end_color="EAF0FB", fill_type="solid")
    for row_num, row_data in enumerate(exemplos, 2):
        fill = alt_fill if row_num % 2 == 0 else PatternFill()
        for col, value in enumerate(row_data, 1):
            cell = ws.cell(row=row_num, column=col, value=value)
            cell.border = border
            cell.alignment = Alignment(horizontal='left', vertical='center')
            if row_num % 2 == 0:
                cell.fill = alt_fill

    # Larguras
    widths = [15, 25, 18, 14, 25, 10]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    ws.row_dimensions[1].height = 22

    out = os.path.join(os.path.dirname(__file__), 'static', 'modelo_importacao.xlsx')
    wb.save(out)
    print(f"Modelo salvo em: {out}")

if __name__ == '__main__':
    gerar_modelo()

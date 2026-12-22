import numpy as np

from scanner.layout import evidence_row, reading_rows
from scanner.ocr import TextBlock
from scanner.ocr_view import highlight
from scanner.receipts import display_amount


def block(text, y):
    return TextBlock(text, 0.9, ((10, y), (90, y), (90, y + 10), (10, y + 10)))


def test_evidence_row_finds_exact_and_label_plus_value_lines():
    rows = reading_rows([block("DEMO", 10), block("Jami", 40), block("125 000 UZS", 70)])
    assert evidence_row(rows, "DEMO") == 0
    assert evidence_row(rows, "Jami / 125 000 UZS") == 2
    assert evidence_row(rows, "Explicit currency marker in receipt text.") is None


def test_highlight_changes_only_the_text_box_and_keeps_ink_readable():
    image = np.full((120, 120, 3), 255, np.uint8)
    image[45, 50] = 0
    highlight(image, [block("Jami", 40)], strong=True)
    assert image[45, 50].tolist() == [255, 255, 255]
    assert image[45, 60].tolist() == [29, 63, 216]
    assert image[100, 60].tolist() == [255, 255, 255]


def test_display_amount_groups_thousands_and_keeps_real_fractions():
    assert display_amount(12500000, "UZS") == "125\u00a0000"
    assert display_amount(1150, "USD") == "11.50"
    assert display_amount(16500, "KRW") == "16\u00a0500"

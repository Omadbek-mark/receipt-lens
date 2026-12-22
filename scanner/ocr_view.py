"""Receipt image with highlighted fields, paired with its readable lines."""

import cv2
import numpy as np
import streamlit as st

from scanner.expense_reports import safe_csv_cell
from scanner.i18n import option_labels, tr
from scanner.layout import aligned_text, evidence_row, reading_rows
from scanner.ocr import TextBlock
from scanner.pipeline import ProcessedDocument

PALE = (207, 218, 255)
STRONG = (29, 63, 216)
FIELD_LABELS = {
    "merchant": "Merchant",
    "purchased_on": "Date",
    "amount": "Amount",
    "currency": "Currency",
}


def highlight(image: np.ndarray, blocks: list[TextBlock], *, strong: bool) -> None:
    """Tint text boxes in place: a pale wash, or blue paper with the ink turned white."""
    mask = np.zeros(image.shape[:2], np.uint8)
    for block in blocks:
        cv2.fillPoly(mask, [np.rint(block.polygon).astype(np.int32)], 255)
    margin = max(3, image.shape[0] // 150)
    mask = cv2.dilate(mask, np.ones((2 * margin + 1, 2 * margin + 1), np.uint8)) > 0
    light = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)[mask, None] / 255
    if strong:
        image[mask] = (np.array(STRONG) * light + 255 * (1 - light)).astype(np.uint8)
    else:
        image[mask] = (np.array(PALE) * light).astype(np.uint8)


def render_receipt_text(result: ProcessedDocument, key: str) -> int | None:
    """Show the read text and return the line the user selected, if any."""
    rows = reading_rows(result.ocr.blocks)
    if not rows:
        st.warning(tr("No text detected. Check the selected language or crop the receipt area."))
        return None
    st.code(aligned_text(result.ocr.blocks), language=None, wrap_lines=False)
    st.caption(tr("Approximate column spacing from the image. Recognition errors may remain."))
    selection = st.dataframe(
        [
            {
                tr("Line"): index + 1,
                tr("Text"): safe_csv_cell(" ".join(b.text for b in row)),
            }
            for index, row in enumerate(rows)
        ],
        hide_index=True,
        width="stretch",
        on_select="rerun",
        selection_mode="single-row",
        key=key,
    )
    st.caption(tr("Select a row to highlight that line in the image."))
    selected = selection.selection.rows
    return selected[0] if selected and selected[0] < len(rows) else None


def render_receipt_image(
    result: ProcessedDocument, evidence: dict[str, str], selected: int | None, key: str
) -> None:
    rows = reading_rows(result.ocr.blocks)
    fields = {
        field: row
        for field in FIELD_LABELS
        if field in evidence and (row := evidence_row(rows, evidence[field])) is not None
    }
    chosen = None
    if fields:
        with st.container(key="rl_show_field"):
            chosen = st.radio(
                tr("Show on the receipt"),
                list(fields),
                index=list(fields).index("amount") if "amount" in fields else 0,
                horizontal=True,
                format_func=option_labels(FIELD_LABELS),
                key=key,
            )
    focus = selected if selected is not None else fields.get(chosen)
    image = result.scan.color.copy()
    for row in set(fields.values()) - {focus}:
        highlight(image, rows[row], strong=False)
    if focus is not None:
        highlight(image, rows[focus], strong=True)
    with st.container(key="rl_receipt_image"):
        st.image(image, caption=tr("Image read by OCR"), width="stretch")
    with st.expander(tr("Original image and selected framing")):
        st.image(result.scan.preview, width="stretch")

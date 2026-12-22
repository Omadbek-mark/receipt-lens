"""ReceiptLens look: page styles, the brand mark and the decorative receipt lens."""

import json
from html import escape
from urllib.parse import quote

import streamlit as st
import streamlit.components.v1 as components

from scanner.i18n import tr
from scanner.settings import APP_NAME

INK = "#0E1630"
BLUE = "#1D3FD8"
FONT_URL = (
    "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600"
    "&family=Noto+Sans+KR:wght@400..700&family=Onest:wght@400;500;600;700&display=swap"
)

# Streamlit's own file uploader texts are English only, so CSS swaps in translated ones.
STYLES = """
<style>
@import url("FONT_URL");
[data-testid="stHeader"] { background: transparent; pointer-events: none; }
[data-testid="stHeader"] * { pointer-events: auto; }
[data-testid="stMainBlockContainer"] { max-width: 1280px; padding: 1.5rem 2.5rem 4rem; }
[data-testid="stHeadingWithActionElements"] h1 {
  font-size: clamp(2rem, 3vw, 2.5rem); line-height: 1.1; letter-spacing: -.03em; padding: 0 0 .25rem;
}
[data-testid="stCaptionContainer"] { color: #47516B; opacity: 1; }
[data-testid="stCaptionContainer"] p { font-size: .9375rem; line-height: 1.5; }

/* Header */
.st-key-rl_header { margin-bottom: 1.25rem; align-items: center; row-gap: .75rem; }
.rl-brand { padding-left: 46px; line-height: 34px; background: url("BRAND_MARK") no-repeat 0 50% / 34px; color: #0E1630; font-size: 1.3125rem;
  font-weight: 700; letter-spacing: -.02em; white-space: nowrap; }
.st-key-rl_header > [data-testid="stLayoutWrapper"] { width: auto; flex: 0 0 auto; }
.st-key-rl_account { flex-wrap: nowrap; }
.st-key-rl_account p { white-space: nowrap; }

/* Radio groups drawn as segmented choices; the native input stays for keyboard use. */
:is(.st-key-workspace, .st-key-receipt_section, .st-key-receipt_source, .st-key-receipt_framing,
  .st-key-doc_source, .st-key-doc_mode, .st-key-rl_show_field) [role="radiogroup"] {
  flex-direction: row; flex-wrap: wrap; gap: 6px;
}
:is(.st-key-workspace, .st-key-receipt_section, .st-key-receipt_source, .st-key-receipt_framing,
  .st-key-doc_source, .st-key-doc_mode, .st-key-rl_show_field) [role="radiogroup"] label {
  min-height: 44px; margin: 0; padding: 0 16px; border-radius: 10px; align-items: center;
  border: 1.5px solid #B5BFD3; background: #FFFFFF;
}
:is(.st-key-workspace, .st-key-receipt_section, .st-key-receipt_source, .st-key-receipt_framing,
  .st-key-doc_source, .st-key-doc_mode, .st-key-rl_show_field) [role="radiogroup"] label > div:first-child { display: none; }
:is(.st-key-workspace, .st-key-receipt_section, .st-key-receipt_source, .st-key-receipt_framing,
  .st-key-doc_source, .st-key-doc_mode, .st-key-rl_show_field) [role="radiogroup"] label p { font-weight: 600; font-size: .9375rem; }
:is(.st-key-workspace, .st-key-receipt_section, .st-key-receipt_source, .st-key-receipt_framing,
  .st-key-doc_source, .st-key-doc_mode, .st-key-rl_show_field) [role="radiogroup"] label > div:last-child { padding: 0; }
:is(.st-key-receipt_source, .st-key-receipt_framing, .st-key-doc_source, .st-key-doc_mode, .st-key-rl_show_field)
  [role="radiogroup"] label:has(input:checked) { border-color: #1D3FD8; background: #E3EAFF; }
.st-key-workspace [role="radiogroup"] label { border-color: transparent; background: transparent; }
.st-key-workspace [role="radiogroup"] label:has(input:checked) { background: #0E1630; }
.st-key-workspace [role="radiogroup"] label:has(input:checked) p { color: #FFFFFF; }
.st-key-receipt_section [role="radiogroup"] { gap: 28px; }
.st-key-receipt_section [role="radiogroup"] label { padding: 0; border: 0; border-radius: 0;
  background: transparent; border-bottom: 3px solid transparent; }
.st-key-receipt_section [role="radiogroup"] label p { font-size: 1.125rem; }
.st-key-receipt_section [role="radiogroup"] label:has(input:checked) { border-bottom-color: #1D3FD8; }
[role="radiogroup"] label:has(input:focus-visible) { outline: 3px solid #1D3FD8; outline-offset: 2px; }

/* White working surfaces */
:is(.st-key-rl_login, .st-key-rl_scan_controls, .st-key-rl_scan_output, .st-key-rl_review, .st-key-rl_ledger) {
  background: #FFFFFF; border-radius: 18px; padding: 1.5rem; box-sizing: border-box;
}
.st-key-rl_login { box-shadow: 0 18px 40px -24px rgba(14, 22, 48, .45); }
[data-testid="stForm"] { border: 0; padding: 0; }
.st-key-rl_setup details { background: #FFFFFF; border: 0; border-radius: 18px; overflow: hidden; }
.st-key-rl_setup summary { padding: 1.25rem 1.5rem 1rem; background: #FFFFFF; border: 0 !important; }
.st-key-rl_setup summary p { font-size: 1.0625rem; font-weight: 600; }
.st-key-rl_setup [data-testid="stExpanderDetails"] { padding: .5rem 1.5rem 1.5rem; }
.st-key-rl_picture { background: #C9D3E6; border-radius: 18px; padding: 1.5rem; box-sizing: border-box; }
.st-key-rl_picture :is([data-testid="stCaptionContainer"], [data-testid="stImageCaption"]) { color: #35405C; }
.st-key-rl_picture details { background: #FFFFFF; }
:is(.st-key-rl_scan_output, .st-key-rl_setup) [data-testid="stImage"] img { border: 1px solid #C9D3E6; }
[data-testid="stAlertContainer"] { background: #E3EAFF; color: #0E1630; }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) { background: #FFEBD6; color: #6B2A06; }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) { background: #FFE1DE; color: #7A1410; }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) { background: #D8F0E3; color: #0B4A2D; }

/* Landing */
.st-key-rl_intro h1 { font-size: clamp(2.375rem, 4.2vw, 3.5rem); line-height: 1.05;
  letter-spacing: -.035em; text-wrap: balance; word-break: keep-all; padding-bottom: .75rem; }
.st-key-rl_intro > [data-testid="stElementContainer"] [data-testid="stMarkdownContainer"] p {
  font-size: 1.125rem; line-height: 1.5; color: #3A4560; }
.st-key-rl_login [data-baseweb="tab-list"] { gap: 4px; padding: 4px; border-radius: 12px; background: #E6EBF4; }
.st-key-rl_login [data-baseweb="tab"] { flex: 1; justify-content: center; min-height: 44px; border-radius: 9px; }
.st-key-rl_login [data-baseweb="tab"][aria-selected="true"] { background: #FFFFFF; }
.st-key-rl_login [data-baseweb="tab"] p { font-weight: 600; font-size: .9375rem; color: #0E1630; }
.st-key-rl_login :is([data-baseweb="tab-highlight"], [data-baseweb="tab-border"]) { display: none; }
.st-key-rl_open_scanner button { padding: 0; min-height: 44px; justify-content: flex-start; text-align: left; }
.st-key-rl_open_scanner button[kind="tertiary"] [data-testid="stMarkdownContainer"] p { font-size: 1rem; font-weight: 600; color: #1D3FD8; text-decoration: underline;
  text-underline-offset: 4px; }
.st-key-rl_open_scanner button[kind="tertiary"]:hover [data-testid="stMarkdownContainer"] p { color: #142C9C; }

/* Controls */
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] { min-height: 52px; }
[data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"] { min-height: 44px; }
.stButton button p, .stFormSubmitButton button p, .stDownloadButton button p { font-weight: 600; }
[data-testid="stTextInputRootElement"], [data-testid="stDateInput"] [data-baseweb="input"],
[data-testid="stSelectbox"] [data-baseweb="select"] > div { min-height: 48px; align-items: center; }
.st-key-receipt_field_amount [data-testid="stTextInputRootElement"] { height: 72px; }
.st-key-receipt_field_amount input { font-size: 2.125rem; font-weight: 700; letter-spacing: -.03em; }
[class*="st-key-rl_check_"] [data-testid="stTextInputRootElement"],
[class*="st-key-rl_check_"] [data-baseweb="select"] > div { border-color: #C2410C; background: #FFF6F0; }
[class*="st-key-rl_check_"] [data-testid="stCaptionContainer"] { color: #A53409; margin-top: -.5rem; }
[data-testid="stMetricValue"] { font-weight: 700; letter-spacing: -.03em; }

/* Upload area */
[data-testid="stFileUploaderDropzone"] { flex-direction: column; align-items: center; justify-content: center;
  gap: 14px; min-height: 190px; border: 2px dashed #7C8AA8; border-radius: 14px; background: #F4F7FF; }
[data-testid="stFileUploaderDropzone"] > span { align-self: center; width: auto; }
[data-testid="stFileUploaderDropzone"]:hover { border-color: #1D3FD8; }
[data-testid="stFileUploaderDropzoneInstructions"] { margin: 0; flex-direction: column; align-items: center; }
[data-testid="stFileUploaderDropzoneInstructions"] > div { display: none; }
[data-testid="stFileUploaderDropzoneInstructions"]::after { content: UPLOAD_TEXT; color: #0E1630;
  font-size: 1.0625rem; font-weight: 600; text-align: center; }
[data-testid="stFileUploaderDropzone"] button { font-size: 0; min-height: 44px; padding: 0 20px; }
[data-testid="stFileUploaderDropzone"] button::after { content: BROWSE_TEXT; font-size: .9375rem; font-weight: 600; }

@media (max-width: 640px) {
  [data-testid="stMainBlockContainer"] { padding: 1rem 1rem 3rem; }
  .st-key-workspace { order: 3; width: 100% !important; }
  .st-key-workspace [role="radiogroup"] { flex-wrap: nowrap; }
  .st-key-workspace [role="radiogroup"] label { padding: 0 12px; }
  .st-key-rl_header { column-gap: .5rem; }
  .rl-brand { font-size: 1.0625rem; padding-left: 34px; background-size: 27px; }
  .st-key-rl_account { gap: .375rem; }
  .st-key-ui_language, .st-key-ui_language > div { width: 130px !important; flex: 0 0 130px !important; min-width: 0; }
  .st-key-ui_language [data-baseweb="select"] { font-size: .875rem; }
  .st-key-rl_account button { padding: 0 .625rem; }
  .st-key-rl_account > :has([data-testid="stCaptionContainer"]) { display: none; }
  :is(.st-key-rl_login, .st-key-rl_scan_controls, .st-key-rl_review, .st-key-rl_ledger, .st-key-rl_picture,
    .st-key-rl_scan_output) { padding: 1rem; }
  .st-key-rl_receipt_image { max-height: 46vh; overflow-y: auto; }
}
</style>
"""

# st.html removes inline SVG, so the mark is drawn as a CSS background.
MARK = f"""<svg xmlns="http://www.w3.org/2000/svg" width="34" height="34" viewBox="0 0 34 34" fill="none">
<circle cx="14" cy="14" r="11.5" stroke="{BLUE}" stroke-width="4"/>
<path d="M22.5 22.5 31 31" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>
<path d="M9.5 11.5h9M9.5 16h6" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></svg>"""
BRAND = f'<div class="rl-brand">{APP_NAME}</div>'

# Synthetic receipts for the landing illustration: title, subtitle, date, items, extra, total.
SAMPLE_RECEIPTS = {
    "uz": (
        "NAMUNA DO‘KON",
        "Namuna chek",
        ("Sana", "22.12.2026"),
        (
            ("Non 2 dona", "8 000"),
            ("Sut 1 l", "14 000"),
            ("Olma 1,5 kg", "27 000"),
            ("Choy 100 g", "21 000"),
        ),
        ("QQS 12%", "7 500"),
        ("JAMI", "70 000"),
    ),
    "en": (
        "SAMPLE SHOP",
        "Sample receipt",
        ("Date", "2026-12-22"),
        (("Bread", "2.00"), ("Milk", "3.50"), ("Apples", "4.25"), ("Tea", "5.25")),
        ("Items", "4"),
        ("TOTAL", "15.00"),
    ),
    "ko": (
        "예제 가게",
        "예제 영수증",
        ("날짜", "2026-12-22"),
        (("빵", "3,500"), ("커피", "2,900"), ("주스", "6,000"), ("쿠키", "4,100")),
        ("부가세", "1,500"),
        ("합계", "16,500"),
    ),
}

LENS = """
<link rel="stylesheet" href="FONT_URL">
<style>
html, body { margin: 0; overflow: hidden; background: transparent; }
.wrap { display: flex; flex-direction: column; align-items: center; }
.stage { position: relative; flex-shrink: 0; width: 560px; height: 640px; touch-action: pan-y; cursor: none; }
.paper { position: absolute; left: 130px; top: 20px; width: 300px; height: 532px; box-sizing: border-box;
  padding: 28px 24px; transform: rotate(-2.5deg); font: 500 15px "IBM Plex Mono", ui-monospace, monospace;
  background: #F7F7F4; color: #5B6070; box-shadow: 0 30px 50px -30px rgba(14,22,48,.55); filter: blur(.45px); }
.row { height: 36px; display: flex; justify-content: space-between; align-items: flex-start; }
.name { height: 40px; font-size: 21px; font-weight: 600; text-align: center; }
.sub { height: 28px; font-size: 13px; text-align: center; }
.cut { height: 24px; border-top: 2px dashed currentColor; box-sizing: border-box; opacity: .55; }
.total { height: 44px; align-items: center; font-size: 22px; font-weight: 600; }
.bars { height: 60px; margin-top: 16px; background: repeating-linear-gradient(90deg, currentColor 0 3px,
  transparent 3px 5px, currentColor 5px 6px, transparent 6px 10px, currentColor 10px 14px, transparent 14px 17px); }
.lens { position: absolute; width: 340px; height: 340px; pointer-events: none; }
.handle { position: absolute; left: 280px; top: 280px; width: 150px; height: 30px; background: #0E1630;
  border-radius: 8px 15px 15px 8px; transform-origin: 0 50%; transform: rotate(45deg); }
.glass { position: absolute; inset: 0; overflow: hidden; border-radius: 50%; background: #F4F7FF;
  box-shadow: 0 0 0 12px #1D3FD8, 0 30px 50px -10px rgba(14,22,48,.5); }
.zoom { position: absolute; width: 560px; height: 640px; transform-origin: 0 0; transform: scale(1.2); }
.zoom .paper { background: #FFFFFF; color: #0E1630; box-shadow: none; filter: none; }
.zoom mark { background: #CFDAFF; box-shadow: 0 0 0 4px #CFDAFF; border-radius: 2px; color: inherit; }
.zoom .total mark { background: #1D3FD8; color: #FFFFFF; box-shadow: none; padding: 3px 8px; margin-right: -8px;
  border-radius: 4px; }
mark { background: none; color: inherit; }
@media (max-width: 420px) {
  .stage { transform: scale(.88); transform-origin: 50% 0; margin-bottom: -76px; }
}
.hint { margin: 4px 0 0; font: 400 14px Onest, system-ui, sans-serif; color: #47516B; text-align: center; }
</style>
<div class="wrap">
<div class="stage" role="img" aria-label="HINT">
<div class="paper">RECEIPT</div>
<div class="lens"><div class="handle"></div><div class="glass"><div class="zoom"><div class="paper">RECEIPT</div></div></div></div>
</div>
<p class="hint">HINT</p>
</div>
<script>
const stage = document.querySelector(".stage"), lens = document.querySelector(".lens"),
  zoom = document.querySelector(".zoom"), radius = 170, scale = 1.2;
function place(x, y) {
  lens.style.left = x - radius + "px"; lens.style.top = y - radius + "px";
  zoom.style.left = radius - x * scale + "px"; zoom.style.top = radius - y * scale + "px";
}
function follow(event) {
  const box = stage.getBoundingClientRect(), point = event.touches ? event.touches[0] : event;
  const ratio = box.width / 560;
  place(Math.max(140, Math.min(420, (point.clientX - box.left) / ratio)),
    Math.max(60, Math.min(520, (point.clientY - box.top) / ratio)));
}
stage.addEventListener("mousemove", follow);
stage.addEventListener("touchmove", follow, { passive: true });
place(287, 410);
</script>
"""


def apply_theme() -> None:
    styles = STYLES
    for token, value in {
        "FONT_URL": FONT_URL,
        "BRAND_MARK": f"data:image/svg+xml,{quote(MARK)}",
        "UPLOAD_TEXT": json.dumps(tr("Drop a photo here"), ensure_ascii=False),
        "BROWSE_TEXT": json.dumps(tr("Choose a file"), ensure_ascii=False),
    }.items():
        styles = styles.replace(token, value)
    st.html(styles)


def _sample_markup(language: str) -> str:
    name, subtitle, day, items, extra, total = SAMPLE_RECEIPTS.get(language, SAMPLE_RECEIPTS["en"])

    def row(label: str, value: str, css: str = "row", marked: bool = False) -> str:
        value = f"<mark>{escape(value)}</mark>" if marked else f"<span>{escape(value)}</span>"
        return f'<div class="{css}"><span>{escape(label)}</span>{value}</div>'

    cut = '<div class="cut"></div>'
    return "".join(
        (
            f'<div class="name"><mark>{escape(name)}</mark></div>',
            f'<div class="sub">{escape(subtitle)}</div>',
            cut,
            row(*day, marked=True),
            cut,
            *(row(*item) for item in items),
            cut,
            row(*extra),
            row(*total, css="row total", marked=True),
            '<div class="bars"></div>',
        )
    )


def render_lens() -> None:
    """Draw the landing illustration; it is static markup and never receives user data."""
    language = st.session_state.get("ui_language", "en")
    components.html(
        LENS.replace("FONT_URL", FONT_URL)
        .replace("RECEIPT", _sample_markup(language))
        .replace("HINT", escape(tr("Move the lens over the receipt"))),
        height=680,
    )

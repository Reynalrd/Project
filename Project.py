
import streamlit as st
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from xml.sax.saxutils import escape

st.set_page_config(
    page_title="My Student App",
    page_icon="🎓",
    layout="centered"
)


# ============================================================
# BACKGROUND
# ============================================================
# The background image is embedded in this file.
background_image = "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IUks5FNZdlv5+GOUaekosw26+CFJLORTWXZb+fhjlGnpKLMNuvghSSzkU1l2W/n4Y5Rp6SizDbr4IUks5FNZdlv5+GOUaekosw26+BQbueLk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ycKiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIoJez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSr2eoSVez1CSwMiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERMP3mZ/t77zR5L7/7e+80eS+/+3vvNHkvv/t77zR5L7/7e+80eS+/+3vvNHkvv/t77zR5L7/7e+80eS+/+3vvNHkvv/t77zR5L7/7e+80eS+/9JD+xR0VBFVxW0WNFthd4oGKZioIquK2ixotsLvFAxTMVBFVxW0WNFthd4oGKZioIquK2ixotsLvFAxTMVBFVxW0WNFthd4oGKa6IiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERETjB/PvnVXZb72ekosq0k09JD4QpJZTuvghROYbde+oosw21k9JRZVpJp6SHwhSSyndfBCicw2699RRZhtrJ6SiyrSTT0kPhCkllO6+CFE5ht176iizDbWT0lFlWkMYai8XRHXTWn6KUIdZZofocX51k5DehvEfe0gCyG71OLR+nCfvPktY8R0e89UZDxD13z1F4uiOumtP0UoQ6yzQ/Q4vzrJyG9DeI+mm+rHiHWTbYCrJtsBVk22AqybbAVZNtgKsm2wFWTbYCrJtsBVk22AqybbAVZNtgKsm2wFWTbYCrJtsBVk22AqybbAVZNtgC33Yr1lNbxfkFhmUzmk1y24PMa3i/ILDMpnNJrltweY1vF+QWGZTOaTXLbg8xreL8gsMymc0muW3B5jW8X5BYZlM5pNctuDzGt4vyCwzKZzSa5bcHmNbxfkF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L8e41FQvlMZHAOl+PcaioXymMjgHS/HuNRUL5TGRwDpfj3GoqF8pjI4B0vx7jUVC+UxkcA6X49xqKhfKYyOAdL8e40SEIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERE4kYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgUYFGBRgkKW9o/RHWTbYCrJtsBVk22AqybbAVZNtgKsm2wFWTbYCrJtsBVk22AqybbAVZNtgKsm2wFWTbYCrJtsBVk22AqybbAVZNtd4LXpC7vojaVKN32YeJNjoQaC1fglCpRu+zDxJsdCDQWr8EoVKN32YeJNjoQaC1fglCpRu+zDxJsdCDQWr8EoVKN32Yb5ERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZSapBqr0ztZ71qyhJQ191wHhrq9dOdOXhnaz3rVlCShr7rgPDXV66c6cvDO1nvWrKElDX3XAeGur10505eGdrPetWUJKGvuuA8NdXrpzpy8M7We9asvVEQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGRRSEREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIihIvEffeaPJff/b33mjyX3/2995o8l9/9vfeaPJff/b33mjyX3/2995o8l9/9vfeaPJff/b33mjyX3/2995o8l9/9vfeaPJff/b33mjyX3/298giIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERDIiIiIZERERLZEQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGREREQyIiIiGRUJizgsSK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK5CuQrkK6QIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREO30JKvZ6hOdZZe5nqE51ll7meoTnWWXuZ6hOdZZe5nqE51ll7meoTnWWXuZ6hOdZZe5nqE51ll7meoTnWWXuZ6hOdZZe5nqE51ll7meoTnWWXuZ6hOdZZe5nqE54YhEREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIiIhkREREMiIoNbHPnWxE2OhBoLV+CUKlG77MPEmx0INBavwShUo3fZh4k2OhBoLV+CUKlG77MPEmx0INBavwShUo3fZh4k2OhBoLV93mOZoEY5mikqyxLONa4bsPbCMYzRSVZYlnGtcN2HthGMZopKssSzjWuG7D2wjGM0UlWWJZxrXDdh7YRjGaKSrLEs41rhuw9sIxjNFJVli8ogWS7Xi5OQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D32ych77ZOQ99snIe+2TkPfbJyHvtk5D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"

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/webp;base64,{background_image}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    /* Make page text white */
    .stApp, .stApp p, .stApp span, .stApp label,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
    .stApp div, .stApp li, .stApp .stMarkdown,
    .stApp [data-testid="stHeader"] {{
        color: black !important;
    }}

    /* Calculator numbers and numeric input values */
    .stApp input[type="number"],
    .stApp input[type="number"] + div,
    .stApp [data-testid="stNumberInput"] input {{
        color: black !important;
        -webkit-text-fill-color: black !important;
    }}

    /* Calculator result/output numbers */
    .stApp [data-testid="stMetricValue"],
    .stApp [data-testid="stMetricValue"] *,
    .stApp [data-testid="stMetricLabel"] {{
        color: black !important;
        -webkit-text-fill-color: black !important;
    }}



    /* Remove the white Streamlit bar above the app background */
    header[data-testid="stHeader"] {{
        display: none !important;
    }}

    [data-testid="stToolbar"] {{
        display: none !important;
    }}

    .stAppViewContainer {{
        padding-top: 0 !important;
    }}

    /* Floating back-to-menu button */
    html {{
        scroll-behavior: smooth;
    }}

    .back-menu-btn {{
        position: fixed;
        right: 24px;
        bottom: 24px;
        z-index: 9999;
        display: inline-block;
        padding: 10px 16px;
        border: 2px solid #000;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.94);
        color: #000 !important;
        text-decoration: none !important;
        font-weight: 700;
        box-shadow: 0 4px 12px rgba(0,0,0,0.18);
        transition: transform 0.2s ease, background 0.2s ease, box-shadow 0.2s ease;
    }}

    .back-menu-btn:hover {{
        background: #fff;
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(0,0,0,0.22);
    }}

    /* Smooth section navigation */
    html {{
        scroll-behavior: smooth;
    }}

    .back-to-menu {{
        display: inline-block;
        margin: 8px 0 18px 0;
        padding: 8px 14px;
        border: 2px solid rgba(0, 0, 0, 0.8);
        border-radius: 10px;
        background: rgba(255, 255, 255, 0.85);
        color: black !important;
        text-decoration: none !important;
        font-weight: 700;
        transition: all 0.2s ease;
    }}

    .back-to-menu:hover {{
        background: white;
        transform: translateY(-1px);
    }}

    /* Give anchor targets a little breathing room when scrolled to */
    [id="profile"], [id="calculator"], [id="grades"],
    [id="quiz-maker"], [id="guess-number"] {{
        scroll-margin-top: 90px;
    }}

    /* Easy section navigation menu */
    .student-menu {{
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        padding: 12px;
        margin: 12px 0 20px 0;
        border: 3px solid rgba(0, 0, 0, 0.85);
        border-radius: 16px;
        background: rgba(255, 255, 255, 0.72);
        position: sticky;
        top: 8px;
        z-index: 999;
        backdrop-filter: blur(8px);
    }}

    .student-menu a {{
        color: black !important;
        text-decoration: none !important;
        font-weight: 700;
        padding: 9px 14px;
        border: 2px solid rgba(0, 0, 0, 0.7);
        border-radius: 10px;
        background: rgba(255, 255, 255, 0.9);
        transition: transform 0.15s ease, background 0.15s ease;
    }}

    .student-menu a:hover {{
        background: white;
        transform: translateY(-1px);
    }}

    .calculator-display {{
        color: white !important;
        -webkit-text-fill-color: white !important;
    }}

    /* Main sections: calculator, grades, quiz, profile, etc. */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        border: 4px solid rgba(0, 0, 0, 0.9) !important;
        border-radius: 20px !important;
        background: rgba(0, 0, 0, 0.28) !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35) !important;
    }}

    /* Give section headings a clear framed appearance */
    .stApp h2, .stApp h3 {{
        text-shadow: 0 2px 5px rgba(0, 0, 0, 0.65);
    }}

    /* WHITE THEME: solid white page with black text and numbers */
    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {{
        background: #ffffff !important;
        background-image: none !important;
        color: #000000 !important;
    }}

    .stApp, .stApp *,
    .stApp p, .stApp span, .stApp label,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4,
    .stApp h5, .stApp h6, .stApp li,
    .stApp [data-testid="stMarkdownContainer"] {{
        color: #000000 !important;
    }}

    /* Inputs, select boxes, text areas, and displayed values */
    .stApp input, .stApp textarea,
    .stApp [data-baseweb="select"] *,
    .stApp [data-testid="stNumberInput"] *,
    .stApp [data-testid="stTextInput"] *,
    .stApp [data-testid="stTextArea"] *,
    .stApp [data-testid="stMetricValue"],
    .stApp [data-testid="stMetricLabel"] {{
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        background-color: #ffffff !important;
    }}

    .stApp input::placeholder,
    .stApp textarea::placeholder {{
        color: #555555 !important;
        -webkit-text-fill-color: #555555 !important;
    }}

    /* Calculator display */
    .calculator-display {{
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        background: #ffffff !important;
    }}

    /* White section panels and navigation */
    div[data-testid="stVerticalBlockBorderWrapper"],
    .student-menu {{
        background: #ffffff !important;
        color: #000000 !important;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.10) !important;
    }}

    .student-menu a,
    .back-to-menu,
    .back-menu-btn {{
        background: #ffffff !important;
        color: #000000 !important;
        border-color: #000000 !important;
    }}

    /* Keep buttons readable */
    .stApp button,
    .stApp button *,
    .stApp [data-testid="stBaseButton-secondary"],
    .stApp [data-testid="stBaseButton-primary"] {{
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
    }}

    .stApp::before {{
        content: none !important;
        display: none !important;
    }}

    /* Make every bordered Streamlit section clearly black */
    div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stExpander"],
    [data-testid="stPopover"],
    .student-menu {{
        border: 3px solid #000000 !important;
        border-color: #000000 !important;
        border-style: solid !important;
        border-radius: 16px !important;
    }}

    /* Keep nested section outlines black as well */
    div[data-testid="stVerticalBlockBorderWrapper"] > div {{
        border-color: #000000 !important;
    }}
    
    /* =====================================================
       SOFT, EYE-FRIENDLY THEME
       Warm light background, gentle borders, dark-slate text
       ===================================================== */
    :root {{
        color-scheme: light;
    }}

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stMainBlockContainer"] {{
        background: #F3F5F9 !important;
        background-image: none !important;
        color: #293241 !important;
    }}

    .stApp,
    .stApp p,
    .stApp span,
    .stApp label,
    .stApp li,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4,
    .stApp h5,
    .stApp h6,
    .stApp [data-testid="stMarkdownContainer"] {{
        color: #293241 !important;
        text-shadow: none !important;
    }}

    /* Comfortable section cards */
    div[data-testid="stVerticalBlockBorderWrapper"],
    div[data-testid="stExpander"],
    [data-testid="stPopover"] {{
        background: #FFFFFF !important;
        border: 1px solid #DCE2EB !important;
        border-radius: 16px !important;
        box-shadow: 0 3px 12px rgba(39, 52, 73, 0.06) !important;
    }}

    /* Main navigation */
    .student-menu {{
        background: rgba(255, 255, 255, 0.96) !important;
        border: 1px solid #DCE2EB !important;
        border-radius: 16px !important;
        box-shadow: 0 3px 12px rgba(39, 52, 73, 0.06) !important;
        backdrop-filter: blur(10px);
    }}

    .student-menu a,
    .back-to-menu,
    .back-menu-btn {{
        color: #39465B !important;
        background: #F0F2FA !important;
        border: 1px solid #D7DCEF !important;
        border-radius: 10px !important;
        box-shadow: none !important;
        text-decoration: none !important;
    }}

    .student-menu a:hover,
    .back-to-menu:hover,
    .back-menu-btn:hover {{
        background: #E7EAF7 !important;
        border-color: #BFC8E2 !important;
        transform: translateY(-1px);
    }}

    /* Inputs and dropdowns */
    .stApp input,
    .stApp textarea,
    .stApp [data-baseweb="select"] > div,
    .stApp [data-testid="stNumberInput"] button {{
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
        background: #FBFCFE !important;
        border-color: #D6DDE8 !important;
        border-radius: 9px !important;
    }}

    .stApp input::placeholder,
    .stApp textarea::placeholder {{
        color: #8993A3 !important;
        -webkit-text-fill-color: #8993A3 !important;
    }}

    /* Result values and calculator display */
    .stApp [data-testid="stMetricValue"],
    .stApp [data-testid="stMetricLabel"],
    .stApp [data-testid="stMetricValue"] *,
    .calculator-display {{
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
    }}

    .calculator-display {{
        background: #F7F8FC !important;
        border: 1px solid #E0E5EF !important;
        border-radius: 12px !important;
    }}

    /* Calm lavender buttons with clear contrast */
    .stApp button {{
        border-radius: 11px !important;
        font-weight: 600 !important;
        transition: background 0.15s ease, border-color 0.15s ease,
                    transform 0.15s ease !important;
    }}

    .stApp [data-testid="stBaseButton-primary"],
    .stApp button[kind="primary"] {{
        background: #6558A6 !important;
        border: 1px solid #6558A6 !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        box-shadow: 0 3px 8px rgba(82, 69, 145, 0.18) !important;
    }}

    .stApp [data-testid="stBaseButton-primary"] *,
    .stApp button[kind="primary"] * {{
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }}

    .stApp [data-testid="stBaseButton-primary"]:hover,
    .stApp button[kind="primary"]:hover {{
        background: #51458F !important;
        border-color: #51458F !important;
        transform: translateY(-1px);
    }}

    .stApp [data-testid="stBaseButton-secondary"],
    .stApp button[kind="secondary"] {{
        background: #EAE8F5 !important;
        border: 1px solid #D5D0EA !important;
        color: #40395F !important;
        -webkit-text-fill-color: #40395F !important;
    }}

    .stApp [data-testid="stBaseButton-secondary"] *,
    .stApp button[kind="secondary"] * {{
        color: #40395F !important;
        -webkit-text-fill-color: #40395F !important;
    }}

    .stApp [data-testid="stBaseButton-secondary"]:hover,
    .stApp button[kind="secondary"]:hover {{
        background: #DDD9EF !important;
        border-color: #BEB6DE !important;
    }}

    /* Muted helper text and dividers */
    .stApp small,
    .stApp [data-testid="stCaptionContainer"] {{
        color: #687487 !important;
    }}

    .stApp hr {{
        border-color: #E1E5ED !important;
    }}

    header[data-testid="stHeader"] {{
        background: transparent !important;
    }}

    
    /* Gentle checkbox styling: muted lavender, never neon */
    .stApp [data-testid="stCheckbox"] label {{
        color: #39465B !important;
    }}

    .stApp [data-testid="stCheckbox"] [role="checkbox"] {{
        background-color: #F0EFF6 !important;
        border: 1.5px solid #AAA5BE !important;
        border-radius: 5px !important;
        box-shadow: none !important;
    }}

    .stApp [data-testid="stCheckbox"] [role="checkbox"][aria-checked="true"] {{
        background-color: #81799F !important;
        border-color: #81799F !important;
    }}

    .stApp [data-testid="stCheckbox"] [role="checkbox"] svg {{
        color: #FFFFFF !important;
        fill: none !important;
    }}

    .stApp [data-testid="stCheckbox"] [role="checkbox"]:focus {{
        box-shadow: 0 0 0 2px rgba(129, 121, 159, 0.18) !important;
    }}

    .stApp [data-testid="stCheckbox"] [role="checkbox"]:hover {{
        border-color: #81799F !important;
    }}

    /* FINAL CONTRAST FIX: prevent dark text from sitting on dark surfaces */
    .stApp,
    .stApp p, .stApp span, .stApp label, .stApp li,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
    .stApp [data-testid="stMarkdownContainer"],
    .stApp [data-testid="stCaptionContainer"],
    .stApp [data-testid="stMetricLabel"],
    .stApp [data-testid="stMetricValue"],
    .stApp [data-testid="stDataFrame"],
    .stApp [data-testid="stTable"] {{
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
        text-shadow: none !important;
    }}

    /* Keep content panels light so dark text is always readable */
    .stApp [data-testid="stVerticalBlockBorderWrapper"],
    .stApp [data-testid="stExpander"],
    .stApp [data-testid="stPopover"],
    .stApp [data-testid="stDataFrame"],
    .stApp [data-testid="stTable"] {{
        background-color: rgba(255, 255, 255, 0.97) !important;
        color: #293241 !important;
        border-color: #DCE2EB !important;
    }}

    /* Inputs retain dark text on their light input backgrounds */
    .stApp input, .stApp textarea,
    .stApp [data-baseweb="select"] *,
    .stApp [data-testid="stNumberInput"] *,
    .stApp [data-testid="stTextInput"] *,
    .stApp [data-testid="stTextArea"] * {{
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
    }}

    /* Preserve white text on primary buttons */
    .stApp [data-testid="stBaseButton-primary"],
    .stApp [data-testid="stBaseButton-primary"] *,
    .stApp button[kind="primary"],
    .stApp button[kind="primary"] * {{
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }}


    /* FINAL FIX FOR TODO + MONEY DASHBOARD CONTRAST */
    /* Date fields were inheriting a dark background with dark text. */
    .stApp input[type="date"],
    .stApp [data-testid="stDateInput"] input,
    .stApp [data-testid="stDateInput"] input[type="text"] {{
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
        border: 1px solid #D6DDE8 !important;
        opacity: 1 !important;
    }}

    .stApp input[type="date"]::-webkit-datetime-edit,
    .stApp input[type="date"]::-webkit-datetime-edit-fields-wrapper,
    .stApp input[type="date"]::-webkit-datetime-edit-text,
    .stApp input[type="date"]::-webkit-datetime-edit-month-field,
    .stApp input[type="date"]::-webkit-datetime-edit-day-field,
    .stApp input[type="date"]::-webkit-datetime-edit-year-field {{
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
    }}

    .stApp input[type="date"]::-webkit-calendar-picker-indicator {{
        opacity: 0.8 !important;
        filter: none !important;
    }}

    /* Make regular action buttons light with dark readable labels. */
    .stApp [data-testid="stBaseButton-secondary"],
    .stApp button[kind="secondary"],
    .stApp [data-testid="stBaseButton-secondary"] *,
    .stApp button[kind="secondary"] * {{
        background-color: #EAE8F5 !important;
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
        border-color: #D5D0EA !important;
        opacity: 1 !important;
    }}

    /* Expander title bars stay light instead of using a dark header. */
    .stApp [data-testid="stExpander"] details,
    .stApp [data-testid="stExpander"] summary,
    .stApp [data-testid="stExpander"] summary:hover,
    .stApp [data-testid="stExpander"] summary span,
    .stApp [data-testid="stExpander"] summary p {{
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        color: #293241 !important;
        -webkit-text-fill-color: #293241 !important;
        opacity: 1 !important;
    }}

    .stApp [data-testid="stExpander"] svg {{
        color: #293241 !important;
        fill: #293241 !important;
    }}

    /* Keep primary buttons visibly distinct with white text. */
    .stApp [data-testid="stBaseButton-primary"],
    .stApp [data-testid="stBaseButton-primary"] *,
    .stApp button[kind="primary"],
    .stApp button[kind="primary"] * {{
        background-color: #6558A6 !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        border-color: #6558A6 !important;
        opacity: 1 !important;
    }}

    /* LAST OVERRIDE: high-contrast To-Do and Money Dashboard controls */
    /* Keep labels and helper text dark on the white form/panel surfaces. */
    .stApp [data-testid="stVerticalBlockBorderWrapper"] label,
    .stApp [data-testid="stVerticalBlockBorderWrapper"] label *,
    .stApp [data-testid="stForm"] label,
    .stApp [data-testid="stForm"] label *,
    .stApp [data-testid="stExpander"] summary,
    .stApp [data-testid="stExpander"] summary *,
    .stApp [data-testid="stExpander"] summary p,
    .stApp [data-testid="stExpander"] summary span {{
        color: #202938 !important;
        -webkit-text-fill-color: #202938 !important;
        opacity: 1 !important;
        text-shadow: none !important;
    }}

    /* Streamlit form submit buttons: light lavender with dark, visible text. */
    .stApp [data-testid="stFormSubmitButton"] button,
    .stApp [data-testid="stFormSubmitButton"] button *,
    .stApp [data-testid="stBaseButton-secondary"],
    .stApp [data-testid="stBaseButton-secondary"] * {{
        background: #E9E5F5 !important;
        background-color: #E9E5F5 !important;
        color: #25213A !important;
        -webkit-text-fill-color: #25213A !important;
        border: 1px solid #BDB4DC !important;
        opacity: 1 !important;
        text-shadow: none !important;
    }}

    /* Date widgets: force a light native control and dark date digits. */
    .stApp [data-testid="stDateInput"],
    .stApp [data-testid="stDateInput"] > div,
    .stApp [data-testid="stDateInput"] [data-baseweb="input"],
    .stApp [data-testid="stDateInput"] input,
    .stApp input[type="date"] {{
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        color: #202938 !important;
        -webkit-text-fill-color: #202938 !important;
        color-scheme: light !important;
        opacity: 1 !important;
        text-shadow: none !important;
    }}

    .stApp input[type="date"]::-webkit-datetime-edit,
    .stApp input[type="date"]::-webkit-datetime-edit-fields-wrapper,
    .stApp input[type="date"]::-webkit-datetime-edit-text,
    .stApp input[type="date"]::-webkit-datetime-edit-month-field,
    .stApp input[type="date"]::-webkit-datetime-edit-day-field,
    .stApp input[type="date"]::-webkit-datetime-edit-year-field {{
        color: #202938 !important;
        -webkit-text-fill-color: #202938 !important;
        opacity: 1 !important;
    }}

    /* Make input values readable, including number fields. */
    .stApp [data-testid="stForm"] input,
    .stApp [data-testid="stForm"] textarea,
    .stApp [data-testid="stForm"] [data-baseweb="select"] *,
    .stApp [data-testid="stNumberInput"] input {{
        background-color: #FFFFFF !important;
        color: #202938 !important;
        -webkit-text-fill-color: #202938 !important;
        opacity: 1 !important;
    }}

    /* FINAL OVERRIDES FOR TO-DO + MONEY INPUTS (Streamlit BaseWeb controls) */
    .stApp [data-testid="stDateInput"] [data-baseweb="input"],
    .stApp [data-testid="stDateInput"] [data-baseweb="input"] > div,
    .stApp [data-testid="stDateInput"] input,
    .stApp [data-testid="stDateInput"] input:hover,
    .stApp [data-testid="stDateInput"] input:focus {{
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        color: #202938 !important;
        -webkit-text-fill-color: #202938 !important;
        border-color: #AEB8C8 !important;
        opacity: 1 !important;
        color-scheme: light !important;
        box-shadow: none !important;
    }}
    .stApp [data-testid="stDateInput"] svg,
    .stApp [data-testid="stDateInput"] button {{
        color: #202938 !important;
        fill: #202938 !important;
        background: #FFFFFF !important;
    }}
    .stApp [data-testid="stFormSubmitButton"] button,
    .stApp [data-testid="stFormSubmitButton"] button p,
    .stApp [data-testid="stFormSubmitButton"] button span,
    .stApp [data-testid="stFormSubmitButton"] button div {{
        background: #6558A6 !important;
        background-color: #6558A6 !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        border: 1px solid #51458F !important;
        opacity: 1 !important;
        font-weight: 700 !important;
        text-shadow: none !important;
    }}
    .stApp [data-testid="stFormSubmitButton"] button:hover {{
        background: #51458F !important;
    }}
    /* Light table surfaces and dark table text */
    .money-light-table {{
        width: 100%; border-collapse: collapse; background: #FFFFFF;
        color: #202938; border: 1px solid #D6DDE8; border-radius: 10px;
        overflow: hidden; margin: 0.4rem 0 1rem 0;
    }}
    .money-light-table th {{
        background: #EAE8F5; color: #25213A; text-align: left;
        padding: 11px 12px; border-bottom: 1px solid #D6DDE8;
    }}
    .money-light-table td {{
        background: #FFFFFF; color: #202938; padding: 10px 12px;
        border-bottom: 1px solid #E5E9F0;
    }}
    .money-light-table tr:last-child td {{ border-bottom: none; }}

    </style>
    """,
    unsafe_allow_html=True
)

st.title("🎓 My Student App")
st.write("Profile, to-do list, money dashboard, calculator, grades, and quiz maker")


st.markdown(
    """
    <nav id="student-menu" class="student-menu" aria-label="Student app sections">
        <a href="#profile">👤 Profile</a>
        <a href="#todo">✅ To-Do List</a>
        <a href="#money">💰 Money Dashboard</a>
        <a href="#calculator">🧮 Calculator</a>
        <a href="#grades">📚 Grades</a>
        <a href="#quiz-maker">📝 Quiz Maker</a>
        <a href="#guess-number">🎯 Guess Number</a>
    </nav>
    """,
    unsafe_allow_html=True
)

st.markdown(
    '<a class="back-menu-btn" href="#student-menu" aria-label="Back to menu">↑ Back to Menu</a>',
    unsafe_allow_html=True
)

# ============================================================
# TO-DO LIST
# ============================================================

st.markdown('<div id="todo"></div>', unsafe_allow_html=True)
st.divider()
with st.container(border=True):
    st.header("✅ My To-Do List")
    st.write("Add tasks, mark them as complete, and track your progress.")

    if "todo_tasks" not in st.session_state:
        st.session_state.todo_tasks = []

    with st.form("add_todo_form", clear_on_submit=True):
        task_text = st.text_input("New task", placeholder="Example: Finish math homework")
        task_due = st.date_input("Due date")
        add_task = st.form_submit_button("➕ Add Task", use_container_width=True, type="primary")

        if add_task:
            if task_text.strip():
                st.session_state.todo_tasks.append({
                    "task": task_text.strip(),
                    "due": task_due.strftime("%d %b %Y"),
                    "done": False
                })
                st.rerun()
            else:
                st.warning("Please enter a task first.")

    total_tasks = len(st.session_state.todo_tasks)
    completed_tasks = sum(1 for task in st.session_state.todo_tasks if task["done"])
    progress = completed_tasks / total_tasks if total_tasks else 0

    st.markdown("### Task Progress")
    st.progress(progress)
    st.write(f"**{completed_tasks} of {total_tasks} tasks completed — {progress * 100:.0f}%**")

    if st.session_state.todo_tasks:
        for task_index, task in enumerate(st.session_state.todo_tasks):
            task_col, due_col, remove_col = st.columns([4, 1.5, 1])
            with task_col:
                updated_done = st.checkbox(
                    task["task"],
                    value=task["done"],
                    key=f"todo_done_{task_index}"
                )
                if updated_done != task["done"]:
                    st.session_state.todo_tasks[task_index]["done"] = updated_done
                    st.rerun()
            with due_col:
                st.caption(f"📅 {task['due']}")
            with remove_col:
                if st.button("🗑️", key=f"todo_remove_{task_index}", help="Delete task"):
                    st.session_state.todo_tasks.pop(task_index)
                    st.rerun()
    else:
        st.info("Your task list is empty. Add your first task above.")


def create_money_excel(transactions):
    """Create a real .xlsx workbook using only Python's standard library."""
    columns = ["Date", "Description", "Type", "Income (Rp)", "Expense (Rp)"]
    total_income = sum(int(item.get("Income (Rp)", 0) or 0) for item in transactions)
    total_expenses = sum(int(item.get("Expense (Rp)", 0) or 0) for item in transactions)
    balance = total_income - total_expenses

    def column_letter(number):
        result = ""
        while number:
            number, remainder = divmod(number - 1, 26)
            result = chr(65 + remainder) + result
        return result

    def make_sheet(rows):
        xml_rows = []
        for row_number, row in enumerate(rows, start=1):
            cells = []
            for col_number, value in enumerate(row, start=1):
                ref = f"{column_letter(col_number)}{row_number}"
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    cells.append(f'<c r="{ref}"><v>{value}</v></c>')
                else:
                    safe_value = escape("" if value is None else str(value))
                    cells.append(f'<c r="{ref}" t="inlineStr"><is><t xml:space="preserve">{safe_value}</t></is></c>')
            xml_rows.append(f'<row r="{row_number}">' + "".join(cells) + "</row>")
        last_col = column_letter(max((len(row) for row in rows), default=1))
        last_row = max(len(rows), 1)
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
                f'<dimension ref="A1:{last_col}{last_row}"/>'
                '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>'
                '<sheetFormatPr defaultRowHeight="18"/><sheetData>' + "".join(xml_rows) +
                '</sheetData><autoFilter ref="A1:' + last_col + str(last_row) + '"/>'
                '</worksheet>')

    history_rows = [columns]
    for item in reversed(transactions):
        history_rows.append([item.get(col, 0 if col in ("Income (Rp)", "Expense (Rp)") else "") for col in columns])
    summary_rows = [
        ["Description", "Amount (Rp)"],
        ["Total allowance / income", total_income],
        ["Total expenses", total_expenses],
        ["Remaining balance", balance],
    ]

    output = BytesIO()
    with ZipFile(output, "w", ZIP_DEFLATED) as workbook:
        workbook.writestr("[Content_Types].xml", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
</Types>''')
        workbook.writestr("_rels/.rels", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>''')
        workbook.writestr("xl/workbook.xml", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets><sheet name="Transaction History" sheetId="1" r:id="rId1"/><sheet name="Money Summary" sheetId="2" r:id="rId2"/></sheets>
</workbook>''')
        workbook.writestr("xl/_rels/workbook.xml.rels", '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>
</Relationships>''')
        workbook.writestr("xl/worksheets/sheet1.xml", make_sheet(history_rows))
        workbook.writestr("xl/worksheets/sheet2.xml", make_sheet(summary_rows))
    output.seek(0)
    return output.getvalue()


# ============================================================
# MONEY DASHBOARD
# ============================================================

def show_money_table(rows, columns):
    """Render a high-contrast light HTML table instead of a dark dataframe."""
    import html
    header = "".join(f"<th>{html.escape(str(col))}</th>" for col in columns)
    body_rows = []
    for row in rows:
        cells = "".join(f"<td>{html.escape(str(row.get(col, '')))}</td>" for col in columns)
        body_rows.append(f"<tr>{cells}</tr>")
    body = "".join(body_rows) if body_rows else f'<tr><td colspan="{len(columns)}">No records yet</td></tr>'
    st.markdown(
        f'<table class="money-light-table"><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table>',
        unsafe_allow_html=True
    )

st.markdown('<div id="money"></div>', unsafe_allow_html=True)
st.divider()
with st.container(border=True):
    st.header("💰 Money Dashboard")
    st.write("Record your allowance and expenses in Indonesian Rupiah (Rp).")

    if "money_transactions" not in st.session_state:
        st.session_state.money_transactions = []

    with st.expander("➕ Add Allowance / Income", expanded=True):
        with st.form("allowance_form", clear_on_submit=True):
            allowance_source = st.text_input(
                "Allowance source",
                placeholder="Example: Weekly allowance"
            )
            allowance_amount = st.number_input(
                "Amount (Rp)",
                min_value=0,
                value=0,
                step=1000,
                key="allowance_amount"
            )
            allowance_date = st.date_input("Date received", key="allowance_date")
            allowance_submit = st.form_submit_button(
                "Add Allowance",
                use_container_width=True,
                type="primary"
            )
            if allowance_submit:
                if allowance_source.strip() and allowance_amount > 0:
                    st.session_state.money_transactions.append({
                        "Date": allowance_date.strftime("%d %b %Y"),
                        "Description": allowance_source.strip(),
                        "Type": "Allowance",
                        "Income (Rp)": int(allowance_amount),
                        "Expense (Rp)": 0
                    })
                    st.success("Allowance added!")
                    st.rerun()
                else:
                    st.warning("Enter a source and an amount greater than Rp 0.")

    with st.expander("➖ Add Expense"):
        with st.form("expense_form", clear_on_submit=True):
            expense_description = st.text_input(
                "What did you spend on?",
                placeholder="Example: Lunch"
            )
            expense_amount = st.number_input(
                "Expense amount (Rp)",
                min_value=0,
                value=0,
                step=1000,
                key="expense_amount"
            )
            expense_category = st.selectbox(
                "Category",
                ["Food", "Transport", "School", "Shopping", "Entertainment", "Other"]
            )
            expense_date = st.date_input("Date spent", key="expense_date")
            expense_submit = st.form_submit_button(
                "Add Expense",
                use_container_width=True,
                type="primary"
            )
            if expense_submit:
                if expense_description.strip() and expense_amount > 0:
                    st.session_state.money_transactions.append({
                        "Date": expense_date.strftime("%d %b %Y"),
                        "Description": f"{expense_description.strip()} ({expense_category})",
                        "Type": "Expense",
                        "Income (Rp)": 0,
                        "Expense (Rp)": int(expense_amount)
                    })
                    st.success("Expense recorded!")
                    st.rerun()
                else:
                    st.warning("Enter a description and an amount greater than Rp 0.")

    transactions = st.session_state.money_transactions
    total_income = sum(item["Income (Rp)"] for item in transactions)
    total_expenses = sum(item["Expense (Rp)"] for item in transactions)
    balance = total_income - total_expenses

    st.markdown("### 📊 Money Overview")
    dashboard_col1, dashboard_col2, dashboard_col3 = st.columns(3)
    dashboard_col1.metric("Total Allowance", f"Rp {total_income:,.0f}")
    dashboard_col2.metric("Total Expenses", f"Rp {total_expenses:,.0f}")
    dashboard_col3.metric("Current Balance", f"Rp {balance:,.0f}")

    st.markdown("### 📋 Money Dashboard Table")
    dashboard_rows = [
        {"Description": "Total allowance / income", "Amount (Rp)": total_income},
        {"Description": "Total expenses", "Amount (Rp)": total_expenses},
        {"Description": "Remaining balance", "Amount (Rp)": balance}
    ]
    show_money_table(dashboard_rows, ["Description", "Amount (Rp)"])

    st.markdown("### 🧾 Transaction History")
    if transactions:
        history = list(reversed(transactions))
        show_money_table(history, ["Date", "Description", "Type", "Income (Rp)", "Expense (Rp)"])

        if st.button("🗑️ Clear Transaction History", key="clear_money_history"):
            st.session_state.money_transactions = []
            st.rerun()
    else:
        st.info("No transactions yet. Add an allowance or expense to get started.")

    # Always show the Excel download control, even before the first transaction.
    excel_file = create_money_excel(transactions)
    st.download_button(
        label="📥 Save Transactions to Excel",
        data=excel_file,
        file_name="money_transactions.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="download_money_excel",
        type="primary",
        use_container_width=True,
        help="Download your transaction history and money summary as an Excel workbook."
    )

    st.caption("Amounts are shown in Indonesian Rupiah (Rp). Records remain available during this app session.")


# ============================================================
# PROFILE
# ============================================================

st.markdown('<div id="profile"></div>', unsafe_allow_html=True)

with st.expander("👤 My Profile"):

    name = st.text_input("What is your name?")

    age = st.number_input(
        "How old are you?",
        min_value=1,
        max_value=100,
        value=13,
        step=1
    )

    school = st.text_input("What school do you go to?")

    favorite_subject = st.text_input(
        "What is your favorite subject?"
    )

    hobby = st.text_input("What is your favorite hobby?")

    if st.button("✨ Create My Profile"):

        if name and school and favorite_subject and hobby:

            st.success("Profile created successfully! 🎉")

            st.write(f"### Hello, {name}!")
            st.write(f"**Age:** {age}")
            st.write(f"**School:** {school}")
            st.write(f"**Favorite subject:** {favorite_subject}")
            st.write(f"**Favorite hobby:** {hobby}")

        else:

            st.warning("Please fill in all the profile fields.")


# ============================================================
# CALCULATOR
# ============================================================

st.markdown('<div id="calculator"></div>', unsafe_allow_html=True)
st.divider()
with st.container(border=True):
    st.header("🧮 Calculator")

# Calculator state
if "calc_display" not in st.session_state:
    st.session_state.calc_display = "0"

if "calc_first" not in st.session_state:
    st.session_state.calc_first = None

if "calc_operator" not in st.session_state:
    st.session_state.calc_operator = None

if "calc_new_number" not in st.session_state:
    st.session_state.calc_new_number = True


def format_calc_result(result):
    """Format calculator results without unnecessary .0."""
    if result == int(result):
        return str(int(result))
    return str(round(result, 10))


def calculator_press(value):
    """Handle every calculator button press."""
    display = st.session_state.calc_display

    # Numbers
    if value.isdigit():
        if (
            st.session_state.calc_new_number
            or display == "0"
            or display == "Error"
        ):
            st.session_state.calc_display = value
        else:
            st.session_state.calc_display += value

        st.session_state.calc_new_number = False
        return

    # Decimal point
    if value == ".":
        if display == "Error" or st.session_state.calc_new_number:
            st.session_state.calc_display = "0."
            st.session_state.calc_new_number = False
        elif "." not in display:
            st.session_state.calc_display += "."
        return

    # Clear
    if value == "C":
        st.session_state.calc_display = "0"
        st.session_state.calc_first = None
        st.session_state.calc_operator = None
        st.session_state.calc_new_number = True
        return

    # Operators
    if value in ["+", "-", "×", "÷"]:
        try:
            current = float(st.session_state.calc_display)

            # If there is already an operation waiting, calculate it first.
            if (
                st.session_state.calc_first is not None
                and st.session_state.calc_operator is not None
                and not st.session_state.calc_new_number
            ):
                first = st.session_state.calc_first
                operator = st.session_state.calc_operator

                if operator == "+":
                    current = first + current
                elif operator == "-":
                    current = first - current
                elif operator == "×":
                    current = first * current
                elif operator == "÷":
                    if current == 0:
                        st.session_state.calc_display = "Error"
                        st.session_state.calc_first = None
                        st.session_state.calc_operator = None
                        st.session_state.calc_new_number = True
                        return
                    current = first / current

                st.session_state.calc_display = format_calc_result(current)

            st.session_state.calc_first = float(st.session_state.calc_display)
            st.session_state.calc_operator = value
            st.session_state.calc_new_number = True

        except (ValueError, TypeError):
            st.session_state.calc_display = "Error"
            st.session_state.calc_first = None
            st.session_state.calc_operator = None
            st.session_state.calc_new_number = True

        return

    # Equals
    if value == "=":
        if (
            st.session_state.calc_first is None
            or st.session_state.calc_operator is None
        ):
            return

        try:
            first = st.session_state.calc_first
            second = float(st.session_state.calc_display)
            operator = st.session_state.calc_operator

            if operator == "+":
                result = first + second
            elif operator == "-":
                result = first - second
            elif operator == "×":
                result = first * second
            elif operator == "÷":
                if second == 0:
                    st.session_state.calc_display = "Error"
                    st.session_state.calc_first = None
                    st.session_state.calc_operator = None
                    st.session_state.calc_new_number = True
                    return
                result = first / second
            else:
                return

            st.session_state.calc_display = format_calc_result(result)
            st.session_state.calc_first = None
            st.session_state.calc_operator = None
            st.session_state.calc_new_number = True

        except (ValueError, TypeError):
            st.session_state.calc_display = "Error"
            st.session_state.calc_first = None
            st.session_state.calc_operator = None
            st.session_state.calc_new_number = True


# IMPORTANT:
# Use markdown for the display instead of a disabled text_input.
# This prevents Streamlit's widget state from overriding the calculator state.
st.markdown(
    f"""
    <div class="calculator-display" style="
        background:#1f2937;
        color:white !important;
        padding:16px;
        border-radius:10px;
        text-align:right;
        font-size:34px;
        font-weight:600;
        margin-bottom:12px;
        min-height:48px;
        white-space:nowrap;
    ">{st.session_state.calc_display}</div>
    """,
    unsafe_allow_html=True
)

calculator_rows = [
    ["C", "÷", "×", "-"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", "="],
    ["1", "2", "3", "."],
    ["0"]
]

for row_number, row in enumerate(calculator_rows):
    columns = st.columns(len(row))

    for column, button_value in zip(columns, row):
        with column:
            st.button(
                button_value,
                key=f"calculator_{row_number}_{button_value}",
                use_container_width=True,
                on_click=calculator_press,
                args=(button_value,)
            )


# ============================================================
# GRADE CALCULATOR
# ============================================================

st.markdown('<div id="grades"></div>', unsafe_allow_html=True)
st.divider()
with st.container(border=True):
    st.header("📚 Grade Calculator")

st.write("Add as many subjects as you want.")

if "subjects" not in st.session_state:

    st.session_state.subjects = [
        {"name": "Mathematics", "grade": 0.0},
        {"name": "Science", "grade": 0.0},
        {"name": "English", "grade": 0.0}
    ]


def add_subject():

    number = len(st.session_state.subjects) + 1

    st.session_state.subjects.append(
        {
            "name": f"Subject {number}",
            "grade": 0.0
        }
    )


def remove_subject():

    if len(st.session_state.subjects) > 1:

        st.session_state.subjects.pop()


def get_grade(score):

    if score >= 90:
        return "A", 4.0

    elif score >= 80:
        return "B", 3.0

    elif score >= 70:
        return "C", 2.0

    elif score >= 60:
        return "D", 1.0

    else:
        return "F", 0.0


for index, subject in enumerate(st.session_state.subjects):

    with st.container(border=True):

        col1, col2 = st.columns([2.5, 1])

        with col1:

            st.session_state.subjects[index]["name"] = st.text_input(
                "Subject",
                value=subject["name"],
                key=f"grade_subject_{index}"
            )

        with col2:

            st.session_state.subjects[index]["grade"] = st.number_input(
                "Grade %",
                min_value=0.0,
                max_value=100.0,
                value=float(subject["grade"]),
                step=0.5,
                key=f"grade_value_{index}"
            )


col1, col2 = st.columns(2)

with col1:

    st.button(
        "➕ Add Subject",
        use_container_width=True,
        on_click=add_subject,
        key="add_subject"
    )

with col2:

    st.button(
        "➖ Remove Subject",
        use_container_width=True,
        on_click=remove_subject,
        disabled=len(st.session_state.subjects) <= 1,
        key="remove_subject"
    )


if st.button(
    "📊 Calculate Results",
    type="primary",
    use_container_width=True,
    key="calculate_grades"
):

    grades = [
        float(subject["grade"])
        for subject in st.session_state.subjects
    ]

    average = sum(grades) / len(grades)

    overall_letter, _ = get_grade(average)

    gpas = [
        get_grade(grade)[1]
        for grade in grades
    ]

    gpa = sum(gpas) / len(gpas)

    st.subheader("📈 Your Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Percentage", f"{average:.1f}%")

    with col2:
        st.metric("GPA", f"{gpa:.2f}")

    with col3:
        st.metric("Overall Grade", overall_letter)

    st.write("### 📋 Subject Breakdown")

    for subject in st.session_state.subjects:

        subject_name = (
            subject["name"].strip()
            or "Unnamed Subject"
        )

        grade = float(subject["grade"])

        letter, points = get_grade(grade)

        st.write(
            f"**{subject_name}** — "
            f"{grade:.1f}% — "
            f"**{letter}** · {points:.1f}"
        )


# ============================================================
# QUIZ MAKER
# ============================================================

st.markdown('<div id="quiz-maker"></div>', unsafe_allow_html=True)
st.divider()
with st.container(border=True):
    st.header("📝 Quiz Maker")

st.write(
    "Create a multiple-choice quiz with "
    "between 1 and 20 questions."
)

if "quiz_questions" not in st.session_state:

    st.session_state.quiz_questions = [
        {
            "question": "",
            "a": "",
            "b": "",
            "c": "",
            "d": "",
            "correct": "A"
        }
    ]


def add_question():

    if len(st.session_state.quiz_questions) < 20:

        st.session_state.quiz_questions.append(
            {
                "question": "",
                "a": "",
                "b": "",
                "c": "",
                "d": "",
                "correct": "A"
            }
        )


def remove_question():

    if len(st.session_state.quiz_questions) > 1:

        st.session_state.quiz_questions.pop()


def reset_quiz():

    st.session_state.quiz_questions = [
        {
            "question": "",
            "a": "",
            "b": "",
            "c": "",
            "d": "",
            "correct": "A"
        }
    ]



with st.expander("🛠️ Create Your Quiz", expanded=True):

    st.write(
        f"### {len(st.session_state.quiz_questions)} / 20 Questions"
    )

    for index, question in enumerate(
        st.session_state.quiz_questions
    ):

        with st.container(border=True):

            st.markdown(
                f"### ❓ Question {index + 1}"
            )

            question["question"] = st.text_area(
                "Question",
                value=question["question"],
                placeholder="Example: What is 2 + 2?",
                key=f"question_text_{index}"
            )

            st.write("**Answer Choices**")

            question["a"] = st.text_input(
                "A",
                value=question["a"],
                key=f"answer_a_{index}"
            )

            question["b"] = st.text_input(
                "B",
                value=question["b"],
                key=f"answer_b_{index}"
            )

            question["c"] = st.text_input(
                "C",
                value=question["c"],
                key=f"answer_c_{index}"
            )

            question["d"] = st.text_input(
                "D",
                value=question["d"],
                key=f"answer_d_{index}"
            )

            question["correct"] = st.selectbox(
                "Correct Answer",
                ["A", "B", "C", "D"],
                index=["A", "B", "C", "D"].index(
                    question["correct"]
                ),
                key=f"correct_answer_{index}"
            )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.button(
            "➕ Add Question",
            use_container_width=True,
            on_click=add_question,
            disabled=len(st.session_state.quiz_questions) >= 20,
            key="add_question_button"
        )

    with col2:

        st.button(
            "➖ Remove Question",
            use_container_width=True,
            on_click=remove_question,
            disabled=len(st.session_state.quiz_questions) <= 1,
            key="remove_question_button"
        )

    with col3:

        st.button(
            "🔄 Reset Quiz",
            use_container_width=True,
            on_click=reset_quiz,
            key="reset_quiz_button"
        )



# ============================================================
# QUIZ TAKING + RESULTS
# ============================================================

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False

if "quiz_finished" not in st.session_state:
    st.session_state.quiz_finished = False

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}

if "show_quiz_result" not in st.session_state:
    st.session_state.show_quiz_result = False


def start_quiz():
    questions = st.session_state.quiz_questions
    incomplete = []

    for index, question in enumerate(questions):
        if not question["question"].strip():
            incomplete.append(index + 1)
        elif not all(question[key].strip() for key in ["a", "b", "c", "d"]):
            incomplete.append(index + 1)

    if incomplete:
        st.session_state.quiz_error = (
            "Please complete Question(s) "
            + ", ".join(map(str, incomplete))
            + " before starting the quiz."
        )
        return

    st.session_state.quiz_started = True
    st.session_state.quiz_finished = False
    st.session_state.quiz_score = 0
    st.session_state.quiz_answers = {}
    st.session_state.show_quiz_result = False
    st.session_state.quiz_error = ""


def submit_quiz():
    score = 0

    for index, question in enumerate(st.session_state.quiz_questions):
        answer = st.session_state.get(f"quiz_answer_{index}")
        st.session_state.quiz_answers[index] = answer

        if answer == question["correct"]:
            score += 1

    st.session_state.quiz_score = score
    st.session_state.quiz_finished = True
    st.session_state.show_quiz_result = True


def show_result():
    if st.session_state.quiz_finished:
        st.session_state.show_quiz_result = True
    else:
        st.session_state.quiz_error = "Complete the quiz first to see your result."


st.divider()
with st.container(border=True):
    st.subheader("🎯 Take Quiz")
    st.write("Start the quiz you created and check your score when you finish.")

    action_col1, action_col2 = st.columns(2)

    with action_col1:
        st.button(
            "▶️ Start Quiz",
            use_container_width=True,
            on_click=start_quiz,
            key="start_quiz_button"
        )

    with action_col2:
        st.button(
            "🏆 Show Result",
            use_container_width=True,
            on_click=show_result,
            key="show_result_button"
        )

    if st.session_state.get("quiz_error"):
        st.warning(st.session_state.quiz_error)


if st.session_state.quiz_started:

    st.markdown("### 📝 Quiz")
    st.write("Choose one answer for each question, then submit your quiz.")

    for index, question in enumerate(st.session_state.quiz_questions):
        st.markdown(f"**Question {index + 1}. {question['question']}**")

        options = {
            "A": question["a"],
            "B": question["b"],
            "C": question["c"],
            "D": question["d"]
        }

        previous_answer = st.session_state.quiz_answers.get(index, "A")
        previous_index = ["A", "B", "C", "D"].index(previous_answer) if previous_answer in ["A", "B", "C", "D"] else 0

        st.radio(
            "Answer",
            list(options.keys()),
            index=previous_index,
            format_func=lambda letter: f"{letter}. {options[letter]}",
            key=f"quiz_answer_{index}",
            label_visibility="collapsed"
        )

    st.button(
        "✅ Submit Quiz",
        use_container_width=True,
        on_click=submit_quiz,
        key="submit_quiz_button"
    )


if st.session_state.quiz_finished and st.session_state.show_quiz_result:

    total = len(st.session_state.quiz_questions)
    score = st.session_state.quiz_score
    percentage = (score / total * 100) if total else 0

    st.divider()
    with st.container(border=True):
        st.subheader("🏆 Quiz Result")
        st.metric("Score", f"{score} / {total}")
        st.progress(percentage / 100)
        st.write(f"**Percentage: {percentage:.1f}%**")

        if percentage >= 80:
            st.success("Great job! 🎉")
        elif percentage >= 60:
            st.info("Good effort! Keep practicing. 📚")
        else:
            st.warning("Keep practicing and try again! 💪")

        st.write("### Answer Review")
        for index, question in enumerate(st.session_state.quiz_questions):
            user_answer = st.session_state.quiz_answers.get(index)
            correct_answer = question["correct"]

            if user_answer == correct_answer:
                st.success(
                    f"Question {index + 1}: Correct — {correct_answer}. "
                    f"{question[correct_answer.lower()]}"
                )
            else:
                st.error(
                    f"Question {index + 1}: Your answer: {user_answer}. "
                    f"Correct answer: {correct_answer}. "
                    f"{question[correct_answer.lower()]}"
                )


# ============================================================
# GUESS THE NUMBER GAME
# ============================================================

st.markdown('<div id="guess-number"></div>', unsafe_allow_html=True)
st.divider()

if "number_game_status" not in st.session_state:
    st.session_state.number_game_status = "not_started"
if "number_game_secret" not in st.session_state:
    st.session_state.number_game_secret = None
if "number_game_min" not in st.session_state:
    st.session_state.number_game_min = 1
if "number_game_max" not in st.session_state:
    st.session_state.number_game_max = 10
if "number_game_attempts" not in st.session_state:
    st.session_state.number_game_attempts = 0
if "number_game_chances" not in st.session_state:
    st.session_state.number_game_chances = None
if "number_game_unlimited" not in st.session_state:
    st.session_state.number_game_unlimited = False
if "number_game_message" not in st.session_state:
    st.session_state.number_game_message = ""
if "number_game_history" not in st.session_state:
    st.session_state.number_game_history = []
if "number_game_round" not in st.session_state:
    st.session_state.number_game_round = 0


def start_number_game():
    """Start a new round using the selected difficulty and chance settings."""
    import random

    difficulty = st.session_state.get("number_difficulty", "Easy (1–10)")
    ranges = {
        "Easy (1–10)": (1, 10),
        "Normal (1–50)": (1, 50),
        "Medium (1–100)": (1, 100),
        "Hard (1–500)": (1, 500),
    }

    if difficulty == "Custom Range":
        low = int(st.session_state.get("number_custom_min", 1))
        high = int(st.session_state.get("number_custom_max", 100))
        if low >= high:
            st.session_state.number_game_status = "not_started"
            st.session_state.number_game_message = (
                "The maximum number must be greater than the minimum number."
            )
            return
    else:
        low, high = ranges[difficulty]

    unlimited = st.session_state.get("number_unlimited", False)
    chances = None if unlimited else int(
        st.session_state.get("number_chance_limit", 5)
    )

    st.session_state.number_game_min = low
    st.session_state.number_game_max = high
    st.session_state.number_game_secret = random.randint(low, high)
    st.session_state.number_game_attempts = 0
    st.session_state.number_game_chances = chances
    st.session_state.number_game_unlimited = unlimited
    st.session_state.number_game_history = []
    st.session_state.number_game_status = "playing"
    st.session_state.number_game_message = (
        f"I'm thinking of a number between {low} and {high}. Good luck!"
    )
    st.session_state.number_game_round += 1


def submit_number_guess(guess):
    """Check an explicitly submitted guess against the same secret number."""
    if st.session_state.number_game_status != "playing":
        return

    low = int(st.session_state.number_game_min)
    high = int(st.session_state.number_game_max)
    secret = int(st.session_state.number_game_secret)
    guess = int(guess)

    if not low <= guess <= high:
        st.session_state.number_game_message = (
            f"Please enter a number from {low} to {high}."
        )
        return

    st.session_state.number_game_attempts += 1
    st.session_state.number_game_history.append(guess)

    if guess == secret:
        st.session_state.number_game_status = "won"
        st.session_state.number_game_message = (
            f"🎉 Correct! The secret number was {secret}. "
            f"You guessed it in {st.session_state.number_game_attempts} "
            f"attempt(s)!"
        )
        return

    if guess < secret:
        hint = f"Your guess ({guess}) is LOWER than the secret number. Try a number greater than {guess}."
    else:
        hint = f"Your guess ({guess}) is HIGHER than the secret number. Try a number less than {guess}."

    if not st.session_state.number_game_unlimited:
        remaining = (
            int(st.session_state.number_game_chances)
            - st.session_state.number_game_attempts
        )
        if remaining <= 0:
            st.session_state.number_game_status = "lost"
            st.session_state.number_game_message = (
                f"Out of chances! The secret number was {secret}."
            )
            return
        st.session_state.number_game_message = (
            f"{hint} You have {remaining} chance(s) left."
        )
    else:
        st.session_state.number_game_message = (
            f"{hint} You have unlimited chances."
        )


def submit_number_guess_from_state(guess_widget_key):
    """Read the submitted form value in the callback, before the page reruns."""
    submitted_value = st.session_state.get(guess_widget_key)
    if submitted_value is not None:
        submit_number_guess(submitted_value)


with st.container(border=True):
    st.header("🎯 Guess the Number")
    st.write(
        "Choose a difficulty, set your chances, and try to guess "
        "the secret number!"
    )

    difficulty_options = [
        "Easy (1–10)",
        "Normal (1–50)",
        "Medium (1–100)",
        "Hard (1–500)",
        "Custom Range",
    ]

    settings_col1, settings_col2 = st.columns(2)
    with settings_col1:
        st.selectbox(
            "🎚️ Difficulty",
            difficulty_options,
            key="number_difficulty",
        )

    with settings_col2:
        st.checkbox(
            "♾️ Unlimited chances",
            key="number_unlimited",
            value=False,
        )

    if st.session_state.get("number_difficulty") == "Custom Range":
        custom_col1, custom_col2 = st.columns(2)
        with custom_col1:
            st.number_input(
                "Minimum number",
                min_value=-1_000_000,
                max_value=999_999,
                value=1,
                step=1,
                key="number_custom_min",
            )
        with custom_col2:
            st.number_input(
                "Maximum number",
                min_value=-999_999,
                max_value=1_000_000,
                value=100,
                step=1,
                key="number_custom_max",
            )

    if not st.session_state.get("number_unlimited", False):
        st.number_input(
            "❤️ Number of chances",
            min_value=1,
            max_value=1000,
            value=5,
            step=1,
            key="number_chance_limit",
            help="Choose how many guesses you get in each round.",
        )

    st.button(
        "🎮 Start New Game",
        type="primary",
        use_container_width=True,
        on_click=start_number_game,
        key="start_number_game_button",
    )

    if st.session_state.number_game_message:
        if st.session_state.number_game_status == "won":
            st.success(st.session_state.number_game_message)
        elif st.session_state.number_game_status == "lost":
            st.error(st.session_state.number_game_message)
        elif (
            st.session_state.number_game_status == "not_started"
            and "maximum number" in st.session_state.number_game_message
        ):
            st.warning(st.session_state.number_game_message)
        elif st.session_state.number_game_status == "playing":
            st.info(st.session_state.number_game_message)
        else:
            st.caption(st.session_state.number_game_message)

    if st.session_state.number_game_status == "playing":
        st.markdown("---")
        st.markdown(
            f"### 🔢 Guess a number from "
            f"**{st.session_state.number_game_min}** to "
            f"**{st.session_state.number_game_max}**"
        )

        if st.session_state.number_game_unlimited:
            st.metric(
                "Guesses used",
                st.session_state.number_game_attempts,
            )
        else:
            remaining = (
                st.session_state.number_game_chances
                - st.session_state.number_game_attempts
            )
            metric_col1, metric_col2 = st.columns(2)
            metric_col1.metric(
                "Chances left",
                remaining,
            )
            metric_col2.metric(
                "Guesses used",
                st.session_state.number_game_attempts,
            )

        # A form submits the exact visible input value together with the click.
        # This avoids callback timing/state issues that can cause stale guesses.
        with st.form(
            key=f"number_guess_form_{st.session_state.number_game_round}"
        ):
            guess_widget_key = (
                f"number_guess_{st.session_state.number_game_round}"
            )
            st.number_input(
                "Your guess",
                min_value=int(st.session_state.number_game_min),
                max_value=int(st.session_state.number_game_max),
                value=int(st.session_state.number_game_min),
                step=1,
                key=guess_widget_key,
            )
            st.form_submit_button(
                "✅ Submit Guess",
                use_container_width=True,
                on_click=submit_number_guess_from_state,
                args=(guess_widget_key,),
            )

        if st.session_state.number_game_history:
            st.caption(
                "Previous guesses: "
                + ", ".join(map(str, st.session_state.number_game_history))
            )

    elif st.session_state.number_game_status in ("won", "lost"):
        st.markdown("---")
        st.metric(
            "Total guesses",
            st.session_state.number_game_attempts,
        )
        st.write("Press **Start New Game** to play another round.")



# FINAL THEME OVERRIDE: make every interactive button purple.
st.markdown("""
<style>
/* Main Streamlit buttons, including form submit, download, and custom buttons */
.stApp button,
.stApp [data-testid="stButton"] button,
.stApp [data-testid="stFormSubmitButton"] button,
.stApp [data-testid="stDownloadButton"] button,
.stApp [data-testid="stBaseButton-primary"],
.stApp [data-testid="stBaseButton-secondary"],
.stApp [data-testid="stPopover"] button,
.stApp [data-testid="stDateInput"] button,
.stApp [data-testid="stTimeInput"] button {
    background-color: #7B5CE1 !important;
    background: #7B5CE1 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #6846D5 !important;
    border-radius: 9px !important;
    opacity: 1 !important;
}

/* Ensure nested button labels and icons are also visible */
.stApp button *,
.stApp [data-testid="stBaseButton-primary"] *,
.stApp [data-testid="stBaseButton-secondary"] * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* Hover, keyboard focus, and pressed states */
.stApp button:hover,
.stApp [data-testid="stBaseButton-primary"]:hover,
.stApp [data-testid="stBaseButton-secondary"]:hover {
    background-color: #6846D5 !important;
    background: #6846D5 !important;
    border-color: #5635C4 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stApp button:focus,
.stApp button:focus-visible,
.stApp button:active {
    outline: 2px solid #B9A8FF !important;
    outline-offset: 2px !important;
}

/* Purple selection controls */
.stApp [role="radio"][aria-checked="true"],
.stApp [role="checkbox"][aria-checked="true"] {
    accent-color: #7B5CE1 !important;
}

/* Keep disabled buttons purple but visibly muted */
.stApp button:disabled {
    background-color: #A99AE0 !important;
    background: #A99AE0 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 0.75 !important;
}
</style>
""", unsafe_allow_html=True)


# FINAL READABILITY OVERRIDE
st.markdown("""
<style>
/* Light app background and readable default text */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #F3F5F9 !important;
    color: #202938 !important;
}
.stApp p, .stApp span, .stApp label, .stApp li,
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp h5, .stApp h6,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stAlert"] *,
.stApp [data-testid="stExpander"] summary,
.stApp [data-testid="stExpander"] summary *,
.stApp [data-testid="stCheckbox"] label,
.stApp [data-testid="stRadio"] label {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
    text-shadow: none !important;
}

/* Keep cards, expanders, forms and tables light */
.stApp [data-testid="stVerticalBlockBorderWrapper"],
.stApp [data-testid="stExpander"],
.stApp [data-testid="stPopover"],
.stApp [data-testid="stForm"],
.stApp [data-testid="stDataFrame"],
.stApp [data-testid="stTable"] {
    background-color: #FFFFFF !important;
    color: #202938 !important;
}

/* Inputs and dropdowns: dark text on white backgrounds */
.stApp input,
.stApp textarea,
.stApp [data-baseweb="select"] *,
.stApp [data-testid="stNumberInput"] *,
.stApp [data-testid="stTextInput"] *,
.stApp [data-testid="stTextArea"] *,
.stApp [data-testid="stDateInput"] *,
.stApp [data-testid="stTimeInput"] * {
    background-color: #FFFFFF !important;
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
}
.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #687487 !important;
    -webkit-text-fill-color: #687487 !important;
    opacity: 1 !important;
}
.stApp input[type="date"] {
    color-scheme: light !important;
}

/* Purple buttons with white labels, including Excel download and form buttons */
.stApp button,
.stApp [data-testid="stBaseButton-primary"],
.stApp [data-testid="stBaseButton-secondary"],
.stApp [data-testid="stFormSubmitButton"] button,
.stApp [data-testid="stDownloadButton"] button {
    background: #7054D8 !important;
    background-color: #7054D8 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #5B40C4 !important;
    border-radius: 10px !important;
    opacity: 1 !important;
    font-weight: 650 !important;
}
.stApp button *,
.stApp [data-testid="stBaseButton-primary"] *,
.stApp [data-testid="stBaseButton-secondary"] *,
.stApp [data-testid="stFormSubmitButton"] button *,
.stApp [data-testid="stDownloadButton"] button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    fill: #FFFFFF !important;
}
.stApp button:hover,
.stApp [data-testid="stDownloadButton"] button:hover {
    background: #563BC0 !important;
    background-color: #563BC0 !important;
    border-color: #452DAA !important;
}
.stApp button:disabled {
    opacity: 0.65 !important;
}

/* Money table always uses dark text on a white surface */
.money-light-table {
    width: 100%;
    border-collapse: collapse;
    background: #FFFFFF !important;
    color: #202938 !important;
}
.money-light-table th {
    background: #EAE8F5 !important;
    color: #25213A !important;
}
.money-light-table td {
    background: #FFFFFF !important;
    color: #202938 !important;
}
.money-light-table th, .money-light-table td {
    padding: 10px 12px;
    border-bottom: 1px solid #DCE2EB;
}

/* Improve progress text and checkbox visibility */
.stApp [role="checkbox"] {
    accent-color: #7054D8 !important;
}
.stApp [data-testid="stProgress"] > div {
    background-color: #E5E1F4 !important;
}
.stApp [data-testid="stProgress"] [role="progressbar"] > div {
    background-color: #7054D8 !important;
}
</style>
""", unsafe_allow_html=True)


# EXTRA VISIBILITY FIX: Streamlit widgets, menus, tabs, and custom HTML
st.markdown("""
<style>
/* General readable text throughout the app */
.stApp, .stApp * {
    text-shadow: none !important;
}
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] strong,
.stApp [data-testid="stMarkdownContainer"] em,
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stWidgetLabel"] label,
.stApp [data-testid="stCaptionContainer"] p,
.stApp [data-testid="stHelp"] p {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
}

/* Dropdowns, select boxes, multiselects, and their pop-up options */
.stApp [data-baseweb="select"] input,
.stApp [data-baseweb="select"] div,
.stApp [data-baseweb="select"] span,
.stApp [data-baseweb="popover"] *,
.stApp [role="listbox"] *,
.stApp [role="option"] *,
.stApp [data-testid="stSelectbox"] *,
.stApp [data-testid="stMultiSelect"] * {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
}
.stApp [role="option"],
.stApp [role="listbox"],
.stApp [data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

/* Tabs and expander labels */
.stApp [data-testid="stTabs"] button,
.stApp [data-testid="stTabs"] button p,
.stApp [data-testid="stExpander"] summary,
.stApp [data-testid="stExpander"] summary span {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
}

/* Dataframes and tables */
.stApp [data-testid="stDataFrame"] *,
.stApp [data-testid="stTable"] *,
.stApp table th,
.stApp table td {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
}
.stApp table th { background-color: #EAE8F5 !important; }
.stApp table td { background-color: #FFFFFF !important; }

/* Links remain clearly visible */
.stApp a, .stApp a span {
    color: #563BC0 !important;
    -webkit-text-fill-color: #563BC0 !important;
    text-decoration: underline !important;
}

/* Keep all interactive buttons purple with white text */
.stApp button,
.stApp button p,
.stApp button span,
.stApp [data-testid="stDownloadButton"] button,
.stApp [data-testid="stFormSubmitButton"] button {
    background-color: #7054D8 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}
.stApp button:hover,
.stApp [data-testid="stDownloadButton"] button:hover {
    background-color: #563BC0 !important;
}
</style>
""", unsafe_allow_html=True)


# FINAL DATE AND TEXT VISIBILITY FIX
st.markdown("""
<style>
.stApp [data-testid="stDateInput"] label,
.stApp [data-testid="stDateInput"] label *,
.stApp [data-testid="stDateInput"] [data-testid="stWidgetLabel"],
.stApp [data-testid="stDateInput"] [data-testid="stWidgetLabel"] *,
.stApp [data-testid="stDateInput"] p,
.stApp [data-testid="stDateInput"] span,
.stApp [data-testid="stDateInput"] input,
.stApp [data-testid="stDateInput"] [role="button"],
.stApp [data-testid="stDateInput"] button {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
    text-shadow: none !important;
}
.stApp [data-testid="stDateInput"] input,
.stApp [data-testid="stDateInput"] [data-baseweb="input"],
.stApp [data-testid="stDateInput"] [data-baseweb="input"] > div {
    background: #FFFFFF !important;
    border: 1px solid #8993A4 !important;
}
.stApp [data-testid="stDateInput"] svg {
    fill: #202938 !important;
    color: #202938 !important;
}
.stApp [data-baseweb="calendar"],
.stApp [data-baseweb="calendar"] *,
.stApp [data-baseweb="popover"],
.stApp [data-baseweb="popover"] * {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
}
.stApp [data-baseweb="calendar"],
.stApp [data-baseweb="popover"] { background: #FFFFFF !important; }
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] *,
.stApp [data-testid="stLabel"],
.stApp [data-testid="stLabel"] *,
.stApp label, .stApp label * {
    color: #202938 !important;
    -webkit-text-fill-color: #202938 !important;
    opacity: 1 !important;
}
.stApp [data-testid="stDateInput"] input::placeholder {
    color: #687487 !important;
    -webkit-text-fill-color: #687487 !important;
    opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)

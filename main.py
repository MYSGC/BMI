from js import document
import urllib.parse
from pyscript import display

def _get_val(id):
    """Return the element value as a string (safe)."""
    el = document.getElementById(id)
    if el is None:
        return ""
    # el.value exists for <input>, otherwise fallback to ''
    try:
        return str(el.value)
    except Exception:
        return ""

def _set_html(id, html):
    el = document.getElementById(id)
    if el is not None:
        el.innerHTML = html

def calculate_bmi(evt):
    try:
        feet_s = _get_val("feet").strip()
        inches_s = _get_val("inches").strip()
        weight_s = _get_val("weight").strip()
        phone_s = _get_val("phone").strip()

        # parse floats safely
        feet = float(feet_s) if feet_s != "" else 0.0
        inches = float(inches_s) if inches_s != "" else 0.0
        weight = float(weight_s) if weight_s != "" else 0.0

        # validations
        if feet == 0 and inches == 0:
            _set_html("result", "⚠️ Please enter your height in feet and/or inches.")
            _set_html("whatsapp", "")
            return
        if weight <= 0:
            _set_html("result", "⚠️ Please enter a valid weight (kg).")
            _set_html("whatsapp", "")
            return

        # convert to meters
        total_inches = feet * 12.0 + inches
        height_m = total_inches * 0.0254

        if height_m <= 0:
            _set_html("result", "⚠️ Invalid height.")
            _set_html("whatsapp", "")
            return

        bmi = weight / (height_m ** 2)
        bmi_rounded = round(bmi, 2)

        # category
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 24.9:
            category = "Normal weight"
        elif bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        result_text = f"✅ Your BMI is {bmi_rounded:.2f} — {category}"
        _set_html("result", result_text)

        # prepare WhatsApp share (clean phone: digits only)
        digits = "".join(ch for ch in phone_s if ch.isdigit())
        if digits:
            msg = f"{result_text}"
            encoded = urllib.parse.quote(msg)
            wa_url = f"https://wa.me/{digits}?text={encoded}"
            link_html = f'<a href="{wa_url}" target="_blank" rel="noopener">📲 Share on WhatsApp</a>'
            _set_html("whatsapp", link_html)
        else:
            _set_html("whatsapp", "")  # no number provided

    except Exception as e:
        _set_html("result", f"❌ Error: {e}")
        _set_html("whatsapp", "")

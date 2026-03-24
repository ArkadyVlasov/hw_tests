import re

def normalize_phone(phone):
    if not phone:
        return ''
    ext_match = re.search(r'(доб\.?|ext\.?)\s*(\d+)', phone, re.IGNORECASE)
    ext = ext_match.group(2) if ext_match else ''
    digits = re.sub(r'\D', '', phone)
    if ext and digits.endswith(ext):
        digits = digits[:-len(ext)]
    if len(digits) == 10:
        formatted = f"+7({digits[:3]}){digits[3:6]}-{digits[6:8]}-{digits[8:]}"
    elif len(digits) == 11 and digits[0] in ('7', '8'):
        formatted = f"+7({digits[1:4]}){digits[4:7]}-{digits[7:9]}-{digits[9:]}"
    else:
        formatted = phone
    if ext:
        formatted += f" доб.{ext}"
    return formatted
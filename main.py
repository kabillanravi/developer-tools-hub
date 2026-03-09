from nicegui import ui
import qrcode
import base64
import uuid
import hashlib
import random
import json
import urllib.parse
import os
from io import BytesIO

# ---------------- SEO META ----------------
ui.add_head_html("""
<title>Free Developer Tools Hub - QR Generator, Password Generator, JSON Formatter</title>
<meta name="description" content="Free online developer tools including QR generator, password generator, JSON formatter, base64 encoder and more.">
""")

ui.page_title('Developer Tools Hub')

qr_image_data = None


# ---------------- COPY FUNCTION ----------------
def copy_text(text):
    if not text:
        return
    safe = text.replace('"', '\\"')
    ui.run_javascript(f'navigator.clipboard.writeText("{safe}")')
    ui.notify("Copied!")


# ---------------- QR ----------------
def generate_qr():
    global qr_image_data

    data = qr_input.value

    if not data:
        ui.notify("Enter URL")
        return

    qr = qrcode.make(data)

    buf = BytesIO()
    qr.save(buf, format='PNG')

    qr_image_data = base64.b64encode(buf.getvalue()).decode()

    qr_preview.set_source(f'data:image/png;base64,{qr_image_data}')


def download_qr():
    if qr_image_data:
        ui.download(
            src=f'data:image/png;base64,{qr_image_data}',
            filename='qr_code.png'
        )


# ---------------- PASSWORD ----------------
def generate_password():
    import string
    chars = string.ascii_letters + string.digits
    pwd = ''.join(random.choice(chars) for _ in range(12))
    password_output.set_value(pwd)


# ---------------- WORD COUNTER ----------------
def count_words():
    text = word_input.value or ""
    word_output.set_value(str(len(text.split())))


# ---------------- CASE ----------------
def to_upper():
    case_output.set_value((case_input.value or "").upper())


def to_lower():
    case_output.set_value((case_input.value or "").lower())


# ---------------- BASE64 ----------------
def encode_base64():
    try:
        text = (b64_input.value or "").encode()
        b64_output.set_value(base64.b64encode(text).decode())
    except:
        ui.notify("Encoding error")


def decode_base64():
    try:
        text = b64_input.value or ""
        b64_output.set_value(base64.b64decode(text).decode())
    except:
        ui.notify("Invalid Base64")


# ---------------- URL ----------------
def encode_url():
    url_output.set_value(urllib.parse.quote(url_input.value or ""))


def decode_url():
    url_output.set_value(urllib.parse.unquote(url_input.value or ""))


# ---------------- JSON ----------------
def format_json():
    try:
        obj = json.loads(json_input.value)
        json_output.set_value(json.dumps(obj, indent=4))
    except:
        ui.notify("Invalid JSON")


# ---------------- RANDOM ----------------
def generate_random():
    random_output.set_value(str(random.randint(1, 1000)))


# ---------------- UUID ----------------
def generate_uuid():
    uuid_output.set_value(str(uuid.uuid4()))


# ---------------- HASH ----------------
def generate_hash():
    txt = (hash_input.value or "").encode()

    md5 = hashlib.md5(txt).hexdigest()
    sha = hashlib.sha256(txt).hexdigest()

    hash_output.set_value(f"MD5: {md5}\nSHA256: {sha}")


# ---------------- STYLE ----------------
ui.add_head_html("""
<style>

body{
background: linear-gradient(135deg,#020617,#0f172a);
color:white;
font-family: sans-serif;
}

.glass{
background: rgba(255,255,255,0.08);
backdrop-filter: blur(20px);
padding:30px;
border-radius:20px;
margin-top:20px;
}

/* inputs */
.q-field__control{
background:white !important;
color:black !important;
border-radius:8px;
}

/* textarea */
textarea{
color:black !important;
}

/* buttons */
.q-btn{
background:#4f8df5 !important;
color:white !important;
}

</style>
""")

ui.add_head_html("""
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8713633340445439"
crossorigin="anonymous"></script>
""")
# ---------------- UI ----------------
with ui.column().classes('items-center w-full'):

    ui.label('Developer Tools Hub').classes(
        'text-5xl font-bold mt-10'
    )

    ui.label('Free and Unlimited Online Tools').classes(
        'text-gray-400 mb-8'
    )

    tabs = ui.tabs().classes('w-3/4')

    with tabs:
        ui.tab('QR')
        ui.tab('PASSWORD')
        ui.tab('WORD COUNTER')
        ui.tab('CASE')
        ui.tab('BASE64')
        ui.tab('URL')
        ui.tab('JSON')
        ui.tab('RANDOM')
        ui.tab('UUID')
        ui.tab('HASH')

    with ui.tab_panels(tabs, value='QR').classes('glass w-3/4'):

        # ---------- QR ----------
        with ui.tab_panel('QR'):
            qr_input = ui.input('Enter URL')
            ui.button('Generate', on_click=generate_qr)
            qr_preview = ui.image().classes('w-64 mt-4')
            ui.button('Download QR', on_click=download_qr)

        # ---------- PASSWORD ----------
        with ui.tab_panel('PASSWORD'):
            password_output = ui.input('Generated Password')
            ui.button('Generate Password', on_click=generate_password)
            ui.button('Copy', on_click=lambda: copy_text(password_output.value))

        # ---------- WORD COUNTER ----------
        with ui.tab_panel('WORD COUNTER'):
            word_input = ui.textarea('Enter text')
            word_output = ui.input('Word Count')
            ui.button('Count Words', on_click=count_words)
            ui.button('Copy', on_click=lambda: copy_text(word_output.value))

        # ---------- CASE ----------
        with ui.tab_panel('CASE'):
            case_input = ui.textarea('Text')
            case_output = ui.textarea('Result')
            ui.button('UPPERCASE', on_click=to_upper)
            ui.button('lowercase', on_click=to_lower)
            ui.button('Copy', on_click=lambda: copy_text(case_output.value))

        # ---------- BASE64 ----------
        with ui.tab_panel('BASE64'):
            b64_input = ui.textarea('Input')
            b64_output = ui.textarea('Output')
            ui.button('Encode', on_click=encode_base64)
            ui.button('Decode', on_click=decode_base64)
            ui.button('Copy', on_click=lambda: copy_text(b64_output.value))

        # ---------- URL ----------
        with ui.tab_panel('URL'):
            url_input = ui.input('URL')
            url_output = ui.input('Result')
            ui.button('Encode', on_click=encode_url)
            ui.button('Decode', on_click=decode_url)
            ui.button('Copy', on_click=lambda: copy_text(url_output.value))

        # ---------- JSON ----------
        with ui.tab_panel('JSON'):
            json_input = ui.textarea('JSON')
            json_output = ui.textarea('Formatted JSON')
            ui.button('Format JSON', on_click=format_json)
            ui.button('Copy', on_click=lambda: copy_text(json_output.value))

        # ---------- RANDOM ----------
        with ui.tab_panel('RANDOM'):
            random_output = ui.input('Random Number')
            ui.button('Generate', on_click=generate_random)
            ui.button('Copy', on_click=lambda: copy_text(random_output.value))

        # ---------- UUID ----------
        with ui.tab_panel('UUID'):
            uuid_output = ui.input('UUID')
            ui.button('Generate UUID', on_click=generate_uuid)
            ui.button('Copy', on_click=lambda: copy_text(uuid_output.value))

        # ---------- HASH ----------
        with ui.tab_panel('HASH'):
            hash_input = ui.input('Text')
            hash_output = ui.textarea('Hash Result')
            ui.button('Generate Hash', on_click=generate_hash)
            ui.button('Copy', on_click=lambda: copy_text(hash_output.value))


# ---------- SEO CONTENT ----------
with ui.column().classes("w-full max-w-4xl mx-auto mt-20 text-gray-300"):

    ui.label("Free Developer Tools Online").classes("text-2xl font-bold")

    ui.label("""
This website provides free online developer tools including:

• QR Code Generator  
• Password Generator  
• Word Counter  
• Base64 Encoder / Decoder  
• JSON Formatter  
• UUID Generator  
• Hash Generator  

All tools run instantly in your browser and are completely free to use.
Developers, students and professionals can quickly generate QR codes,
format JSON data, create secure passwords and perform many common tasks.

No signup required. Everything works directly in your browser.
""")


# ---------------- RUN SERVER ----------------
ui.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))

import base64
from pathlib import Path
import urllib.request

IMAGE_URL = "https://img.magnific.com/premium-photo/background-with-dark-blue-gears-representing-industrial-technology-mechanical-engineering-concepts_124865-106175.jpg?semt=ais_hybrid&w=740&q=80"

app_file = Path(__file__).parent / "app.py"

request = urllib.request.Request(
    IMAGE_URL,
    headers={"User-Agent": "Mozilla/5.0"}
)

with urllib.request.urlopen(request) as response:
    image_data = response.read()

encoded = base64.b64encode(image_data).decode("utf-8")

code = app_file.read_text(encoding="utf-8")

code = code.replace(
    "import streamlit as st",
    f'WELCOME_IMAGE_B64 = "{encoded}"\n\nimport streamlit as st'
)

app_file.write_text(code, encoding="utf-8")

print("Image embedded successfully!")

import re 
import cv2
import pytesseract
import os 

# Configuração do Tesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

os.environ["TESSDATA_PREFIX"] = r'C:\Program Files\Tesseract-OCR\tessadata'

# Leitura da imagem

image_path = "receitateste.png"
img = cv2.imread(image_path)

if img is None:
    raise FileNotFoundError(f"Não foi possível abrir a imagem: {image_path}")

# Pré-processamento

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]

# Definição do idioma

custom_config = r'--oem 3 --psm 6 -l por'

# Executa OCR

texto = pytesseract.image_to_string(gray, config=custom_config)

# Resultado

print("Resultado")
print(texto)

# Captura das informações

padrao = re.findall(
    r'(?P<olho>OD|OE|Olho\s*Direito|Olho\s*Esquerdo)\s*'
    r'(?P<esf>-?\d+[.,]?\d*)?'
    r'(?:\s+(?P<cil>-?\d+[.,]?\d*))?'
    r'(?:\s*[xX°º]\s*(?P<eixo>\d{1,3}))?',
    texto,
    flags=re.IGNORECASE
)

dados = {}
for m in padrao:
    olho = "OD" if "D" in m[0].upper() else "OE"
    dados[olho] = {
        "esferico": m[1].replace(',', '.') if m[1] else None,
        "cilindrico": m[2].replace(',', '.') if m[2] else None,
        "eixo": int(m[3]) if m[3] else None
    }

print(dados)
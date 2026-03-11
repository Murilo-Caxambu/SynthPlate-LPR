from str_generator import gerar_string_mercosul
from PIL import Image, ImageDraw, ImageFont

with Image.open("assets/template/placa_mercosul.png") as im:
    fonte_placa_mercosul = ImageFont.truetype("assets/fonts/FE-FONT.TTF", 115)
    d =ImageDraw.Draw(im)

    d.text((90,70), gerar_string_mercosul(), font=fonte_placa_mercosul, fill=(0, 0, 0, 0))
    
    im.show()



# QR Code Generator with Logo
# Written in Python by [GAURAV SHIRSATH]

import qrcode
from PIL import Image

data = " This QR code was generated in Python by Gaurav Shirsath. #LearningByDoing"  
 # Put the link or text you want inside the QR code

qr = qrcode.QRCode(
    version=1,  
    error_correction=qrcode.constants.ERROR_CORRECT_H,  
    box_size=15,  # size of each small square
    border=4      # thickness of border 
)

qr.add_data(data)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

try:
    logo = Image.open("img.png")   # place a logo.png in the same folder
    logo_size = 80                  # how big the logo should be

    # Resize logo
    logo = logo.resize((logo_size, logo_size))

    # Calculate position for the center
    pos = (
        (qr_img.size[0] - logo_size) // 2,
        (qr_img.size[1] - logo_size) // 2
    )

    # Paste the logo on top of the QR
    qr_img.paste(logo, pos)

except FileNotFoundError:
    print(" No img.png found, so the QR is generated without logo.")

qr_img.save("qrcode.png")
print(" Done! Your QR code is saved as qrcode.png")

# QR code generator..

import qrcode

url = input('enter a URL: ')
file_path = 'C:\\Users\\venka\\qrcode.png'

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print('The qrcode generated')
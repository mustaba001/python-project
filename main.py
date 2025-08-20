import qrcode

link = 'https://www.youtube.com/watch?v=jLNrvmXboj8'

#Create QR code
qr = qrcode.QRCode(
    version = 1,
    box_size = 10,
    border = 5
)

qr.add_data(link)
qr.make(fit=True)

#image Create
img = qr.make_image(fill_color = 'Black', back_color = 'White')

img.show()

img.save('QRcode.png')
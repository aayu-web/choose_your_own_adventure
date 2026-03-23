import qrcode

data = input("enter the link of which you want to create qr code:")

img = qrcode.make(data)

img.save("qrcode.png")
print("qr code was generated successfully and saved as png file")
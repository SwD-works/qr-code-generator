import qrcode
url = input("Enter your URL: ")
filename = input("Enter the filename you want to save the QR code as: ")
if not(filename.endswith(".png")):
    filename =filename + ".png"
img=qrcode.make(url)
img.save(filename)
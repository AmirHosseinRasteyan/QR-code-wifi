import qrcode as qr

img = qr.make("WIFI:T:<Security type>;S:<name Device>;P:<Password>;H:<true|false>;;")

img.save('wifa.png')
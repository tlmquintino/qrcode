#!/usr/bin/env python
# -*- coding: utf-8 -*-

# conda activate py312

import qrcode
import argparse


# generate qr code from url
def gen_qrcode(url, filename):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)


if __name__ == '__main__':

    parser = argparse.ArgumentParser(description='Generate QR Code')
    parser.add_argument('-i', '--input', help='Input string')
    parser.add_argument('-o', '--output', help='Output image file', default='qrcode.png')

    args = parser.parse_args()

    gen_qrcode(args.input, args.output)

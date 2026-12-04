#!/usr/bin/python3

from itertools import product

with open('4.in') as f:
    barcodes = f.read().splitlines()

colors = 'roygbv'

def guesses(barcode, l):
    parts = barcode[:l].split("?")
    for combo in product(colors, repeat=len(parts) - 1):
        yield "".join(p + c for p, c in zip(parts, combo)) + parts[-1]


def res(barcodes):
    r = 0
    for barcode in barcodes:
        for l in range(1, len(barcode) + 1):
            for attempt in guesses(barcode, l):
                if all(attempt[i % l] == barcode[i] or barcode[i] == '?' for i in range(len(barcode))):
                    r += l
                    break
            else: continue
            break
    return r

print(res(barcodes))
barcodes = [''.join(barcodes)]
print(res(barcodes))

"""
with open("day4input.txt", "r") as file:
    lines = file.read().splitlines()
    total = 0
    for barcode in lines:
        #We are given like rgbrgbrgbr -> rgb
        #?rv -> vr
        #o??v???y -> ovyvo

        #Ok so each index i in the barcode corresponds to i % L in the printer code where L is the length of the printer code
        n = len(barcode)
        for length in range(1, n + 1):
            valid = True

            #Check each equivilance class includes only 1 non optional char
            for offset in range(length):
                known = set(barcode[i] for i in range(offset, n, length) if barcode[i] != '?')
                if len(known) > 1:
                    valid = False
                    break

            if valid:
                total += length
                break

    print(total)

"""

with open("day4input.txt", "r") as file:
    barcode = file.read().replace("\n", "")
    
    #We are given like rgbrgbrgbr -> rgb
    #?rv -> vr
    #o??v???y -> ovyvo

    #Ok so each index i in the barcode corresponds to i % L in the printer code where L is the length of the printer code
    n = len(barcode)
    for length in range(1, n + 1):
        valid = True

        #Check each equivilance class includes only 1 non optional char
        for offset in range(length):
            known = set(barcode[i] for i in range(offset, n, length) if barcode[i] != '?')
            if len(known) > 1:
                valid = False
                break

        if valid:
            print(length)
            break

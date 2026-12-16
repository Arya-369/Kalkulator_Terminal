
def logicpemisah(teks):
    angka = {}
    operator = {}
    kurung = {}
    spasi = {}

    for karakter in teks:
        if karakter .isdigit():
            angka.append(karakter)

        elif karakter in {'=' , '-' , 'x' , ':'}:
            operator.append(karakter)

        elif karakter in {'(', ')'}:
            kurung.append(karakter)

        elif karakter.isspace():
            spasi.append(karakter)

        else:
            print("karakter tidak dikenali")    

    print("angka:", angka)
    print("operator:", operator)
    print("kurung:", kurung)
    print("spasi:", spasi)


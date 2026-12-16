import math


def logic_hitung(postfix):
    """Mengevaluasi token postfix dan mengembalikan satu hasil numerik.

    Operator // berarti akar pangkat operand kanan dari operand kiri.
    Contoh: 27 // 3 = akar pangkat tiga dari 27 = 3.
    """
    stack = []
    operator_biner = {"+", "-", "*", "/", "%", "^", "//"}

    for bagian in postfix:
        tipe = bagian.get("tipe")
        nilai = bagian.get("nilai")

        if tipe == "ANGKA":
            try:
                angka = float(nilai)
            except (TypeError, ValueError):
                raise ValueError(f"Angka tidak valid: {nilai!r}")
            if not math.isfinite(angka):
                raise ValueError("Angka harus bernilai finite.")
            stack.append(angka)

        elif tipe == "OPERATOR":
            if nilai in {"POS", "NEG"}:
                if len(stack) < 1:
                    raise ValueError("Operand unary tidak mencukupi.")
                angka = stack.pop()
                hasil = angka if nilai == "POS" else -angka
                stack.append(hasil)
                continue

            if nilai not in operator_biner:
                raise ValueError(f"Operator tidak dikenal: {nilai!r}")

            if len(stack) < 2:
                raise ValueError(f"Operand untuk operator {nilai!r} tidak mencukupi.")

            kanan = stack.pop()
            kiri = stack.pop()

            if nilai == "+":
                hasil = kiri + kanan
            elif nilai == "-":
                hasil = kiri - kanan
            elif nilai == "*":
                hasil = kiri * kanan
            elif nilai == "/":
                if kanan == 0:
                    raise ZeroDivisionError("Tidak bisa membagi dengan nol.")
                hasil = kiri / kanan
            elif nilai == "%":
                if kanan == 0:
                    raise ZeroDivisionError("Modulo dengan nol tidak diperbolehkan.")
                hasil = kiri % kanan
            elif nilai == "^":
                hasil = kiri ** kanan
            else:  # //
                if kanan == 0:
                    raise ValueError("Derajat akar tidak boleh nol.")

                if kiri == 0 and kanan < 0:
                    raise ZeroDivisionError(
                        "Akar dari nol dengan derajat negatif tidak terdefinisi."
                    )

                if kiri < 0:
                    # Akar real dari bilangan negatif hanya tersedia untuk
                    # derajat bilangan bulat ganjil.
                    if not kanan.is_integer() or int(abs(kanan)) % 2 == 0:
                        raise ValueError(
                            "Bilangan negatif hanya memiliki akar real "
                            "untuk derajat bilangan bulat ganjil."
                        )
                    hasil = -(abs(kiri) ** (1 / kanan))
                else:
                    hasil = kiri ** (1 / kanan)

            if isinstance(hasil, complex):
                raise ValueError("Hasil kompleks tidak didukung kalkulator ini.")
            if not math.isfinite(hasil):
                raise OverflowError("Hasil berada di luar rentang angka yang didukung.")

            stack.append(hasil)

        else:
            raise ValueError(f"Tipe token tidak dikenal: {tipe!r}")

    if len(stack) != 1:
        raise ValueError(
            "Ekspresi tidak valid: kalkulasi tidak menghasilkan tepat satu nilai."
        )

    return stack[0]



   

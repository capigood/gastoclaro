#!/usr/bin/env python3
"""
Genera códigos de Premium para vender por Mercado Pago (o transferencia).

Uso:
    python3 generar_codigos.py 10 30        # 10 códigos que duran 30 días desde hoy
    python3 generar_codigos.py 5 365        # 5 códigos anuales

Qué hace:
  - Imprime los CÓDIGOS (los mandás al cliente por WhatsApp/email cuando paga). Guardalos en un lugar privado.
  - Imprime los HASHES (huellas SHA-256). Esos se pegan en config.js > codeHashes y se vuelve a subir el sitio.
    Del hash no se puede sacar el código, así que publicarlos es seguro.

Cada código tiene la forma GC-AAAAMMDD-XXXXXXXX, donde AAAAMMDD es la fecha de vencimiento.
Limitación: un código se puede compartir con otras personas hasta que venza. Por eso conviene
venderlos mensuales y, cuando tengas más clientes, pasar a 'lemonsqueezy' (validación automática).
"""
import datetime
import hashlib
import secrets
import sys

ALFABETO = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # sin 0/O/1/I para evitar confusiones


def generar(dias: int) -> str:
    vence = datetime.date.today() + datetime.timedelta(days=dias)
    azar = "".join(secrets.choice(ALFABETO) for _ in range(8))
    return f"GC-{vence:%Y%m%d}-{azar}"


def main() -> None:
    cantidad = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    dias = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    codigos = [generar(dias) for _ in range(cantidad)]

    print("=== CÓDIGOS (para dar a los clientes; guardalos en privado) ===")
    for c in codigos:
        print(c)
    print("\n=== HASHES (para pegar en config.js > codeHashes) ===")
    for c in codigos:
        print("'" + hashlib.sha256(c.encode()).hexdigest() + "',")


if __name__ == "__main__":
    main()

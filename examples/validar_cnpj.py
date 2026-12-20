"""Valida formato e dígitos verificadores de CNPJ localmente (exemplo).

Uso: python3 validar_cnpj.py 11.222.333/0001-81
Não consulta nenhuma API: serve para não gastar crédito com CNPJ malformado.
"""
import re, sys

def digitos_ok(cnpj: str) -> bool:
    d = re.sub(r"\D", "", cnpj)
    if len(d) != 14 or len(set(d)) == 1:
        return False
    def dv(base, pesos):
        soma = sum(int(n) * p for n, p in zip(base, pesos))
        resto = soma % 11
        return "0" if resto < 2 else str(11 - resto)
    if dv(d[:12], [5,4,3,2,9,8,7,6,5,4,3,2]) != d[12]:
        return False
    return dv(d[:13], [6,5,4,3,2,9,8,7,6,5,4,3,2]) == d[13]

if __name__ == "__main__":
    alvo = sys.argv[1] if len(sys.argv) > 1 else "11.222.333/0001-81"
    print(alvo, "formato/dv OK" if digitos_ok(alvo) else "inválido (não consulte)")

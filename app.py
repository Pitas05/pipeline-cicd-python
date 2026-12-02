"""Operações matemáticas simples para demonstrar CI/CD."""

def somar(a, b):
    """Recebe dois números e devolve a soma."""
    return a + b

def subtrair(a, b):
    """Recebe dois números e devolve a diferença."""
    return a - b

def multiplicar(a, b):
    """Recebe dois números e devolve o produto."""
    return a * b

def dividir(a, b):
    """Recebe dois números e devolve a divisão; não permite divisor zero."""
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b

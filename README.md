# Projeto CI/CD com Python

Projeto acadêmico demonstrando integração contínua (CI), testes automatizados com `unittest` e publicação contínua no GitHub Pages.

## O que o programa faz
O módulo `app.py` oferece quatro operações matemáticas: soma, subtração, multiplicação e divisão. A divisão por zero gera `ValueError`.

## Executar localmente
Requer Python 3 instalado.

```bash
python -m unittest discover -s tests -v
```

## Pipeline
- `.github/workflows/ci.yml`: executa os testes em pushes e pull requests para `main`.
- `.github/workflows/pages.yml`: executa os testes e, somente se passarem, publica `index.html` no GitHub Pages.

## Publicar no GitHub Pages
Depois do primeiro push, abra **Settings > Pages** e selecione **GitHub Actions** como fonte de publicação. O workflow `pages.yml` fará o deploy nos próximos pushes para `main`.

A página mostra os sete primeiros caracteres do commit que foi publicado.

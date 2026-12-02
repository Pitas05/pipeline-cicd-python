# Registro do trabalho — Pipeline CI/CD

> Complete os campos de commit e links com os dados reais exibidos no GitHub. Não invente hashes nem links de execução.

## Identificação
- **Repositório:** https://github.com/SEU_USUARIO/pipeline-cicd-python
- **Página publicada:** https://SEU_USUARIO.github.io/pipeline-cicd-python/
- **Integrantes:** preencher com nomes completos e usuários GitHub.

## Etapa 1 — Repositório criado
- **Commit:** `PREENCHER`
- **O que foi feito:** Repositório público `pipeline-cicd-python` criado no GitHub, com README e estrutura inicial do projeto.

## Etapa 2 — Código Python
- **Commit(s):** `PREENCHER`
- **Arquivo(s) criado(s):** `app.py`
- **O que o programa faz:** O programa disponibiliza quatro operações matemáticas: soma, subtração, multiplicação e divisão. Cada função recebe dois números. A divisão verifica se o divisor é zero e, nesse caso, informa o erro por meio de `ValueError`.
- **Funções principais:**

| Função | Recebe | Devolve |
| --- | --- | --- |
| `somar(a, b)` | Dois números | A soma |
| `subtrair(a, b)` | Dois números | A diferença |
| `multiplicar(a, b)` | Dois números | O produto |
| `dividir(a, b)` | Dois números | O quociente ou `ValueError` se b for zero |

## Etapa 3 — Testes automatizados
- **Commit:** `PREENCHER`
- **Arquivo:** `tests/test_app.py`
- **Testes criados:**

| Teste | O que verifica | Valor esperado |
| --- | --- | --- |
| `test_somar_positivos` | Soma de 2 e 3 | 5 |
| `test_somar_negativos` | Soma de -2 e -3 | -5 |
| `test_subtrair` | Subtração de 8 por 3 | 5 |
| `test_multiplicar` | Multiplicação de 4 por 3 | 12 |
| `test_dividir` | Divisão de 10 por 2 | 5 |
| `test_dividir_por_zero` | Tratamento de divisor zero | `ValueError` |

## Etapa 4 — Workflow de integração contínua (CI)
- **Commit:** `PREENCHER`
- **Link da execução:** `PREENCHER COM O LINK DE ACTIONS`
- **Evento:** `push` na branch `main` ou `pull_request` direcionado à `main`.
- **Trecho do log:** Depois de executar no GitHub, copie as linhas reais que mostram `Ran 6 tests` e `OK`.
- **Papel de `on`, `jobs` e `steps`:** `on` define os eventos que iniciam o workflow. `jobs` organiza os trabalhos executados. `steps` são as ações/comandos executados em sequência dentro de cada job.

## Etapa 5 — Falha controlada e correção
- **Commit com erro proposital:** `PREENCHER` — alterar temporariamente uma operação em `app.py` para produzir resultado incorreto.
- **Link da execução com falha:** `PREENCHER`
- **Trecho do log:** Copiar o `FAIL` e o `AssertionError` reais da execução.
- **Valor obtido:** preencher com o valor mostrado no log. **Valor esperado:** valor indicado pelo teste.
- **Por que falhou:** A implementação foi alterada propositalmente e deixou de devolver o resultado esperado, então a asserção do teste não passou.
- **Commit de correção:** `PREENCHER`
- **Link da execução após correção:** `PREENCHER`

## Etapa 6 — Publicação no GitHub Pages
- **Commit que adicionou a publicação:** `PREENCHER`
- **Link da execução:** `PREENCHER`
- **Endereço da página:** `PREENCHER`
- **Commit exibido na página:** `PREENCHER` — corresponde ao commit usado na publicação, pois o workflow insere os sete primeiros caracteres de `GITHUB_SHA` no HTML.
- **Caminho do commit até a página:** O push inicia o workflow. O job `testes` configura Python e executa os testes. Se todos passarem, o job `publicar` prepara o HTML, envia o artefato e o GitHub Pages disponibiliza a página.

## Etapa 7 — Bloqueio da publicação
- **Commit com teste falhando:** `PREENCHER`
- **Link da execução:** `PREENCHER`
- **Estado do job de testes:** `failure`. **Estado do job de publicação:** `skipped` (quando o job de testes falha).
- **Commit exibido na página antes da correção:** conferir a página publicada anteriormente; a publicação não deve avançar com o teste falhando.
- **Linha que impediu a publicação:** `needs: testes` no job `publicar`. Ela exige que o job `testes` termine com sucesso antes de iniciar a publicação.
- **Commit de correção:** `PREENCHER` — **link da execução:** `PREENCHER`
- **Commit exibido na página depois da correção:** `PREENCHER`

## Etapa 8 — Documentação final
- **Commit final do README e deste registro:** `PREENCHER`

## Dificuldades encontradas (opcional)
- **Problema:** preencher com uma dificuldade que realmente ocorreu.
- **Como resolvemos:** descrever a solução realmente aplicada.

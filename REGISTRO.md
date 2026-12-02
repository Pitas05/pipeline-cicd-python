# Registro do trabalho — Pipeline CI/CD

## Identificação
- **Repositório:** https://github.com/Pitas05/pipeline-cicd-python
- **Página publicada:** https://pitas05.github.io/pipeline-cicd-python/
- **Integrante:** Eduardo Pitas de Souza — Pitas05

## Etapa 1 — Repositório criado
- **Commit:** `e118ef9`
- **O que foi feito:** Repositório público `pipeline-cicd-python` criado no GitHub, com README e estrutura inicial do projeto.

## Etapa 2 — Código Python
- **Commit:** `e118ef9`
- **Arquivo criado:** `app.py`
- **O que o programa faz:** O programa disponibiliza quatro operações matemáticas: soma, subtração, multiplicação e divisão. Cada função recebe dois números. A divisão verifica se o divisor é zero e, nesse caso, informa o erro por meio de `ValueError`.

| Função | Recebe | Devolve |
| --- | --- | --- |
| `somar(a, b)` | Dois números | A soma |
| `subtrair(a, b)` | Dois números | A diferença |
| `multiplicar(a, b)` | Dois números | O produto |
| `dividir(a, b)` | Dois números | O quociente ou `ValueError` se b for zero |

## Etapa 3 — Testes automatizados
- **Commit:** `e118ef9`
- **Arquivo:** `tests/test_app.py`

| Teste | O que verifica | Valor esperado |
| --- | --- | --- |
| `test_somar_positivos` | Soma de 2 e 3 | 5 |
| `test_somar_negativos` | Soma de -2 e -3 | -5 |
| `test_subtrair` | Subtração de 8 por 3 | 5 |
| `test_multiplicar` | Multiplicação de 4 por 3 | 12 |
| `test_dividir` | Divisão de 10 por 2 | 5 |
| `test_dividir_por_zero` | Tratamento de divisor zero | `ValueError` |

## Etapa 4 — Workflow de integração contínua (CI)
- **Commit:** `e118ef9`
- **Link da execução:** https://github.com/Pitas05/pipeline-cicd-python/actions/runs/46787311556
- **Evento:** `push` na branch `main` ou `pull_request` direcionado à `main`.
- **Trecho do log:** Conferir na execução as linhas reais que mostram `Ran 6 tests` e `OK`.
- **Papel de `on`, `jobs` e `steps`:** `on` define os eventos que iniciam o workflow. `jobs` organiza os trabalhos executados. `steps` são as ações e comandos executados em sequência dentro de cada job.

## Etapa 5 — Falha controlada e correção
- **Commit com erro proposital:** `1e8820a`
- **Alteração realizada:** A função `somar` foi modificada temporariamente para subtrair os valores em vez de somá-los.
- **Link da execução com falha:** https://github.com/Pitas05/pipeline-cicd-python/actions/runs/46789694586
- **Trecho do log:** Conferir na execução o `FAIL` e o `AssertionError` apresentados pelo teste.
- **Valor obtido e valor esperado:** Conferir os valores exatos no log da execução.
- **Por que falhou:** A implementação foi alterada propositalmente e deixou de devolver o resultado esperado, então a asserção do teste não passou.
- **Commit de correção:** `9a8f1fa`
- **Link da execução após correção:** https://github.com/Pitas05/pipeline-cicd-python/actions/runs/46791056760

## Etapa 6 — Publicação no GitHub Pages
- **Commit que adicionou a publicação:** `e118ef9`
- **Link da execução:** https://github.com/Pitas05/pipeline-cicd-python/actions/runs/46787311556
- **Endereço da página:** https://pitas05.github.io/pipeline-cicd-python/
- **Commit exibido na página:** Conferir o identificador exibido na página publicada.
- **Caminho do commit até a página:** O push inicia o workflow. O job `testes` configura Python e executa os testes. Se todos passarem, o job `publicar` prepara o HTML, envia o artefato e o GitHub Pages disponibiliza a página.

## Etapa 7 — Bloqueio da publicação
- **Commit com teste falhando:** `1e8820a`
- **Link da execução:** https://github.com/Pitas05/pipeline-cicd-python/actions/runs/46789694586
- **Estado do job de testes:** `failure`.
- **Estado do job de publicação:** `skipped` (confirmar na execução).
- **Commit exibido na página antes da correção:** Conferir na página publicada antes da correção.
- **Linha que impediu a publicação:** `needs: testes` no job `publicar`. Ela exige que o job `testes` termine com sucesso antes de iniciar a publicação.
- **Commit de correção:** `9a8f1fa`
- **Link da execução após correção:** https://github.com/Pitas05/pipeline-cicd-python/actions/runs/46791056760
- **Commit exibido na página depois da correção:** Conferir na página publicada após a correção.

## Etapa 8 — Documentação final
- **Commit final do README e deste registro:** Pendente — preencher depois de salvar e enviar a versão final do registro ao GitHub.

## Dificuldades encontradas
- **Problema:** A primeira configuração da publicação no GitHub Pages apresentou falha porque era necessário habilitar a opção de publicação por GitHub Actions.
- **Como resolvemos:** Acessamos as configurações do repositório, selecionamos GitHub Actions como fonte de publicação e executamos novamente o workflow.
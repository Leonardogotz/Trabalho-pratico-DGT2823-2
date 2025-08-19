### DGT2823 — Trabalho Prático (Pandas)

Este repositório contém as microatividades (1 a 5) e o Trabalho Prático de limpeza de dados usando Python e Pandas.

#### Estrutura
- `data/pico_web.csv`: dataset base (com valores inválidos propositalmente)
- `src/trabalho_pratico.py`: script com todas as etapas solicitadas
- `requirements.txt`: dependências
- `docs/documentacao.md`: documentação do projeto (exporte para PDF e anexe ao repositório)

#### Ambiente (Windows/PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

#### Execução
```powershell
python .\src\trabalho_pratico.py | cat
```

Ao final da execução, um arquivo limpo será salvo em `data/pico_web_limpo.csv`.

#### Exportar documentação para PDF
- Abra `docs/documentacao.md` no VS Code/Editor e exporte para PDF (ou use o recurso de imprimir em PDF do sistema).
- Renomeie para `documentacao.pdf` e mantenha o arquivo no diretório `docs/` do repositório.

#### Observações
- O script demonstra os erros esperados ao converter datas e realiza as correções conforme solicitado (substituições, conversões e remoção de nulos).
- O separador `;` e `engine='python'` são utilizados na leitura do CSV.


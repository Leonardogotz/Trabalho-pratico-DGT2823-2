### Documentação — DGT2823 (Microatividades e Trabalho Prático)

#### Microatividade 1 — Ler CSV com Pandas
- Biblioteca: `pandas`
- Leitura: `pd.read_csv('data/pico_web.csv', sep=';', engine='python', encoding='utf-8')`
- Exibição: impressão do `DataFrame` em tela.

#### Microatividade 2 — Subconjunto de Dados
- Subconjunto de 3 colunas: `['ID', 'Date', 'Calories']`
- Método: indexação por lista de colunas e `copy()`.

#### Microatividade 3 — Configurar Máximo de Linhas
- `pd.set_option('display.max_rows', 9999)`
- Exibição completa: `df.to_string()`.

#### Microatividade 4 — Primeiras/Últimas N Linhas
- `df.head(10)` e `df.tail(10)`

#### Microatividade 5 — Informações Gerais
- `df.info()` para colunas, tipos e memória
- Totais: `df.shape`
- Nulos por coluna: `df.isna().sum()`
- Tipos: `df.dtypes`
- Memória detalhada: `df.memory_usage(deep=True).sum()`

---

### Trabalho Prático — Limpeza do Conjunto de Dados
1) Copiar o `DataFrame` original.
2) Substituir nulos em `Calories` por `0`.
3) Substituir nulos em `Date` por `1900/01/01` e tentar `to_datetime` com formato `"'%Y/%m/%d'"` (erro esperado, pois o placeholder não tem aspas).
4) Reverter `1900/01/01` para `NaN`.
5) Corrigir especificamente `20201226` para o padrão com aspas: `"'2020/12/26'"`.
6) Converter `Date` para datetime: `pd.to_datetime(..., format="'%Y/%m/%d'", errors='coerce')`.
7) Remover registros com nulos em `Date` (linha 22 do dataset original).
8) Salvar dataset limpo em `data/pico_web_limpo.csv`.

Observação: O uso de aspas simples nas datas do CSV exige o formato `"'%Y/%m/%d'"` durante a conversão, alinhado ao roteiro da prática.

---

### Como Reproduzir
1) Criar ambiente, instalar dependências e executar o script `src/trabalho_pratico.py`.
2) Verificar saídas no console (inclui demonstração dos erros esperados e correções) e o arquivo `data/pico_web_limpo.csv`.

---

### Evidências Esperadas
- Leitura do CSV e exibição do conteúdo.
- Subconjunto com 3 colunas.
- Alteração de `display.max_rows` e uso de `to_string()`.
- Uso de `head(10)` e `tail(10)`.
- `info()`, contagem de nulos, tipos e memória.
- Limpeza de `Calories` e `Date`, conversão para datetime e remoção de nulos.


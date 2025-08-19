from __future__ import annotations

from pathlib import Path
import pandas as pd


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "pico_web.csv"


def print_section(title: str) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def microatividade_1() -> pd.DataFrame:
    print_section("Microatividade 1: Leitura do CSV com pandas.read_csv")
    df = pd.read_csv(DATA_FILE, sep=";", engine="python", encoding="utf-8")
    print(df)
    return df


def microatividade_2(df: pd.DataFrame) -> pd.DataFrame:
    print_section("Microatividade 2: Subconjunto de dados (3 colunas)")
    subset_columns = ["ID", "Date", "Calories"]
    subset_df = df[subset_columns].copy()
    print(subset_df)
    return subset_df


def microatividade_3(df: pd.DataFrame) -> None:
    print_section("Microatividade 3: Configurar max_rows e exibir com to_string()")
    pd.set_option("display.max_rows", 9999)
    print(df.to_string())


def microatividade_4(df: pd.DataFrame) -> None:
    print_section("Microatividade 4: Primeiras e últimas 10 linhas")
    print("Primeiras 10 linhas:")
    print(df.head(10))
    print("\nÚltimas 10 linhas:")
    print(df.tail(10))


def microatividade_5(df: pd.DataFrame) -> None:
    print_section("Microatividade 5: Informações gerais do conjunto de dados")
    print("df.info():")
    df.info()

    total_linhas, total_colunas = df.shape
    print(f"\nTotal de linhas: {total_linhas}")
    print(f"Total de colunas: {total_colunas}")

    print("\nQuantidade de dados nulos por coluna:")
    print(df.isna().sum())

    print("\nTipo de dado de cada coluna:")
    print(df.dtypes)

    memoria_bytes = df.memory_usage(deep=True).sum()
    print(f"\nMemória utilizada: {memoria_bytes} bytes")


def trabalho_pratico(df_original: pd.DataFrame) -> pd.DataFrame:
    print_section("Trabalho Prático: Limpeza e transformação dos dados")
    df = df_original.copy()

    # Substituir NaN em Calories por 0
    print("Substituindo valores nulos de 'Calories' por 0...")
    df["Calories"] = df["Calories"].fillna(0)
    print(df[["ID", "Calories"]].head(10))

    # Substituir NaN em Date por '1900/01/01'
    print("\nSubstituindo valores nulos de 'Date' por '1900/01/01'...")
    df["Date"] = df["Date"].fillna("1900/01/01")
    print(df[["ID", "Date"]].head(12))

    # Tentar converter para datetime usando o formato com aspas simples
    # Isso deve gerar erro por causa do valor '1900/01/01' que não tem aspas
    print("\nTentando converter 'Date' em datetime com formato ""'%Y/%m/%d'"" (erro esperado)...")
    try:
        _ = pd.to_datetime(df["Date"], format="'%Y/%m/%d'")
    except Exception as exc:  # tipo amplo apenas para exibir o erro esperado
        print("Erro esperado:")
        print(exc)

    # Substituir o placeholder pela ausência de valor novamente (NaN)
    print("\nSubstituindo '1900/01/01' por NaN...")
    df["Date"] = df["Date"].replace("1900/01/01", pd.NA)
    print(df[["ID", "Date"]].iloc[20:24])

    # Tratar o valor específico sem aspas '20201226' para o formato com aspas
    print("\nAjustando o valor específico '20201226' para o padrão com aspas...")
    df["Date"] = df["Date"].replace("20201226", "'2020/12/26'")
    print(df.loc[df["ID"] == 26, ["ID", "Date"]])

    # Converter todos os valores de Date para datetime usando o formato com aspas simples
    print("\nConvertendo coluna 'Date' para datetime...")
    df["Date"] = pd.to_datetime(df["Date"], format="'%Y/%m/%d'", errors="coerce")
    print(df[["ID", "Date"]].head(12))

    # Remover registros com NaT em Date
    print("\nRemovendo registros com valores nulos em 'Date' (após conversão)...")
    df = df.dropna(subset=["Date"])  # linha 22 deverá ser removida
    print(df[["ID", "Date"]].tail(12))

    # Salvar resultado limpo (opcional)
    output_file = DATA_FILE.parent / "pico_web_limpo.csv"
    print(f"\nSalvando dataframe limpo em: {output_file}")
    df.to_csv(output_file, sep=";", index=False, date_format="%Y/%m/%d")

    return df


def main() -> None:
    # Microatividades
    df = microatividade_1()
    _ = microatividade_2(df)
    microatividade_3(df)
    microatividade_4(df)
    microatividade_5(df)

    # Trabalho prático (limpeza)
    df_limpo = trabalho_pratico(df)

    print_section("Resultado Final: preview do dataframe limpo")
    print(df_limpo.head(15))


if __name__ == "__main__":
    main()



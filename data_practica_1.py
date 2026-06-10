import sqlite3
import pandas as pd
import re
from datetime import datetime


def load_csv_to_sqlite(csv_path: str, db_path: str = ":memory:") -> sqlite3.Connection:
    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(db_path)
    df.to_sql("members", conn, if_exists="replace", index=False)
    return conn


def read_from_sqlite(conn: sqlite3.Connection) -> pd.DataFrame:
    return pd.read_sql("SELECT * FROM members", conn)


def clean_phone_numbers(df: pd.DataFrame) -> pd.DataFrame:
    # 1) Elimina +62 
    pattern_plus62 = r'\+62'

    # 2) Elimina paréntesis y guion
    pattern_brackets_dash = r'[\(\)\-]'

    # 3) Elimina espacios vacíos
    pattern_spaces = r'\s+'

    def clean(phone):
        if pd.isna(phone):
            return phone
        phone = str(phone)
        phone = re.sub(pattern_plus62, '', phone)       
        phone = re.sub(pattern_brackets_dash, '', phone) 
        phone = re.sub(pattern_spaces, '', phone)     
        return phone.strip()

    df['phone_number'] = df['phone_number'].apply(clean)
    return df


def show_matches(df: pd.DataFrame) -> None:
    phones = df['phone_number'].dropna().astype(str)

    con_plus62 = phones[phones.str.contains(r'\+62', regex=True)]
    print(f"\nNúmeros encontrados con +62 ({len(con_plus62)} en total, mostrando 5):")
    print(con_plus62.head(5).to_string(index=False))

    con_parentesis = phones[phones.str.contains(r'[\(\)]', regex=True)]
    print(f"\nNúmeros encontrados con paréntesis ({len(con_parentesis)} en total, mostrando 5):")
    print(con_parentesis.head(5).to_string(index=False))

    con_espacios = phones[phones.str.contains(r'\s', regex=True)]
    print(f"\nNúmeros con espacios ({len(con_espacios)} en total, mostrando 5):")
    print(con_espacios.head(5).to_string(index=False))


def run_etl(csv_path: str) -> pd.DataFrame:
    conn = load_csv_to_sqlite(csv_path)
    df = read_from_sqlite(conn)

    print("\n=== ANTES DE LIMPIAR ===")
    show_matches(df)

    print(f"\nTodos los números antes de limpiar ({len(df)} en total, mostrando 5):")
    print(df['phone_number'].head(5).to_string(index=False))

    df = clean_phone_numbers(df)

    print("\n=== DESPUÉS DE LIMPIAR ===")
    print(f"\nNúmeros después de limpiar ({len(df)} en total, mostrando 5):")
    print(df['phone_number'].head(5).to_string(index=False))

    phones_clean = df['phone_number'].dropna().astype(str)
    longitudes = phones_clean.str.len()

    validos = phones_clean[longitudes == 10]
    invalidos = phones_clean[longitudes != 10]

    print("\n=== VALIDACIÓN DE 10 DÍGITOS ===")
    print(f"\nNúmeros válidos con 10 dígitos ({len(validos)} en total, mostrando 5):")
    print(validos.head(5).to_string(index=False))

    print(f"\nNúmeros inválidos (distinto de 10 dígitos) ({len(invalidos)} en total, mostrando 5):")
    if len(invalidos) > 0:
        print(invalidos.head(5).to_string(index=False))
    else:
        print("Ninguno — todos los números tienen 10 dígitos")

    conn.close()
    return df


if __name__ == "__main__":
    df_result = run_etl("https://raw.githubusercontent.com/IsacNM/manejo_datos/refs/heads/main/members.csv")
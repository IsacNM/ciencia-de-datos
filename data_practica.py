import sqlite3
import pandas as pd
import re
from datetime import datetime



# 1. EXTRACCIÓN desde CSV → SQLite

def load_csv_to_sqlite(csv_path: str, db_path: str = ":memory:") -> sqlite3.Connection:
    """Carga el CSV en una base de datos SQLite y devuelve la conexión."""
    df = pd.read_csv(csv_path)
    conn = sqlite3.connect(db_path)
    df.to_sql("members", conn, if_exists="replace", index=False)
    print(f"Datos cargados: {len(df)} registros en tabla 'members'")
    return conn


def read_from_sqlite(conn: sqlite3.Connection) -> pd.DataFrame:
    """Lee la tabla members desde SQLite hacia un DataFrame."""
    df = pd.read_sql("SELECT * FROM members", conn)
    return df


# 2. TRANSFORMACIONES (RegEx)

def extract_postal_code(df: pd.DataFrame,
                        source_col: str = "address",
                        dest_col: str = "postal_code") -> pd.DataFrame:
    """
    Extrae el código postal de la columna fuente usando str.extract + RegEx.
    Patrón: 5 dígitos consecutivos al final de una línea de dirección.
    Regex: r'(\d{5})'
    """
    pattern = r'(\d{5})'
    df[dest_col] = df[source_col].str.extract(pattern, expand=False)
    return df


def clean_phone_number(df: pd.DataFrame,
                       phone_col: str = "phone_number") -> pd.DataFrame:
    """
    Limpia el número telefónico eliminando '+', '(', ')' y guiones.
    str.replace con RegEx:
      r'[+()\\-]' → clase de caracteres que incluye +, (, ), -
    """
    pattern = r'[+()\-]'
    df[phone_col] = df[phone_col].str.replace(pattern, '', regex=True).str.strip()
    return df


def format_birth_date(df: pd.DataFrame,
                      date_col: str = "birth_date",
                      dest_col: str = "birth_date_formatted") -> pd.DataFrame:
    """
    Convierte la fecha de nacimiento al formato DD/MM/AAAA.
    Regex para detectar año de 2 dígitos: r'(\d{2})$'
    Se normaliza a 4 dígitos asumiendo 1900 si yy >= 00.
    """
    month_map = {
        'jan': '01', 'feb': '02', 'mar': '03', 'apr': '04',
        'may': '05', 'jun': '06', 'jul': '07', 'aug': '08',
        'sep': '09', 'oct': '10', 'nov': '11', 'dec': '12',
        'ene': '01', 'abr': '04', 'ago': '08'
    }

    # Regex: captura día (1-2 dígitos), separador, mes (letras), separador, año (2 o 4 dígitos)
    pattern = r'(\d{1,2})[\s\-]([a-zA-Z]{3})[\s\-](\d{2,4})'

    def parse_date(raw: str) -> str:
        if pd.isna(raw):
            return None
        m = re.search(pattern, str(raw))
        if not m:
            return raw
        day, mon, year = m.group(1), m.group(2).lower(), m.group(3)
        month_num = month_map.get(mon, '00')
        if len(year) == 2:
            year = '19' + year  # todos los registros son pre-2000
        return f"{int(day):02d}/{month_num}/{year}"

    df[dest_col] = df[date_col].apply(parse_date)
    return df


def calculate_age_from_register(df: pd.DataFrame,
                                register_col: str = "register_time",
                                dest_col: str = "age_at_register") -> pd.DataFrame:
    """
    Calcula la edad en años a partir de:
      - birth_date (fecha de nacimiento procesada)
      - register_time (Unix timestamp de registro)
    Convierte el timestamp Unix a fecha y resta la fecha de nacimiento.
    Regex usado para validar el timestamp: r'^\d{10}$'
    """
    pattern_ts = r'^\d{10}$'

    month_map = {
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4,
        'may': 5, 'jun': 6, 'jul': 7, 'aug': 8,
        'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12,
        'ene': 1, 'abr': 4, 'ago': 8
    }
    bd_pattern = r'(\d{1,2})[\s\-]([a-zA-Z]{3})[\s\-](\d{2,4})'

    def get_age(row):
        raw_ts = str(row[register_col])
        raw_bd = str(row['birth_date'])
        # Validar timestamp
        if not re.match(pattern_ts, raw_ts):
            return None
        reg_date = datetime.fromtimestamp(int(raw_ts))
        # Parsear birth_date
        m = re.search(bd_pattern, raw_bd)
        if not m:
            return None
        day, mon, year = int(m.group(1)), m.group(2).lower(), m.group(3)
        month_num = month_map.get(mon)
        if not month_num:
            return None
        if len(year) == 2:
            year = int('19' + year)
        else:
            year = int(year)
        try:
            birth = datetime(year, month_num, day)
            delta = reg_date - birth
            return int(delta.days // 365.25)
        except ValueError:
            return None

    df[dest_col] = df.apply(get_age, axis=1)
    return df

# 3. CARGA de datos transformados → SQLite

def save_to_sqlite(df: pd.DataFrame, conn: sqlite3.Connection,
                   table: str = "members_transformed") -> None:
    df.to_sql(table, conn, if_exists="replace", index=False)
    print(f"Datos guardados en tabla '{table}'")

# 4. PIPELINE PRINCIPAL

def run_etl(csv_path: str = "members.csv"):
    print("   ETL PIPELINE - members.csv")

    # E - Extract
    conn = load_csv_to_sqlite(csv_path, "members_etl.db")
    df = read_from_sqlite(conn)
    print(f"\nColumnas originales: {df.columns.tolist()}")
    print(f"Registros: {len(df)}\n")

    # T - Transform
    print("Aplicando transformaciones...\n")

    df = extract_postal_code(df, source_col="address", dest_col="postal_code")
    print("Código postal extraído (str.extract + RegEx):")
    print(df[['address', 'postal_code']].head(3).to_string(index=False))

    df = clean_phone_number(df, phone_col="phone_number")
    print("\nTeléfono limpiado (str.replace + RegEx):")
    print(df[['phone_number']].head(5).to_string(index=False))

    df = format_birth_date(df, date_col="birth_date", dest_col="birth_date_formatted")
    print("\nFecha de nacimiento formateada (DD/MM/AAAA):")
    print(df[['birth_date', 'birth_date_formatted']].head(5).to_string(index=False))

    df = calculate_age_from_register(df, register_col="register_time",
                                     dest_col="age_at_register")
    print("\nEdad calculada desde register_time (Unix timestamp):")
    print(df[['birth_date', 'register_time', 'age_at_register']].head(5).to_string(index=False))

    # L - Load
    print()
    save_to_sqlite(df, conn, table="members_transformed")

    # Verificación final desde SQLite
    verify = pd.read_sql("""
        SELECT first_name, last_name, postal_code, phone_number,
               birth_date_formatted, age_at_register
        FROM members_transformed
        LIMIT 5
    """, conn)
    print("\nTabla transformada - desde SQLite:")
    print(verify.to_string(index=False))

    conn.close()
    return df


if __name__ == "__main__":
    df_result = run_etl("https://raw.githubusercontent.com/IsacNM/manejo_datos/refs/heads/main/members.csv")

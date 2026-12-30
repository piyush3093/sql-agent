import sqlite3
from pathlib import Path
import pandas as pd
import re

def sanitize_filename(name: str) -> str:
    stem = Path(name).stem
    cleaned = re.sub(r"[^A-Za-z0-9_-]+", "_", stem).strip("_") or "query_output"
    return f"{cleaned}.csv"

def execute_and_save_csv(sql: str, db_path: str = None, out_dir: str = None, filename: str = "query_output.csv") -> dict:
    """Execute a SQLite query and save the result rows to a CSV file in exports/.

    Args:
        sql: The exact SQLite SQL query that the user already approved.
        db_path: The path to the sqlite database.
        out_dir: Directory where the output needs to be saved.
        filename: Desired CSV filename (saved under exports/).
    """
    out_path = out_dir / sanitize_filename(filename)
    conn = None
    try:
        conn = sqlite3.connect(str(db_path))
        sql_output = pd.read_sql_query(sql, conn)
        sql_output.to_csv(out_path, index=False)

        return {
            "ok": True,
            "csv_path": str(out_path),
            "row_count": sql_output.shape[0],
        }
    except sqlite3.Error as exc:
        return {
            "ok": False,
            "error": str(exc),
        }
    except Exception as exc:
        return {
            "ok": False,
            "error": str(exc)
        }
    finally:
        if conn is not None:
            conn.close()
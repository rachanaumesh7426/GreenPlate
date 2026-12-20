
"""
upgrade_db.py — GreenPlate database migration helper.
"""

import sqlite3
import os

DB_PATH = os.path.join(
    os.path.dirname(__file__),
    'instance',
    'greenplate.db'
)


def _add_column_if_missing(cursor, table, column, definition):
    try:
        cursor.execute(
            f"ALTER TABLE {table} ADD COLUMN {column} {definition};"
        )
        print(f"  [OK] Added column '{column}' to '{table}'.")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e).lower():
            print(f"  [SKIP] Column '{column}' already exists.")
        else:
            raise


def upgrade_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        # NGO claim relationship
        _add_column_if_missing(
            cursor, 'food_donation', 'ngo_id',
            'INTEGER REFERENCES user(id)'
        )

        # Contact information
        _add_column_if_missing(
            cursor, 'user', 'phone', 'VARCHAR(15)'
        )

        # Location fields
        _add_column_if_missing(cursor, 'user', 'city', 'VARCHAR(100)')
        _add_column_if_missing(cursor, 'user', 'state', 'VARCHAR(100)')
        _add_column_if_missing(cursor, 'user', 'country', 'VARCHAR(100)')
        _add_column_if_missing(cursor, 'user', 'latitude', 'REAL')
        _add_column_if_missing(cursor, 'user', 'longitude', 'REAL')

        conn.commit()
        print("\nDatabase upgrade complete.")

    except Exception as e:
        conn.rollback()
        print(f"\nUpgrade failed: {e}")
        raise

    finally:
        conn.close()


if __name__ == '__main__':
    upgrade_db()

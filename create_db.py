"""
create_db.py
Tạo database MySQL nếu chưa tồn tại dựa trên DATABASE_URL trong .env
Sử dụng SQLAlchemy để phân tích URL và kết nối tới server để tạo database.
"""
dbname = url.database
import os
import argparse
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url


def ensure_database(database_url: str):
    url = make_url(database_url)

    if url.drivername.startswith('sqlite'):
        print('SQLite detected — no separate database creation required.')
        print(f'Using SQLite DB: {url.database}')
        return

    if not url.drivername.startswith('mysql'):
        print(f"Detected DB driver '{url.drivername}'. This script supports MySQL and SQLite.")
        raise SystemExit(1)

    dbname = url.database
    if not dbname:
        print('No database name found in DATABASE_URL. Please include the database name.')
        raise SystemExit(1)

    server_url = url.set(database=None)
    print(f'Connecting to server: {server_url}')
    print(f'Will create database: {dbname}')

    engine = create_engine(server_url)
    with engine.connect() as conn:
        try:
            conn = conn.execution_options(isolation_level='AUTOCOMMIT')
        except Exception:
            pass
        sql = text(f"CREATE DATABASE IF NOT EXISTS `{dbname}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        conn.execute(sql)

    print(f"Database '{dbname}' ensured (created if not existed).")


def create_tables(database_url: str):
    """Import models and create tables using SQLAlchemy metadata."""
    print('Creating tables from models...')
    engine_db = create_engine(database_url)
    try:
        # Import Base from app.models (declarative Base)
        from app.models import Base
    except Exception as e:
        print('Failed to import models from app.models:', e)
        raise
    Base.metadata.create_all(engine_db)
    print('Tables created (if they did not exist).')


def main():
    parser = argparse.ArgumentParser(description='Ensure DB exists and optionally create tables')
    parser.add_argument('--create-tables', action='store_true', help='Also create tables using app.models')
    args = parser.parse_args()

    load_dotenv()
    DATABASE_URL = os.getenv('DATABASE_URL')
    if not DATABASE_URL:
        print('No DATABASE_URL found in environment. Please set it in .env')
        raise SystemExit(1)

    ensure_database(DATABASE_URL)

    if args.create_tables:
        create_tables(DATABASE_URL)


if __name__ == '__main__':
    main()

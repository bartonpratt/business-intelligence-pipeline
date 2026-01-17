import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")

# --------------------------------------------------
# 1. Admin engine (NO database) – for CREATE DATABASE
# --------------------------------------------------
ADMIN_DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/postgres"
)

admin_engine = create_engine(
    ADMIN_DATABASE_URL,
    isolation_level="AUTOCOMMIT"
)

def create_database():
    with admin_engine.connect() as conn:
        conn.execute(text(f"CREATE DATABASE {DB_NAME}"))
        print(f"Database '{DB_NAME}' created.")

# --------------------------------------------------
# 2. App engine (WITH database)
# --------------------------------------------------
DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

# --------------------------------------------------
# 3. Schema setup
# --------------------------------------------------
def setup_schema():
    with engine.begin() as conn:

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id TEXT PRIMARY KEY,
            employee_name TEXT NOT NULL,
            department TEXT NOT NULL,
            region TEXT,
            leads INTEGER,
            sales INTEGER,
            transactions INTEGER,
            revenue NUMERIC(12,2),
            hire_date DATE
        );
        """))

        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS pipeline_runs (
                run_id UUID PRIMARY KEY,
                started_at TIMESTAMP NOT NULL,
                finished_at TIMESTAMP,
                status TEXT,
                source_type TEXT, -- database | sheets | csv
                rows_loaded INTEGER
            );

        """))

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS analysis_results (
            id SERIAL PRIMARY KEY,
            run_id TEXT REFERENCES pipeline_runs(run_id),
            metric_name TEXT,
            metric_value TEXT
        );
        """))

        conn.execute(text("""
        CREATE TABLE IF NOT EXISTS ai_insights (
            id SERIAL PRIMARY KEY,
            run_id TEXT REFERENCES pipeline_runs(run_id),
            overview TEXT,
            recommendations TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """))

    print("Schema ready.")

# --------------------------------------------------
# 4. Seed employee data (NULL-safe)
# --------------------------------------------------
def seed_employees():
    with engine.begin() as conn:
        conn.execute(text("""
        INSERT INTO employees (
            employee_id, employee_name, department,
            leads, sales, transactions, revenue,
            region, hire_date
        ) VALUES
        ('E001','John Mensah','Sales',45,12,8,15400.50,'West Africa','2022-03-15'),
        ('E002','Ama Boateng','Marketing',60,18,12,22100.00,'West Africa','2021-11-01'),
        ('E003','David Owusu','Sales',38,9,6,9800.75,'East Africa','2023-01-10'),
        ('E004','Sarah Kofi','Support',25,4,3,3200.00,'West Africa','2020-07-22'),
        ('E005','Michael Addo','Sales',50,20,15,27500.00,'South Africa','2019-05-30'),
        ('E006','Akosua Darko','Marketing',72,25,18,31500.90,NULL,'2022-09-05'),
        ('E007','Joseph Asante','Sales',NULL,14,10,18200.00,'East Africa','2021-02-18'),
        ('E008','Nana Yeboah','Finance',15,3,2,4500.00,'West Africa','2018-12-12'),
        ('E009','Patricia Agyeman','Sales',40,16,11,NULL,'South Africa','2023-06-01'),
        ('E010','Daniel Nyarko','Support',22,5,4,5100.00,'West Africa','2022-01-25')
        ON CONFLICT (employee_id) DO NOTHING;
        """))

    print("Employee data seeded.")

# --------------------------------------------------
# 5. Main
# --------------------------------------------------
if __name__ == "__main__":

    try:
        create_database()
    except Exception as e:
        print(f"Skipping database creation: {e}")

    setup_schema()
    seed_employees()

    print("Database setup complete.")

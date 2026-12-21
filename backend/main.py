import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://employee_user:employee_pass@localhost:5432/employee_db",
)
engine = create_engine(DATABASE_URL, pool_pre_ping=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS employees (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                department VARCHAR(100) NOT NULL
            )
        """))
        existing = connection.execute(text("SELECT COUNT(*) FROM employees")).scalar_one()
        if existing == 0:
            connection.execute(
                text("""
                    INSERT INTO employees (name, department)
                    VALUES (:name, :department), (:name2, :department2)
                """),
                {"name": "Rahul", "department": "IT",
                 "name2": "Amit", "department2": "HR"},
            )
    yield
    engine.dispose()


app = FastAPI(title="Employee Management API", version="1.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Employee Management API is running"}


@app.get("/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database unavailable")


@app.get("/employees")
def get_employees():
    try:
        with engine.connect() as connection:
            rows = connection.execute(
                text("SELECT id, name, department FROM employees ORDER BY id")
            ).mappings().all()
        return [dict(row) for row in rows]
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database unavailable")


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    try:
        with engine.connect() as connection:
            row = connection.execute(
                text("SELECT id, name, department FROM employees WHERE id = :employee_id"),
                {"employee_id": employee_id},
            ).mappings().first()
        if row is None:
            raise HTTPException(status_code=404, detail="Employee not found")
        return dict(row)
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database unavailable")

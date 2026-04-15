

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a01496e1aafb4faf93cf4f79456bc37b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYyMzIxNDgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4ZmFmLThiMDEtNzhhMi04ODk1LTM1Y2Q0YWE3MGM5ZiJdfSwicnciOnsibnMiOlsiMDE5ZDhmYWYtOGIwMS03OGEyLTg4OTUtMzVjZDRhYTcwYzlmIl19fSwicmlkIjoiMzRjMjVlNzQtOTdkMi00NGEzLTgyMTQtOWJmMzdjMmFlZDE2In0.PPkQWJhdot1xx6zGXK4QPFBnOm5jv2QyjsfHOq6rEmG6bVMZsEJRZO1YEJjWqTF0saLxjTF4MbFuAjM7FweKAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


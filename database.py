

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-462addefc7f54e79b51283c5f1cc24c4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUyMDg3NTQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ1MmFmLWM3MDEtN2U5MC1iNTEzLTQyY2E1OTNiYzI4ZiJdfSwicnciOnsibnMiOlsiMDE5ZDUyYWYtYzcwMS03ZTkwLWI1MTMtNDJjYTU5M2JjMjhmIl19fSwicmlkIjoiNjY4ZjJlYTQtZmYyMS00NzIyLWFhN2QtMGIxYmE1ZTRhZWM0In0.McQx9OTjuIZHfH51_vIR2fYaHhowVwllZmlU0RSpR4Mmcm3SFL8ruSMk0wP7SMSQBGn_5FF4mG0BJtr_jl3NDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


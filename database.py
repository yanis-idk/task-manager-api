from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker,declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

engine = create_async_engine(os.getenv("DATABASE_URL"))

localsession = sessionmaker(autoflush=False,autocommit=False,expire_on_commit=False,class_=AsyncSession,bind=engine)

base = declarative_base()


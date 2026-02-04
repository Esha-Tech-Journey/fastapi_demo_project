
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

try:
	from dotenv import load_dotenv

	load_dotenv()
except ImportError:
	pass

db_url = os.getenv(
	"DATABASE_URL", "postgresql://postgres:esha_1125@localhost:5432/fastapi_project"
)
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
 
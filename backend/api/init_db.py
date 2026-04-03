import sys
from pathlib import Path

from sqlalchemy.exc import IntegrityError

current_file = Path(__file__).resolve()
project_directory = current_file.parent.parent
sys.path.insert(0, str(project_directory))

from api.database import create_db_and_tables, get_db, seed_sample_data


def create_database_for_tests():
    db = next(get_db())
    create_db_and_tables()
    try:
        seed_sample_data(db)
    except (IntegrityError, Exception) as e:
        print(e)


create_database_for_tests()

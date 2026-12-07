
# Student Rooms

The application loads student and room data from JSON files into PostgreSQL, executes SQL queries to generate statistical reports, and exports the results in JSON or XML format.

## Reports

The program generates four reports:

1. Number of students in each room.
2. Five rooms with the lowest average student age.
3. Five rooms with the largest age difference.
4. Rooms containing students of different sexes.

## Requirements

- Python 3.14+
- Docker Desktop with Docker Compose

## Installation

1. Clone the repository.
2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate the virtual environment:

   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Database Setup

Start PostgreSQL using Docker Compose:

```bash
docker compose up -d
```

Create database tables (first-time setup):

```bash
docker compose exec -T db psql -U postgres -d student_rooms < schema.sql
```

The database connection settings:

- Host: localhost
- Port: 5433
- Database: student_rooms
- User: postgres
- Password: postgres

## Usage

Run the application from the project root directory:

```bash
python main.py --students data/students.json --rooms data/rooms.json --format json
```

To export results as XML:

```bash
python main.py --students data/students.json --rooms data/rooms.json --format xml
```

### Command-line arguments

- `--students` — path to the students JSON file.
- `--rooms` — path to the rooms JSON file.
- `--format` — output format: `json` or `xml`.

The generated reports are saved to `result.json` or `result.xml` in the project root directory.

**Note:** Each application run clears the existing room and student records before loading data from the specified files.

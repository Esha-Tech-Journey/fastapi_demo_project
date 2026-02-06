# FastAPI Demo Project

### folder structure

```
C:\Python Practice\fastapi_demo_project
├── .git/
├── app/
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   ├── base.py
│   │   ├── init_db.py
│   │   └── session.py
│   ├── dependencies/
│   │   └── db.py
│   ├── models/
│   │   └── product.py
│   ├── routers/
│   │   └── products.py
│   ├── schemas/
│   │   └── product.py
│   └── main.py
├── frontend/
│   ├── node_modules/   (not expanded)
│   ├── public/
│   │   ├── index.html
│   │   └── manifest.json
│   ├── src/
│   │   ├── App.css
│   │   ├── App.js
│   │   ├── TaglineSection.css
│   │   ├── TaglineSection.js
│   │   ├── index.css
│   │   └── index.js
│   ├── package-lock.json
│   └── package.json
├── myenv/
├── __pycache__/
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

## Description
A full-stack web application combining a FastAPI backend with a React frontend. This project demonstrates modern API development with PostgreSQL database integration and interactive user interfaces.

## Tech Stack
- **Backend**: FastAPI, SQLAlchemy, Uvicorn
- **Frontend**: React, JavaScript
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Environment Management**: python-dotenv

## Setup Instructions

### Backend:
1. Navigate to the project directory:
   ```bash
   cd "c:\Python Practice\fastapi_demo_project"

2. Activate the virtual environment:
    myenv\Scripts\activate

3. Install dependencies
    pip install -r requirements.txt

4. Create a .env file with your database credentials:
    ```
    DATABASE_URL=postgresql://username:password@localhost:5432/fastapi_project
    ```
    **⚠️ Never commit .env to version control. Add it to .gitignore**

5. Start the FastAPI server:
    uvicorn main:app --reload

### Frontend:
1. Navigate to the frontend directory:
    cd frontend

2. Install dependencies
    npm install

3. Start the React development server:
    npm start

### Environment Variables
Create a `.env` file in the project root with:
- `DATABASE_URL` - PostgreSQL connection string (format: `postgresql://username:password@host:port/dbname`)

**Security Note**: Never share or commit your .env file. Add it to .gitignore.

### API Docs
Once the FastAPI server is running, access the interactive API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

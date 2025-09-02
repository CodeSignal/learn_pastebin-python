# Pastebin Demo Application

A simple Pastebin-like application built with FastAPI, React, TypeScript. This application is intentionally built with minimal security measures for educational purposes in security courses.

## Features

- Code snippet creation and editing
- Support for multiple programming languages:
  - TypeScript
  - JavaScript
  - Python
  - Java
  - C++
- Syntax highlighting using CodeMirror
- File upload functionality
- Basic user authentication
- Unique URLs for each saved snippet
- SQLite database with SQLAlchemy ORM

## ⚠️ Security Notice

This application is deliberately built WITHOUT security measures for educational purposes. It contains various vulnerabilities including but not limited to:
- SQL Injection possibilities
- No input validation
- Weak authentication
- No CSRF protection
- Potential XSS vulnerabilities

DO NOT USE THIS IN PRODUCTION!

## Prerequisites

- Python 3.9 or higher
- Node.js (v14 or higher)
- npm (Node Package Manager)

## Installation

1. Clone the repository:
```bash
git clone [repository-url]
cd python-pastebin
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Install frontend dependencies:
```bash
cd frontend
npm install
cd ..
```

4. Start the backend and frontend development server:
```bash
python main.py
```

## Usage

1. Access the application at `http://localhost:8000`

2. Login with default credentials:
   - Username: `admin`
   - Password: `admin`

3. Create new snippets:
   - Enter a title
   - Select a programming language
   - Write or paste your code
   - Click "Save" to generate a unique URL

4. Upload files:
   - Click the file upload button
   - Select a text file
   - The content will be automatically loaded into the editor

5. Access saved snippets:
   - Use the generated URL (format: `/snippet/:id`)
   - Edit and save changes as needed

## API Endpoints

- `POST /api/auth/login` - User authentication
- `POST /api/auth/register` - User registration
- `POST /api/snippets` - Create/update snippets
- `GET /api/snippets/:id` - Retrieve a specific snippet

## Development

Both backend and frontend run on port 8000:
```bash
python main.py
```

## Contributing

This is a demo application for educational purposes. If you find any bugs or want to suggest improvements, please open an issue or submit a pull request.
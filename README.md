# PyFile Studio

A Python File Management Web Application built using Flask and Python's `pathlib` module.

## Live Demo
[Open PyFile Studio Live](https://pyfile-studio.vercel.app/)

## Features

- Create new files
- Read file contents
- Rename existing files
- Append content to files
- Overwrite file contents
- Delete files
- File explorer interface
- Search and manage files

## Tech Stack

- Python
- Flask
- pathlib
- HTML
- CSS
- JavaScript

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/prempatil1/PyFile-Studio.git
```

2. Navigate to the project folder:

```bash
cd PyFile-Studio/PyFile-Studio
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
PyFile-Studio/
├── PyFile-Studio/
│   ├── app.py
│   ├── requirements.txt
│   ├── README.txt
│   ├── templates/
│   │   └── index.html
│   └── workspace/
```

## How It Works

Flask handles frontend and backend communication, while Python's pathlib performs actual file operations. Files are stored locally in the workspace directory.

---

Built as a Python file-handling project.

from pathlib import Path
from flask import Flask, render_template, request, jsonify
from werkzeug.exceptions import BadRequest

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
WORKSPACE = BASE_DIR / "workspace"
WORKSPACE.mkdir(exist_ok=True)

DEFAULT_FILES = {
    "welcome.txt": "Welcome to PyFile Studio!\n\nThis app performs real Python pathlib operations:\n1. Create\n2. Read\n3. Update\n4. Delete",
    "project_plan.md": "# Python File Handling Project\n\n- Core module: pathlib.Path\n- Operations: Create, Read, Rename, Append, Overwrite, Delete",
    "changelog.txt": "v1.0 - Built CLI script using pathlib & os\nv2.0 - Connected the project to a Flask web interface",
}

def safe_path(filename: str) -> Path:
    # Only allow a simple filename; disallow folders and traversal.
    if not filename or filename in {".", ".."} or Path(filename).name != filename or "/" in filename or "\\\\" in filename:
        raise ValueError("Please provide a valid file name (no folders or paths).")
    return WORKSPACE / filename

def file_info(path: Path):
    stat = path.stat()
    return {
        "id": path.name,
        "name": path.name,
        "content": path.read_text(encoding="utf-8"),
        "updatedAt": __import__("datetime").datetime.fromtimestamp(stat.st_mtime).strftime("Updated %H:%M:%S"),
    }

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/files")
def list_files():
    files = []
    for path in sorted(WORKSPACE.iterdir()):
        if path.is_file():
            try:
                files.append(file_info(path))
            except UnicodeDecodeError:
                continue
    return jsonify(files=files)

@app.post("/api/files")
def create_file():
    data = request.get_json(silent=True) or {}
    try:
        path = safe_path(str(data.get("name", "")).strip())
        if path.exists():
            return jsonify(error="File already exists."), 409
        path.write_text(str(data.get("content", "")), encoding="utf-8")
        return jsonify(message="File created successfully.", name=path.name), 201
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

@app.get("/api/files/<path:filename>")
def read_file(filename):
    try:
        path = safe_path(filename)
        if not path.is_file():
            return jsonify(error="File does not exist."), 404
        return jsonify(name=path.name, content=path.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        return jsonify(error=str(exc) or "Unable to read this file."), 400

@app.patch("/api/files/<path:filename>")
def update_file(filename):
    data = request.get_json(silent=True) or {}
    try:
        path = safe_path(filename)
        if not path.is_file():
            return jsonify(error="File does not exist."), 404
        action = data.get("action")
        if action == "rename":
            new_path = safe_path(str(data.get("new_name", "")).strip())
            if new_path.exists():
                return jsonify(error="A file with that name already exists."), 409
            path.rename(new_path)
            return jsonify(message="File renamed successfully.", name=new_path.name)
        if action == "append":
            with path.open("a", encoding="utf-8") as file:
                if path.stat().st_size:
                    file.write("\\n")
                file.write(str(data.get("content", "")))
            return jsonify(message="Content appended successfully.")
        if action == "overwrite":
            path.write_text(str(data.get("content", "")), encoding="utf-8")
            return jsonify(message="File overwritten successfully.")
        return jsonify(error="Unknown update action."), 400
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

@app.delete("/api/files/<path:filename>")
def delete_file(filename):
    try:
        path = safe_path(filename)
        if not path.is_file():
            return jsonify(error="File does not exist."), 404
        path.unlink()
        return jsonify(message="File deleted successfully.")
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

@app.post("/api/reset")
def reset_workspace():
    for path in WORKSPACE.iterdir():
        if path.is_file():
            path.unlink()
    for name, content in DEFAULT_FILES.items():
        (WORKSPACE / name).write_text(content, encoding="utf-8")
    return jsonify(message="Sample files restored.")

if __name__ == "__main__":
    app.run(debug=True)

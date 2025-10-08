import os

# List of folders & files to create
paths = [
    "app/__init__.py",
    "app/main.py",
    "app/api/__init__.py",
    "app/api/v1/__init__.py",
    "app/api/v1/users.py",
    "app/core/__init__.py",
    "app/core/config.py",
    "app/models/__init__.py",
    "app/schemas/__init__.py",
    "app/services/__init__.py",
    "app/templates/",
    ".env",
    "requirements.txt",
    "README.md",
    "setup.py"
]

def create_project(base_dir="fastapi-template"):
    for path in paths:
        full_path = os.path.join(base_dir, path)
        if path.endswith("/"):  # It's a folder
            os.makedirs(full_path, exist_ok=True)
        else:  # It's a file
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            open(full_path, "a").close()
    print(f"✅ Project structure created at: {base_dir}")

if __name__ == "__main__":
    project_name = input("Enter project name (default: fastapi-template): ").strip() or "fastapi-template"
    create_project(project_name)

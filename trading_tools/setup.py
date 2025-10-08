from setuptools import setup, find_packages

setup(
    name="fastapi-template",
    version="0.1.0",
    packages=find_packages(),  # Automatically finds "app" and its submodules
    install_requires=[
        "fastapi",
        "uvicorn[standard]",
        "python-dotenv",
        "pydantic",
    ],
    python_requires=">=3.8",
)

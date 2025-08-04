from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="dumroo-admin-ai",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Python-based AI system for querying student data with role-based access control",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/dumroo-admin-ai",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8",
    install_requires=[
        "pandas>=2.0.0",
        "openai>=1.0.0",
        "python-dotenv>=1.0.0",
        "langchain>=0.1.0",
        "python-dateutil>=2.8.2"
    ],
    entry_points={
        "console_scripts": [
            "dumroo-admin=dumroo_admin_ai.app:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)

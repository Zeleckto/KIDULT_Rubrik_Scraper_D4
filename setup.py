"""setup.py"""
from setuptools import setup, find_packages

setup(
    name="kidult-rubric",
    version="1.0.0",
    description="Data-driven rubric for scoring toy products on adult (kidult) market fit",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Smartivity Analysis Team",
    python_requires=">=3.9",
    packages=find_packages(exclude=["examples", "tests*"]),
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "pandas>=2.0.0",
        "lxml>=4.9.0",
    ],
    extras_require={
        "dev": ["pytest>=7.0", "black", "ruff"],
    },
    entry_points={
        "console_scripts": [
            "kidult-score = kidult_rubric.cli:main",
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Topic :: Scientific/Engineering",
    ],
)

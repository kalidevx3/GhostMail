from setuptools import setup, find_packages

setup(
    name="ghostmail",
    version="1.0",
    packages=find_packages(),
    install_requires=[
        "typer",
        "rich",
        "requests",
        "playwright"
    ],
    entry_points={
        "console_scripts": [
            "ghostmail=ghostmail.main:app"
        ]
    },
)
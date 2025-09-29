"""
Setup do RPG Game
"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="rpg_game",
    version="1.0.0",
    author="Seu Nome",
    description="Jogo de RPG de combate por turnos em Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/seu-usuario/rpg-game",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "rpg-game=main:main",
        ],
    },
)
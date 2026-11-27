from pathlib import Path

from setuptools import find_packages, setup

_PROJECT_ROOT = Path(__file__).resolve().parent
_REQUIREMENTS_FILE = _PROJECT_ROOT / "requirements.txt"


def read_requirements() -> list:
    """Read runtime dependencies from requirements.txt (the single source of truth)."""
    requirements = []
    with _REQUIREMENTS_FILE.open(encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            # Strip a trailing inline comment (e.g. "pkg>=1.0  # reason").
            line = line.split(" #", 1)[0].strip()
            if line:
                requirements.append(line)
    return requirements


setup(
    name="crisis-investment-researcher",
    version="0.3.0",
    description="Crisis Investment Researcher — Exa-powered research with dual MD+PDF export",
    author="Crisis Investment Research System",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "exa-mcp=src.server.mcp_server:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Financial and Insurance Industry",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)
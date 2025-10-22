"""Setup configuration for Automobile Sales Analysis Dashboard"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="automobile-sales-analysis",
    version="1.0.0",
    author="XYZAutomotives",
    description="A data analysis and visualization dashboard for understanding recession impact on automobile sales",
    long_description=long_description,
    long_description_content_type="text/markdown",
    python_requires=">=3.8,<3.14",
    install_requires=[
        "streamlit>=1.0.0",
        "pandas>=1.3.0",
        "numpy>=1.21.0",
        "matplotlib>=3.4.0",
        "seaborn>=0.11.0",
        "plotly>=5.0.0",
        "python-dateutil>=2.8.0",
    ],
    extras_require={
        "dev": [
            "scikit-learn>=0.24.0",
            "scipy>=1.7.0",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Business/Finance",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
)

#!/usr/bin/env python3
"""
Setup script for AADI - Autonomous, Absolute, Dynamic Intelligence
Personal AI Agent System
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="aadi-agent",
    version="1.0.0",
    author="AADI Development Team",
    author_email="aadi@example.com",
    description="AADI - Autonomous, Absolute, Dynamic Intelligence - Personal AI Agent",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/aadi-agent",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Communications :: Chat",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "aadi=main_interface:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.md", "*.txt"],
    },
    keywords="ai, agent, personal, assistant, automation, intelligence",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/aadi-agent/issues",
        "Source": "https://github.com/yourusername/aadi-agent",
        "Documentation": "https://github.com/yourusername/aadi-agent/blob/main/README.md",
    },
)

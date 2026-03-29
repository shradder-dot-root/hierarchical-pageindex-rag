from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="hierarchical-pageindex-rag",
    version="1.0.0",
    author="shradder-dot-root",
    author_email="",
    description="Hierarchical tree-based Vectorless RAG using Ollama and PageIndex",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/shradder-dot-root/hierarchical-pageindex-rag",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "vectorless-rag=main:main",
        ],
    },
    keywords="rag vectorless pageindex llm ollama pdf chatbot nlp",
    project_urls={
        "Bug Reports": "https://github.com/shradder-dot-root/hierarchical-pageindex-rag/issues",
        "Source": "https://github.com/shradder-dot-root/hierarchical-pageindex-rag",
        "Documentation": "https://github.com/shradder-dot-root/hierarchical-pageindex-rag#readme",
    },
)

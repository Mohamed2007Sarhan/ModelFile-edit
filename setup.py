from setuptools import setup, find_packages

setup(
    name="advanced-ollama-editor",
    version="1.0.0",
    author="AI Developer",
    author_email="ai.developer@example.com",
    description="A powerful GUI application for editing Ollama model files",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/advanced-ollama-editor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        # This application uses only standard library modules
    ],
    entry_points={
        "console_scripts": [
            "ollama-editor=run_editor:main",
        ],
    },
)
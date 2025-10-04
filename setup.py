from setuptools import setup, find_packages

setup(
    name="summarize_code_files",
    version='0.1',
    packages=find_packages(),
    install_requires=[
        # Required Packages (I think os is already in there)
    ],
    entry_points={
        "console_scripts": [
            "summarize_files = summarize_code_files:summarize",
        ],
    },
)
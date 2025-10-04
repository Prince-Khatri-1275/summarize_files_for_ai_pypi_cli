from setuptools import setup, find_packages

setup(
    name="summarize_code_files",
    version="0.2.0",
    description="Small CLI to collect code/text snippets from a project for debugging/sharing.",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "summarize-files = summarize_code_files.cli:main",
            "summarize-select = summarize_code_files.cli:main_select",
        ],
    },
)

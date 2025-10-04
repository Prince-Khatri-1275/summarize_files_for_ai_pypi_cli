from setuptools import setup, find_packages

setup(
    name="summarize_code_files",
    version="0.2.1",
    description="CLI to collect code/text snippets for debugging or sharing.",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[],
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "summarize-files = summarize_code_files.cli_crawl:main",
            "summarize-select = summarize_code_files.cli_select:main",
        ],
    },
)

from setuptools import setup, find_packages

with open("README.md", "r") as fh:
    description = fh.read()

setup(
    name="sbml2net",
    version="0.0.1",
    description="create networks from .sbml",
    long_description=description,
    long_description_content_type="text/markdown",
    author="Dr. Thomas J. Booth",
    author_email="thoboo@dtu.dk",
    packages=find_packages(),
    install_requires=[
        
        ],
    python_requires=">=3.10",
    entry_points={
        "console_scripts": [
            "sbml2net=sbml2net.main:main",
        ],
    },
)


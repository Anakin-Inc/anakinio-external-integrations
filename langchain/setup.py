"""Setup configuration for langchain-anakin package."""

from setuptools import setup, find_packages

setup(
    packages=find_packages(include=["langchain_anakin", "langchain_anakin.*"]),
    package_data={
        "langchain_anakin": ["py.typed"],
    },
)

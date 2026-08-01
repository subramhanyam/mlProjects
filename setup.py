from setuptools import find_packages, setup
from typing import List

def get_requirements(file_path: str) -> List[str]:
    """This function will return the list of requirements"""
    req = list()
    with open(file_path) as file_obj:
        
        with open("requirements.txt","r") as obj:
            for x in obj:
                req.append(x.strip())
                if "-e ." in req:
                    req.remove("-e .")

    return req

        
setup(
    name="mlProjects",
    version="0.0.1",
    author="Subbu",
    author_email="subbu@example.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt")
)
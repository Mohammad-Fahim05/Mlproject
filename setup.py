from setuptools import find_packages, setup
from typing import List

def get_requirements(file_path: str) -> List[str]:
    with open(file_path) as file_obj:
        requirements = [req.strip() for req in file_obj.readlines() if req.strip()]
        if '-e .' in requirements:
            requirements.remove('-e .')
    return requirements

setup(
    name="mlproject",
    version='0.0.1',
    author='Fahim',
    author_email='fahimfiroz2005@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)

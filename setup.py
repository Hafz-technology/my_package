from setuptools import setup, find_packages

setup(
    name="my_package",
    version='0.1.0',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    insall_requires=['numpy'],
    url='https://github.com/hafz-technology/my_package',
    author='Khalil Hafz',
    author_email='khalilhafz@gmail.com'
    
    
)
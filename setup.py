from setuptools import setup

with open("README.md", "r", encoding="utf8") as fh:
    long_description = fh.read()

setup(
    name='ilbuilder',
    version='0.1.0',
    packages=['ilbuilder'],
    requires=[
        'colorama',
        'rushlib',
        'rushclis',
        'rushdata'
    ],
    description='python builder',
    author='ndrzy',
    author_email='dandan0019@outlook.com',
    python_requires='>=3.10',
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/meatdumplings0019/rushlib",

    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ]
)
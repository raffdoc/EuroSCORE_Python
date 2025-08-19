from setuptools import setup, find_packages

setup(
    name='euroscore_ii',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        # List your project dependencies here, e.g., 'numpy',
    ],
    description='A Python package for calculating EuroSCORE II and ACEF scores.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/euroscore_ii',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)

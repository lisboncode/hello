from setuptools import setup, find_packages

setup(
    name='hello',
    version='1.0.0',
    description='Hello Distribution Module',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your@email.com',
    url='https://github.com/youruser/hello',
    license='MIT',
    keywords='example hello setuptools',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.7',
    py_modules=['hello'],
    include_package_data=True,
    entry_points={
        'console_scripts': [
            'hello=hello:main',
        ],
    },
)
from setuptools import setup, find_packages

setup(
    name='referral-management-service',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'fastapi',
        'uvicorn',
        'sqlalchemy',
        'pydantic',
        # Other dependencies from requirements.txt
    ],
    entry_points={
        'console_scripts': [
            'referral-service=referral_management_service.main:start_service',
        ],
    },
)
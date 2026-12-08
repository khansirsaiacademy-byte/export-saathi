from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

# get version from __version__ variable in export_saathi/__init__.py
from export_saathi import __version__ as version

setup(
    name="export_saathi",
    version=version,
    description="Moradabad exporters ke liye ERPNext custom app: Karigar job-work, costing, export documents, buyer orders, catalog, WhatsApp registry.",
    author="Khan Sir's AI Academy",
    author_email="khansirsaiacademy@gmail.com",
    packages=find_packages(),
    zip_safe=False,
    include_package_data=True,
    install_requires=install_requires,
)

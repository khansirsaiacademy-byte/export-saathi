import re
from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = [line.strip() for line in f if line.strip() and not line.startswith("#")]

# Version __init__.py se padho bina package import kiye -
# build time par package abhi install nahi hota, import fail hota hai.
with open("export_saathi/__init__.py") as f:
    version = re.search(r'__version__ = "([^"]+)"', f.read()).group(1)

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

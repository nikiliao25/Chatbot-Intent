from setuptools import setup, find_packages

setup(
    name="chatbot-intent",
    version="1.0.0",
    description="Chatbot with Intent Recognition using TF-IDF and Cosine Similarity",
    author="Your Name",
    python_requires=">=3.8",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "flask>=3.0",
        "scikit-learn>=1.3",
    ],
    extras_require={
        "dev": ["pytest>=7.0"],
    },
)

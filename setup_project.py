# setup_project.py

import os

folders = [
    "data", "notebooks", "src", "models", "reports/eda_plots", "deployments"
]

files = [
    "src/preprocessing.py",
    "src/train_model.py",
    "src/evaluate.py",
    "src/infer.py",
    "deployments/app.py",
    "reports/classification_report.txt",
    "README.md",
    ".gitignore",
    "requirements.txt"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    with open(file, 'w') as f:
        pass

print("✅ Project structure created.")

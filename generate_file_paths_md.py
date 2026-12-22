import os
import sys
import urllib.parse

DEFAULT_ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT_MD = "file_paths.md"
SCRIPT_NAME = os.path.basename(__file__)

# Set your GitHub raw base URL
GITHUB_RAW_BASE = "https://raw.githubusercontent.com/ia-p16/p16_public/main/"

# Allow folder to be specified as a parameter
if len(sys.argv) > 1:
    ROOT_DIR = os.path.abspath(sys.argv[1])
else:
    ROOT_DIR = DEFAULT_ROOT

def should_ignore_dir(dirname):
    return dirname.startswith(".git")

def is_pdf(filename):
    return filename.lower().endswith(".pdf")

with open(OUTPUT_MD, "w") as md_file:
    md_file.write("# Raw PDF File URLs\n\n")
    for root, dirs, files in os.walk(ROOT_DIR):
        # Ignore dirs starting with 'git'
        dirs[:] = [d for d in dirs if not should_ignore_dir(d)]

        pdf_files = [
            file for file in files
            if file != OUTPUT_MD and file != SCRIPT_NAME and is_pdf(file)
        ]
        if not pdf_files:
            continue

        # Folder heading, relative to the root being scanned
        folder_name = os.path.relpath(root, ROOT_DIR).replace(os.sep, "/")
        if folder_name == ".":
            folder_name = os.path.basename(ROOT_DIR)
        md_file.write(f"## {folder_name}\n")

        for file in pdf_files:
            rel_path = os.path.relpath(os.path.join(root, file), DEFAULT_ROOT)
            rel_path_url = rel_path.replace(os.sep, "/")
            encoded_url = urllib.parse.quote(rel_path_url)
            full_url = GITHUB_RAW_BASE + encoded_url
            md_file.write(f"- [{rel_path_url}]({full_url})\n")
        md_file.write("\n")

print(f"PDF file URLs written to {OUTPUT_MD}")

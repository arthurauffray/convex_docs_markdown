#!/usr/bin/env python3
import os
import shutil
import subprocess
from pathlib import Path

REPO_URL = "https://github.com/get-convex/convex-backend.git"
TMP_DIR = Path("tmp/convex-backend")
DOCS_SOURCE = TMP_DIR / "npm-packages" / "docs" / "docs"
DOCS_DEST = Path("docs")
STRUCTURE_FILE = Path("structure.md")

def run_command(cmd, cwd=None):
    print(f"Running: {cmd}")
    subprocess.run(cmd, shell=True, check=True, cwd=cwd)

def sync_repo():
    if TMP_DIR.exists():
        print(f"Directory {TMP_DIR} exists, removing it for a fresh clone...")
        shutil.rmtree(TMP_DIR)
    
    print("Cloning the convex-backend repository...")
    run_command(f"git clone --depth 1 --filter=blob:none --sparse {REPO_URL} {TMP_DIR}")
    
    print("Fetching sparse checkout for npm-packages/docs...")
    run_command("git sparse-checkout set npm-packages/docs", cwd=TMP_DIR)

def copy_docs():
    if DOCS_DEST.exists():
        print(f"Removing old {DOCS_DEST} directory...")
        shutil.rmtree(DOCS_DEST)
    
    print(f"Copying docs from {DOCS_SOURCE} to {DOCS_DEST}...")
    shutil.copytree(DOCS_SOURCE, DOCS_DEST)

def get_sorted_items(directory: Path) -> tuple[list[Path], list[Path]]:
    """Get sorted directories and files from a directory."""
    items = list(directory.iterdir())
    dirs = sorted([item for item in items if item.is_dir() and not item.name.startswith('.')])
    files = sorted([item for item in items if item.is_file() and item.suffix in ('.md', '.mdx')])
    return dirs, files

def generate_structure():
    """Generate the structure.md content."""
    lines = []
    lines.append("# Convex API Documentation Structure\n")
    lines.append("This document describes the structure of the Convex documentation.\n")
    lines.append("## Hierarchy\n")
    lines.append("The documentation is organized by concepts and features.\n")
    lines.append("---\n")
    lines.append("## Full Structure\n")
    
    def process_dir(directory: Path, indent: int = 0):
        dirs, files = get_sorted_items(directory)
        indent_str = "  " * indent
        
        for d in dirs:
            dir_files_count = len(list(d.glob("**/*.md"))) + len(list(d.glob("**/*.mdx")))
            lines.append(f"{indent_str}- 📁 **{d.name}** ({dir_files_count} docs)")
            
            intro_file = d / f"{d.name}.mdx"
            if not intro_file.exists():
                intro_file = d / f"{d.name}.md"
            
            if intro_file.exists():
                lines.append(f"{indent_str}  - 📄 `{intro_file.name}` *(intro)*")
            
            # Recurse
            process_dir(d, indent + 1)
            
        for f in files:
            # Skip if it's the intro file of its parent directory, as we might have printed it above
            if directory != DOCS_DEST and f.stem == directory.name:
                continue
            lines.append(f"{indent_str}- 📄 `{f.name}`")

    process_dir(DOCS_DEST)
    
    content = "\n".join(lines)
    STRUCTURE_FILE.write_text(content)
    print(f"Generated {STRUCTURE_FILE}")
    print(f"Total lines: {len(content.splitlines())}")

def main():
    sync_repo()
    copy_docs()
    generate_structure()
    print("Done! The docs have been synchronized and structure regenerated.")

if __name__ == "__main__":
    main()

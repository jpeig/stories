import os

ROOT_DIR = r"d:\Stories\stories"
OUTPUT_DIR = os.path.join(ROOT_DIR, "output")
STORIES_DIR = os.path.join(ROOT_DIR, "STORIES")

EXCLUDE_DIRS = {
    "STORIES",
    "output",
    ".git",
    "node_modules",
    "_archive",
    ".gemini" # Also excluding internal folder just in case
}

def ensure_output_dir():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"Created output directory at {OUTPUT_DIR}")

def write_separator(f, filepath):
    rel_path = os.path.relpath(filepath, ROOT_DIR)
    f.write("\n")
    f.write("-" * 80 + "\n")
    f.write(f"# File: {rel_path}\n")
    f.write("-" * 80 + "\n")
    f.write("\n")

def consolidate_global():
    output_file = os.path.join(OUTPUT_DIR, "master.md")
    print(f"Consolidating global files and script to {output_file}...")
    
    with open(output_file, "w", encoding="utf-8") as outfile:
        # Include the script itself first or just find it in the walk
        script_file = os.path.basename(__file__)
        
        # Walk from root
        for root, dirs, files in os.walk(ROOT_DIR):
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            
            for file in files:
                full_path = os.path.join(root, file)
                # Include .md files OR the script itself
                if file.lower().endswith(".md") or file == script_file:
                    try:
                        with open(full_path, "r", encoding="utf-8") as infile:
                            content = infile.read()
                            write_separator(outfile, full_path)
                            # Wrap script content in a code block if it's the script
                            if file == script_file:
                                outfile.write("```python\n")
                                outfile.write(content)
                                outfile.write("\n```\n")
                            else:
                                outfile.write(content)
                                outfile.write("\n")
                    except Exception as e:
                        print(f"Error reading {full_path}: {e}")

def consolidate_stories():
    if not os.path.exists(STORIES_DIR):
        print(f"Stories directory not found at {STORIES_DIR}")
        return

    print("Consolidating stories...")
    # Iterate immediate subdirectories of STORIES
    for item in os.listdir(STORIES_DIR):
        story_path = os.path.join(STORIES_DIR, item)
        if os.path.isdir(story_path):
            story_name = item
            output_file = os.path.join(OUTPUT_DIR, f"{story_name}.md")
            print(f"  Processing story: {story_name} -> {output_file}")
            
            with open(output_file, "w", encoding="utf-8") as outfile:
                for root, dirs, files in os.walk(story_path):
                    for file in files:
                        if file.lower().endswith(".md"):
                            full_path = os.path.join(root, file)
                            try:
                                with open(full_path, "r", encoding="utf-8") as infile:
                                    content = infile.read()
                                    write_separator(outfile, full_path)
                                    outfile.write(content)
                                    outfile.write("\n")
                            except Exception as e:
                                print(f"Error reading {full_path}: {e}")

def main():
    ensure_output_dir()
    consolidate_global()
    consolidate_stories()
    print("Done!")

if __name__ == "__main__":
    main()

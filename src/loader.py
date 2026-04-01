import os

def load_repo(repo_path):

    code_files = []

    for root, dirs, files in os.walk(repo_path):

        for file in files:

            if file.endswith(".py"):

                path = os.path.join(root,file)

                try:
                    with open(path,"r",encoding="utf-8") as f:
                        content = f.read()
                        code_files.append(content)
                except Exception as e:
                    print(f"Error reading {path}: {e}")
                    # Try with different encoding
                    try:
                        with open(path,"r",encoding="latin-1") as f:
                            content = f.read()
                            code_files.append(content)
                    except Exception as e2:
                        print(f"Failed with latin-1 too: {e2}")

    return code_files


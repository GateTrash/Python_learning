from pathlib import Path
project = Path("Work_with_files/Pathlib_learning")
def file_info(path: Path):
    if not path.exists():
        print("file doesn't exist")
        return
    if not path.is_file():
        print("The passed item is not a file")
        return
    if path.absolute(): print("the path is absolute!")
    else: print("the path isn't absolute")

    print(f"File: {path.name}")
    print(f"name file: {path.stem}")
    print(f"file extention: {path.suffix}")
    print(f"Parent folder: {path.parent}")
    print(path.resolve().parent)

def create_project_structure(project_name: str, base_dir: Path):
    if not base_dir.exists():
        print("directory doesn't exist") 
        return                                                  
    PROJECT_DIR = base_dir / project_name
    logs = PROJECT_DIR / "Logs"
    config = PROJECT_DIR / "Config"
    data_input = PROJECT_DIR / "Data" / "input"
    data_output = PROJECT_DIR / "Data" / "output"

    logs.mkdir(exist_ok=True, parents=True)
    config.mkdir(exist_ok=True, parents=True)
    data_input.mkdir(exist_ok=True, parents=True)
    data_output.mkdir(exist_ok=True, parents=True)
create_project_structure("Article", project)
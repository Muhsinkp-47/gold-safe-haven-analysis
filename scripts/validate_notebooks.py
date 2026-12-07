from pathlib import Path
import nbformat

notebook_folder = Path("notebooks")

notebooks = list(notebook_folder.glob("*.ipynb"))

if not notebooks:
    raise FileNotFoundError("No Jupyter notebooks found!")

for notebook_path in notebooks:

    print(f"Checking: {notebook_path}")

    notebook = nbformat.read(
        notebook_path,
        as_version=4
    )

    # Validate notebook structure
    nbformat.validate(notebook)

    # Check Python syntax in code cells
    for cell_number, cell in enumerate(notebook.cells):

        if cell.cell_type == "code":

            try:
                compile(
                    cell.source,
                    f"{notebook_path}:cell {cell_number}",
                    "exec"
                )

            except SyntaxError as error:
                raise SyntaxError(
                    f"Error in {notebook_path}, "
                    f"cell {cell_number}: {error}"
                )

    print("Notebook passed validation!")

print("All notebooks passed successfully!")
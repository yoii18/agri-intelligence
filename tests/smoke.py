from pathlib import Path


def test_project_readme_exists():
    root = Path(__file__).resolve().parent[1]
    assert (root / "README.md").is_file()

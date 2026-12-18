from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib  # type: ignore[no-redef]


def get_version(package_name: str = 'brocoli') -> str:
    # 1. Check metadata if installed (standard or editable)
    try:
        return version(package_name)
    except PackageNotFoundError:
        pass

    # 2. Fallback to pyproject.toml when running from source tree
    # Assumes this file is located in mon_app/ (e.g. mon_app/version.py)
    pyproject_path = Path(__file__).resolve().parent.parent / 'pyproject.toml'
    if pyproject_path.is_file():
        with open(pyproject_path, 'rb') as f:
            data = tomllib.load(f)
            project_data = data.get('project', {})
            if 'version' in project_data:
                return str(project_data['version'])

    return '0.0.0.dev0'


def application_name() -> str:
    return f'brocoli-{get_version()}'


__version__ = get_version()

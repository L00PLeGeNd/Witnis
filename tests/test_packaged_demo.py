from pathlib import Path

from witnis.cli import _packaged_demo_root


def test_packaged_demo_root_ships_inside_package() -> None:
    root = _packaged_demo_root()
    assert root.is_dir()
    assert (root / "auth.py").is_file()
    assert (root / "app.py").is_file()
    # Must not depend on repo-root fixtures/ when installed.
    assert "site-packages" in str(root) or (Path(__file__).resolve().parents[1] / "src" / "witnis" / "demo" / "mini_py").resolve() == root.resolve()

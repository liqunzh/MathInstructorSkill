"""Package the staged skill source as math-instructor.zip."""

import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]


def package():
    result = subprocess.check_output(["git", "ls-files", "-z", "--", "SKILL.md", "assets", "scripts"], cwd=ROOT)
    sources = [os.fsdecode(name) for name in result.split(b"\0") if name]
    if "SKILL.md" not in sources:
        raise SystemExit("Stage SKILL.md, assets, and scripts with git add first.")

    with TemporaryDirectory(dir=ROOT) as temporary:
        bundle = Path(temporary) / "math-instructor.zip"
        with ZipFile(bundle, "w") as archive:
            for name in sources:
                data = subprocess.check_output(["git", "show", ":" + name], cwd=ROOT)
                entry = ZipInfo("math-instructor/" + name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
        bundle.replace(ROOT / bundle.name)


if __name__ == "__main__":
    package()

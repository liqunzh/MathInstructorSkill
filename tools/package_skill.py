"""Package the staged skill source and refresh the Copilot workspace copy."""

import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
COPILOT = Path(".github/skills/math-instructor")


def tracked(*paths):
    result = subprocess.check_output(["git", "ls-files", "-z", "--", *paths], cwd=ROOT)
    return [Path(os.fsdecode(name)) for name in result.split(b"\0") if name]


def package():
    sources = tracked("SKILL.md", "assets", "scripts")
    if Path("SKILL.md") not in sources:
        raise SystemExit("Stage SKILL.md, assets, and scripts with git add first.")

    with TemporaryDirectory(dir=ROOT) as temporary:
        bundle = Path(temporary) / "math-instructor.zip"
        with ZipFile(bundle, "w") as archive:
            for source in sources:
                name = source.as_posix()
                data = subprocess.check_output(["git", "show", ":" + name], cwd=ROOT)
                entry = ZipInfo("math-instructor/" + name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
                copy = ROOT / COPILOT / source
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_bytes(data)
        for old in tracked(COPILOT):
            if old.relative_to(COPILOT) not in sources:
                (ROOT / old).unlink(missing_ok=True)
        bundle.replace(ROOT / bundle.name)


if __name__ == "__main__":
    package()

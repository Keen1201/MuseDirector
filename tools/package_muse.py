"""Rebuild the standalone Muse download from the repository sources."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[1]
source = root / "skills/muse-director"
target = root / "downloads/MuseDirector-Muse.zip"
target.parent.mkdir(exist_ok=True)
with ZipFile(target, "w") as archive:
    for path in [root / "muse/muse-director/SKILL.md", source / "LICENSE",
                 *sorted((source / "notices").glob("*.txt"))]:
        name = path.relative_to(source) if path.is_relative_to(source) else Path(path.name)
        archive.writestr(ZipInfo("muse-director/" + name.as_posix()), path.read_bytes(),
                         compress_type=ZIP_DEFLATED)

"""Kontroller språkfilene og bygg en reproduserbar Longshot-mod."""
from pathlib import Path
import json, hashlib, re, tomllib, zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "translations/nb-NO"
TOKEN = re.compile(r"\{\{|\}\}|\{/?tag:\d+\.\d+(?::(?:[0-9a-f]{2})+)?\}")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplikat: {key}")
        result[key] = value
    return result


def structure(data):
    rows = json.loads(data.decode("utf-8"), object_pairs_hook=unique)
    signature = {}
    for key, text in rows.items():
        if not key or not isinstance(text, str) or not text.strip():
            raise ValueError(f"Tom tekst eller ID: {key}")
        plain = TOKEN.sub("", text)
        if re.search(r"[{}\x00-\x09\x0b-\x1f]", plain):
            raise ValueError(f"Ugyldig tegn eller kode i {key}")
        signature[key] = TOKEN.findall(text)
    return hashlib.sha256(json.dumps(signature, sort_keys=True).encode()).hexdigest()


def build():
    manifest = (ROOT / "mod.toml").read_bytes()
    config = tomllib.loads(manifest.decode())
    if config["gameLanguages"] != [dict(id="nb-NO", name="Norsk bokmål", base="en-US")]:
        raise ValueError("Feil språk i mod.toml")
    version = config["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Ugyldig versjon")
    expected = json.loads((ROOT / "tools/struktur.json").read_text("utf-8"))
    files = {"mod.toml": manifest, "RIGHTS.md": (ROOT / "RIGHTS.md").read_bytes(), "LES-MEG.txt": (ROOT / "docs/LES-MEG.txt").read_bytes()}
    actual = {p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob("*") if p.is_file()}
    if actual != set(expected):
        raise ValueError(f"Avvik i fillisten: {actual ^ set(expected)}")
    for name, digest in sorted(expected.items()):
        path = SOURCE / name
        if not path.resolve().is_relative_to(SOURCE.resolve()) or not name.endswith(".msbt.json"):
            raise ValueError(name)
        data = path.read_bytes()
        if structure(data) != digest:
            raise ValueError(f"Endrede tekst-ID-er eller kontrollkoder i {name}")
        files["languages/nb-NO/" + name] = data
    out = ROOT / "dist" / f"OOT-Norsk-Longshot-v{version}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w") as z:
        for name, data in files.items():
            entry = zipfile.ZipInfo("oot-norsk/" + name)
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)
    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    out.with_suffix(".zip.sha256").write_bytes(f"{digest}  {out.name}\n".encode())
    print(out.name, digest)


if __name__ == "__main__":
    build()

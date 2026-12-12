import json
from pathlib import Path

FILE_DATA = Path(__file__).parent / "data_pengguna.json"


def _baca():
    try:
        return json.loads(FILE_DATA.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}  # file belum ada atau rusak


def muat(kunci):
    return _baca().get(kunci, [])


def simpan(kunci, isi):
    data = _baca()
    data[kunci] = isi
    FILE_DATA.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
"""Thư mục sản phẩm `san_pham/`: xuất gói đăng thành zip + mục lục (chủ dự án chọn 29/11/2026)."""
import json
import zipfile

import pytest

from vp import export_tools as ex
from vp import package_tools as pk
from test_package import NEED, _fill, pproj  # noqa: F401


@pytest.fixture
def packed(pproj):
    pk.init(pproj)
    _fill(pproj)
    pk.build(pproj, check_gate=False)
    return pproj


@NEED
def test_export_creates_zip_info_and_index(packed, tmp_path):
    root = tmp_path / "san_pham"
    d = ex.export(packed, check_gate=False, out_root=root)
    name = packed.name
    assert d == root / name
    z = d / f"{name}_goi_dang.zip"
    with zipfile.ZipFile(z) as f:
        names = sorted(f.namelist())
        assert f.testzip() is None
    assert names == sorted(f"{name}/{x}" for x in ex.FILES)
    assert "package_manifest.json" not in " ".join(names)
    assert (d / "thumbnail.jpg").is_file()
    info = json.loads((d / "info.json").read_text(encoding="utf-8"))
    assert info["title"] == "Vì sao nước biển lại mặn?" and info["zip"] == z.name
    assert info["zip_sha256"] == pk.sha256(z) and info["duration_s"] == pytest.approx(2.0, abs=0.1)
    idx = (root / "README.md").read_text(encoding="utf-8")
    assert "Vì sao nước biển lại mặn?" in idx and f"{name}/{z.name}" in idx


@NEED
def test_export_is_deterministic(packed, tmp_path):
    root = tmp_path / "san_pham"
    a = ex.export(packed, check_gate=False, out_root=root) / f"{packed.name}_goi_dang.zip"
    h = pk.sha256(a)
    ex.export(packed, check_gate=False, out_root=root)
    assert pk.sha256(a) == h


@NEED
def test_index_lists_all_products_newest_first(packed, tmp_path):
    root = tmp_path / "san_pham"
    ex.export(packed, check_gate=False, out_root=root)
    other = root / "video-cu"
    other.mkdir()
    (other / "info.json").write_text(json.dumps({"project": "video-cu", "title": "Video cũ", "duration_s": 30.0,
                                                 "exported_at": "2020-01-01T00:00:00+07:00", "zip": "video-cu_goi_dang.zip",
                                                 "zip_bytes": 1000, "qc_score": 90, "gates_open": 12, "gates_total": 12}),
                                     encoding="utf-8")
    ex.write_index(root)
    idx = (root / "README.md").read_text(encoding="utf-8")
    assert idx.index("Vì sao nước biển lại mặn?") < idx.index("Video cũ")


def test_export_requires_package_gate(packed, tmp_path):
    with pytest.raises(ex.ExportError, match="package"):
        ex.export(packed, check_gate=True, out_root=tmp_path / "san_pham")


def test_export_refuses_stale_package(packed, tmp_path):
    (packed / "11_package" / "youtube.txt").write_text("đã sửa tay", encoding="utf-8")
    with pytest.raises(ex.ExportError, match="package build"):
        ex.export(packed, check_gate=False, out_root=tmp_path / "san_pham")


@NEED
def test_export_includes_translated_subtitles(pproj, tmp_path):
    pk.init(pproj)
    _fill(pproj)
    (pproj / "11_package" / "subtitles.en.srt").write_text("1\n00:00:00,500 --> 00:00:02,000\nHello.\n", encoding="utf-8")
    pk.build(pproj, check_gate=False)
    d = ex.export(pproj, check_gate=False, out_root=tmp_path / "san_pham")
    with zipfile.ZipFile(d / f"{pproj.name}_goi_dang.zip") as f:
        assert f"{pproj.name}/subtitles.en.srt" in f.namelist()

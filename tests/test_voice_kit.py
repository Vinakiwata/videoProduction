"""Bộ giọng mang về máy chủ dự án (VieNeu-TTS chạy trên Mac) và nhập kết quả về dự án (29/11/2026)."""
import json
import subprocess
import sys
import wave
import zipfile

import numpy as np
import pytest
import yaml

from vp import voice_kit as vk
from vp.voice import VoiceError, prepare_text, split_sentences

FAKE_VIENEU = '''
import wave, numpy as np
class Vieneu:
    def __init__(self, mode="v3turbo", **kw):
        self.mode = mode
    def infer(self, text, voice=None):
        n = int(48000 * (0.3 + 0.02 * len(text)))
        return (0.2 * np.sin(np.arange(n) / 48000 * 2 * np.pi * 180)).astype(np.float32)
    def save(self, audio, path):
        with wave.open(str(path), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
            w.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
'''


@pytest.fixture
def kproj(tmp_path):
    p = tmp_path / "projects" / "thu"
    (p / "00_brief").mkdir(parents=True)
    (p / "00_brief" / "brief.yaml").write_text(yaml.safe_dump({"brand": {"voice": "VieNeu-TTS v3 Turbo: Xuân Vĩnh"}},
                                                              allow_unicode=True), encoding="utf-8")
    (p / "01_script").mkdir()
    (p / "01_script" / "script.yaml").write_text(yaml.safe_dump({
        "pronunciation": {"cacbonic": "các bô ních"},
        "scenes": [{"id": "S01", "segments": [
            {"id": "S01-00", "kind": "silent", "text": ""},
            {"id": "S01-01", "kind": "voice", "text": "Mưa hoà tan khí cacbonic. Vì sao vậy?"},
            {"id": "S01-02", "kind": "voice", "text": "Muối ở lại!"}]}]}, allow_unicode=True), encoding="utf-8")
    return p


def test_kit_contents(kproj):
    z = vk.make_kit(kproj, takes=3)
    assert z.name == "thu_bo_giong.zip"
    with zipfile.ZipFile(z) as f:
        names = set(f.namelist())
        assert {"thu/doan_giong.json", "thu/tao_giong.py", "thu/HUONG_DAN.md"} <= names
        d = json.loads(f.read("thu/doan_giong.json"))
        guide = f.read("thu/HUONG_DAN.md").decode()
    assert d["voice"] == "Xuân Vĩnh" and d["takes"] == 3 and d["mode"] == "v3turbo"
    stems = [s["stem"] for s in d["sentences"]]
    assert stems == ["S01-01_s1", "S01-01_s2", "S01-02_s1"]
    assert d["sentences"][0]["text"] == split_sentences(prepare_text("Mưa hoà tan khí cacbonic. Vì sao vậy?",
                                                                      {"cacbonic": "các bô ních"}))[0]
    assert "các bô ních" in d["sentences"][0]["text"]
    assert "Documents/DEV_WORK_SUB/VieNeu-TTS/videoproduction" in guide and "thu_giong.zip" in guide
    assert "python3 videoproduction/thu/tao_giong.py" in guide and "source .venv/bin/activate" in guide
    assert "\n    python videoproduction" not in guide          # macOS không có lệnh `python`


def test_mac_script_runs_and_zips_results(kproj, tmp_path):
    z = vk.make_kit(kproj, takes=2)
    work = tmp_path / "mac"
    zipfile.ZipFile(z).extractall(work)
    fake = tmp_path / "fake"
    fake.mkdir()
    (fake / "vieneu.py").write_text(FAKE_VIENEU, encoding="utf-8")
    env = {"PYTHONPATH": str(fake), "PATH": "/usr/bin:/bin"}
    r = subprocess.run([sys.executable, str(work / "thu" / "tao_giong.py")], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr
    out = sorted(p.name for p in (work / "thu" / "ket_qua").glob("*.wav"))
    assert out == ["S01-01_s1_t1.wav", "S01-01_s1_t2.wav", "S01-01_s2_t1.wav", "S01-01_s2_t2.wav", "S01-02_s1_t1.wav", "S01-02_s1_t2.wav"]
    res = work / "thu" / "thu_giong.zip"
    assert res.is_file() and len(zipfile.ZipFile(res).namelist()) == 6
    # chạy lại: bỏ qua file đã có (tiếp tục khi bị ngắt giữa chừng)
    m = (work / "thu" / "ket_qua" / "S01-01_s1_t1.wav").stat().st_mtime_ns
    r = subprocess.run([sys.executable, str(work / "thu" / "tao_giong.py")], capture_output=True, text=True, env=env)
    assert r.returncode == 0 and (work / "thu" / "ket_qua" / "S01-01_s1_t1.wav").stat().st_mtime_ns == m


def _result_zip(tmp_path, names):
    z = tmp_path / "thu_giong.zip"
    with zipfile.ZipFile(z, "w") as f:
        for n in names:
            buf = tmp_path / "x.wav"
            with wave.open(str(buf), "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
                w.writeframes((np.zeros(4800)).astype("<i2").tobytes())
            f.write(buf, n)
    return z


def test_import_results(kproj, tmp_path):
    vk.make_kit(kproj, takes=1)
    z = _result_zip(tmp_path, ["ket_qua/S01-01_s1_t1.wav", "ket_qua/S01-01_s2_t1.wav", "S01-02_s1_t1.wav"])
    rep = vk.import_results(kproj, z)
    rec = kproj / "04_voice" / "recordings"
    assert sorted(p.name for p in rec.glob("*.wav")) == ["S01-01_s1_t1.wav", "S01-01_s2_t1.wav", "S01-02_s1_t1.wav"]
    assert rep["sentences"] == 3 and rep["files"] == 3


def test_import_reports_missing_sentence(kproj, tmp_path):
    vk.make_kit(kproj, takes=1)
    z = _result_zip(tmp_path, ["S01-01_s1_t1.wav", "S01-02_s1_t1.wav"])
    with pytest.raises(VoiceError, match="S01-01_s2"):
        vk.import_results(kproj, z)
    assert not (kproj / "04_voice" / "recordings").exists() or not list((kproj / "04_voice" / "recordings").glob("*"))


def test_import_ignores_unsafe_and_foreign_names(kproj, tmp_path):
    vk.make_kit(kproj, takes=1)
    z = _result_zip(tmp_path, ["S01-01_s1_t1.wav", "S01-01_s2_t1.wav", "S01-02_s1_t1.wav", "../../hack_t1.wav", "S09-09_s1_t1.wav"])
    rep = vk.import_results(kproj, z)
    rec = kproj / "04_voice" / "recordings"
    assert sorted(p.name for p in rec.glob("*")) == ["S01-01_s1_t1.wav", "S01-01_s2_t1.wav", "S01-02_s1_t1.wav"]
    assert set(rep["ignored"]) == {"../../hack_t1.wav", "S09-09_s1_t1.wav"}


def test_import_rejects_kit_from_changed_script(kproj, tmp_path):
    """Kịch bản đổi sau khi gửi bộ giọng → câu không còn khớp → từ chối nhập, đòi gửi bộ mới."""
    vk.make_kit(kproj, takes=1)
    s = kproj / "01_script" / "script.yaml"
    s.write_text(s.read_text(encoding="utf-8").replace("Muối ở lại!", "Muối ở lại mãi!"), encoding="utf-8")
    z = _result_zip(tmp_path, ["S01-01_s1_t1.wav", "S01-01_s2_t1.wav", "S01-02_s1_t1.wav"])
    with pytest.raises(VoiceError, match="voice kit"):
        vk.import_results(kproj, z)


def test_mac_script_discards_results_of_old_script(kproj, tmp_path):
    """Giải nén bộ mới đè lên thư mục cũ: câu đã đổi lời phải đọc lại, câu giữ nguyên thì giữ; file của câu đã bỏ không vào zip."""
    fake = tmp_path / "fake"
    fake.mkdir()
    (fake / "vieneu.py").write_text(FAKE_VIENEU, encoding="utf-8")
    env = {"PYTHONPATH": str(fake), "PATH": "/usr/bin:/bin"}
    work = tmp_path / "mac"
    zipfile.ZipFile(vk.make_kit(kproj, takes=1)).extractall(work)
    kq = work / "thu" / "ket_qua"
    assert subprocess.run([sys.executable, str(work / "thu" / "tao_giong.py")], env=env).returncode == 0
    keep = (kq / "S01-01_s1_t1.wav").stat().st_mtime_ns
    old = (kq / "S01-02_s1_t1.wav").read_bytes()
    s = kproj / "01_script" / "script.yaml"
    s.write_text(s.read_text(encoding="utf-8").replace("Muối ở lại!", "Muối ở lại mãi mãi trong biển!")
                 .replace("Vì sao vậy?", ""), encoding="utf-8")
    zipfile.ZipFile(vk.make_kit(kproj, takes=1)).extractall(work)
    assert subprocess.run([sys.executable, str(work / "thu" / "tao_giong.py")], env=env).returncode == 0
    assert (kq / "S01-01_s1_t1.wav").stat().st_mtime_ns == keep          # lời không đổi → giữ
    assert (kq / "S01-02_s1_t1.wav").read_bytes() != old                  # lời đổi → đọc lại
    names = sorted(zipfile.ZipFile(work / "thu" / "thu_giong.zip").namelist())
    assert names == ["ket_qua/S01-01_s1_t1.wav", "ket_qua/S01-02_s1_t1.wav"]   # S01-01_s2 đã bỏ


def test_mac_script_without_marker_rereads_everything(kproj, tmp_path):
    """Thư mục ket_qua từ bộ cũ (chưa có sổ ghi lời) → không tin file nào, đọc lại hết."""
    fake = tmp_path / "fake"
    fake.mkdir()
    (fake / "vieneu.py").write_text(FAKE_VIENEU, encoding="utf-8")
    env = {"PYTHONPATH": str(fake), "PATH": "/usr/bin:/bin"}
    work = tmp_path / "mac"
    zipfile.ZipFile(vk.make_kit(kproj, takes=1)).extractall(work)
    kq = work / "thu" / "ket_qua"
    kq.mkdir()
    (kq / "S01-02_s1_t1.wav").write_bytes(b"x" * 5000)
    assert subprocess.run([sys.executable, str(work / "thu" / "tao_giong.py")], env=env).returncode == 0
    assert (kq / "S01-02_s1_t1.wav").read_bytes() != b"x" * 5000


def _probe_proj(kproj):
    f = kproj / "01_script" / "script.yaml"
    d = yaml.safe_load(f.read_text(encoding="utf-8"))
    d["pronunciation"]["SpaceX"] = "xơ pây ích"
    d["pronunciation_probes"] = {"SpaceX": ["xơ pây ích", "xơ pết ích", "xơ pây ếch"]}
    d["scenes"][0]["segments"][1]["text"] = "SpaceX vừa được cấp phép. Vì sao vậy?"
    f.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return kproj


def test_kit_has_pronunciation_probes(kproj):
    z = vk.make_kit(_probe_proj(kproj), takes=1)
    with zipfile.ZipFile(z) as f:
        d = json.loads(f.read("thu/doan_giong.json"))
        guide = f.read("thu/HUONG_DAN.md").decode()
    probes = d["probes"]
    assert [p["stem"] for p in probes] == ["thu_SpaceX_1", "thu_SpaceX_2", "thu_SpaceX_3"]
    # câu thử = câu đầu tiên có từ đó trong kịch bản, thay bằng từng cách đọc
    assert [p["text"] for p in probes] == ["xơ pây ích vừa được cấp phép.", "xơ pết ích vừa được cấp phép.",
                                           "xơ pây ếch vừa được cấp phép."]
    assert "thu_SpaceX_2.wav" in guide and "xơ pết ích" in guide
    assert d["script_digest"] == vk._digest(vk.sentences(kproj))   # câu thử không đổi mã băm kịch bản


def test_mac_script_reads_probes_into_result_zip(kproj, tmp_path):
    z = vk.make_kit(_probe_proj(kproj), takes=1)
    work = tmp_path / "mac"
    zipfile.ZipFile(z).extractall(work)
    fake = tmp_path / "fake"
    fake.mkdir()
    (fake / "vieneu.py").write_text(FAKE_VIENEU, encoding="utf-8")
    r = subprocess.run([sys.executable, str(work / "thu" / "tao_giong.py")], capture_output=True, text=True,
                       env={"PYTHONPATH": str(fake), "PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stderr
    names = set(zipfile.ZipFile(work / "thu" / "thu_giong.zip").namelist())
    assert {"ket_qua/thu/thu_SpaceX_1.wav", "ket_qua/thu/thu_SpaceX_3.wav"} <= names
    rep = vk.import_results(kproj, work / "thu" / "thu_giong.zip")
    got = sorted(p.name for p in (kproj / "04_voice" / "thu_phat_am").glob("*.wav"))
    assert got == ["thu_SpaceX_1.wav", "thu_SpaceX_2.wav", "thu_SpaceX_3.wav"]
    assert rep["probes"] == 3 and rep["sentences"] == 3

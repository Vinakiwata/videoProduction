"""Bộ giọng mang về máy chủ dự án (29/11/2026): VieNeu-TTS chạy trên Mac của chủ dự án, không chạy trong phiên.
`voice kit` đóng gói danh sách câu (đã áp phát âm, tách câu đúng như `voice synth`) + script chạy trên Mac + hướng dẫn;
`voice nhap` nhận zip kết quả, kiểm đủ câu và đúng kịch bản hiện tại, chép vào 04_voice/recordings/ để
`voice synth --engine recording` xử lý như mọi giọng (cắt lặng, chọn lượt, nâng tông, chuẩn độ to)."""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import zipfile
from pathlib import Path

from vp.checks.files import load_yaml
from vp.checks.script import segments as script_segments
from vp.voice import DIR, VoiceError, prepare_text, split_sentences, voice_name

KIT = "bo_giong"
MAC_ROOT = "~/Documents/DEV_WORK_SUB/VieNeu-TTS/videoproduction"
STEM = re.compile(r"^(S\d+-\d+_s\d+)_t(\d+)\.wav$")


def sentences(project: Path) -> list[dict]:
    """Các câu cần đọc — đúng cách `voice synth` tách câu (phát âm đã áp)."""
    script = load_yaml(project, "01_script/script.yaml") or {}
    pron = (script.get("meta") or {}).get("pronunciation") or script.get("pronunciation") or {}
    out = []
    for _, seg in script_segments(script):
        if seg.get("kind") != "voice":
            continue
        for k, s in enumerate(split_sentences(prepare_text(seg["text"], pron)), 1):
            out.append({"stem": f"{seg['id']}_s{k}", "segment": seg["id"], "part": k, "text": s})
    return out


def probes(project: Path) -> list[dict]:
    """Câu thử phát âm (meta.pronunciation_probes: {từ: [cách đọc…]}): câu đầu tiên có từ đó, đọc theo từng cách.
    Chủ dự án nghe rồi chọn; không thuộc kịch bản nên không vào mã băm."""
    script = load_yaml(project, "01_script/script.yaml") or {}
    meta = script.get("meta") or {}
    pron = meta.get("pronunciation") or script.get("pronunciation") or {}
    want = meta.get("pronunciation_probes") or script.get("pronunciation_probes") or {}
    out = []
    for word, ways in want.items():
        sent = next((s for _, seg in script_segments(script) if seg.get("kind") == "voice"
                     for s in split_sentences(seg["text"]) if word in s), word)
        for k, way in enumerate(ways, 1):
            out.append({"stem": f"thu_{word}_{k}", "word": word, "way": way,
                        "text": prepare_text(sent, {**pron, word: way})})
    return out


def _digest(sents: list[dict]) -> str:
    return hashlib.sha256(json.dumps(sents, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


MAC_SCRIPT = r'''#!/usr/bin/env python3
"""Tạo giọng đọc bằng VieNeu-TTS trên máy của anh — sinh ra từ `python -m vp voice kit` (videoProduction).
Chạy trong môi trường đã cài VieNeu-TTS:  python3 tao_giong.py        (đọc mọi câu)
                                          python3 tao_giong.py --only S02-01,S04-03   (đọc lại riêng vài đoạn)
Kết quả: ket_qua/<mã câu>_t<lượt>.wav và file zip để gửi lại: <dự án>_giong.zip"""
import argparse
import json
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser(description="Tạo giọng đọc VieNeu-TTS cho videoProduction")
    ap.add_argument("--only", help="chỉ đọc lại các đoạn này, cách nhau dấu phẩy (vd. S02-01,S04-03)")
    a = ap.parse_args()
    d = json.loads((HERE / "doan_giong.json").read_text(encoding="utf-8"))
    out = HERE / "ket_qua"
    out.mkdir(exist_ok=True)
    only = {x.strip() for x in a.only.split(",")} if a.only else None
    sents = [s for s in d["sentences"] if not only or s["segment"] in only]
    # Sổ ghi lời đã đọc cho từng câu: giải nén bộ mới đè thư mục cũ thì câu đổi lời phải đọc lại.
    # Không có sổ (thư mục từ bộ cũ) → không tin file nào.
    so = out / "_loi_da_doc.json"
    try:
        da_doc = json.loads(so.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        da_doc = {}
    for s in d["sentences"]:
        if da_doc.get(s["stem"]) != s["text"] or (only and s["segment"] in only):
            for f in out.glob(f"{s['stem']}_t*.wav"):     # lời đổi, hoặc đọc lại theo --only
                f.unlink()
            da_doc.pop(s["stem"], None)
    try:
        from vieneu import Vieneu
    except ImportError:
        sys.exit("LỖI: chưa thấy thư viện vieneu. Hãy chạy lệnh trong môi trường đã cài VieNeu-TTS "
                 "(thư mục VieNeu-TTS, kích hoạt môi trường như lần trước), rồi chạy lại.")
    print(f"Nạp VieNeu-TTS ({d['mode']}), giọng {d['voice']} ...", flush=True)
    tts = Vieneu(mode=d["mode"])
    total, done = len(sents) * d["takes"], 0
    for s in sents:
        for k in range(1, d["takes"] + 1):
            f = out / f"{s['stem']}_t{k}.wav"
            done += 1
            if f.is_file() and f.stat().st_size > 1000:
                continue                                  # đã có (chạy tiếp sau khi bị ngắt)
            audio = tts.infer(s["text"], voice=d["voice"])
            tmp = out / f"{s['stem']}_t{k}.tmp.wav"
            tts.save(audio, str(tmp))
            tmp.replace(f)
            print(f"[{done}/{total}] {f.name}  {s['text'][:60]}", flush=True)
        da_doc[s["stem"]] = s["text"]
        so.write_text(json.dumps(da_doc, ensure_ascii=False, indent=1), encoding="utf-8")
    thu = out / "thu"
    for p in d.get("probes", []):                        # câu thử phát âm: mỗi cách đọc một file để nghe so
        thu.mkdir(exist_ok=True)
        f = thu / f"{p['stem']}.wav"
        if not only:
            tts.save(tts.infer(p["text"], voice=d["voice"]), str(f))
            print(f"[thử] {f.name}  {p['text'][:60]}", flush=True)
    stems = {s["stem"] for s in d["sentences"]}
    files = sorted(out.glob("*_t*.wav"))
    files = [f for f in files if not f.name.endswith(".tmp.wav") and f.name.rsplit("_t", 1)[0] in stems]
    res = HERE / f"{d['project']}_giong.zip"
    with zipfile.ZipFile(res, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f"ket_qua/{f.name}")
        for p in d.get("probes", []):
            f = thu / f"{p['stem']}.wav"
            if f.is_file():
                z.write(f, f"ket_qua/thu/{f.name}")
    print(f"\nXONG: {len(files)} file giọng. Gửi lại file này cho Claude: {res}")


if __name__ == "__main__":
    main()
'''

GUIDE = """# Hướng dẫn tạo giọng đọc — {project}

Bộ này có {n} câu × {takes} lượt = {total} file giọng. Giọng: VieNeu-TTS v3 Turbo, preset **{voice}**
(dây chuyền tự nâng tông +{pitch} nửa cung sau khi nhận về — anh không cần chỉnh gì).

## 1. Đặt file
Giải nén `{project}_bo_giong.zip` vào:

    {mac_root}/

Sau khi giải nén sẽ có thư mục `{mac_root}/{project}/` gồm `doan_giong.json`, `tao_giong.py`, `HUONG_DAN.md`.

## 2. Chạy
Mở Terminal, vào thư mục VieNeu-TTS (macOS không có lệnh `python`, chỉ có `python3`; VieNeu chạy trong môi trường riêng của thư mục):

    cd ~/Documents/DEV_WORK_SUB/VieNeu-TTS
    ls -a | grep -E "venv|uv.lock"

- Thấy `.venv`:

      source .venv/bin/activate
      python3 videoproduction/{project}/tao_giong.py

- Thấy `uv.lock` (không có `.venv`):

      uv run python videoproduction/{project}/tao_giong.py

- Không thấy gì: `python3 videoproduction/{project}/tao_giong.py` (báo thiếu thư viện vieneu thì gửi lỗi cho Claude).

- Mỗi câu đọc {takes} lượt; dây chuyền sẽ chọn lượt tốt nhất (tốc độ, cao độ đồng đều).
- Bị ngắt giữa chừng thì chạy lại đúng lệnh trên — file đã có sẽ được bỏ qua.
- Giải nén bộ mới đè lên thư mục cũ cũng được: câu nào đổi lời sẽ tự đọc lại, câu giữ nguyên thì giữ.
- Chỉ đọc lại vài đoạn: thêm `--only S02-01,S04-03` vào cuối lệnh chạy.

## 3. Gửi lại
Khi Terminal báo **XONG**, gửi lại cho Claude file:

    {mac_root}/{project}/{project}_giong.zip

(Claude sẽ kiểm đủ {n} câu, đúng kịch bản hiện tại, rồi đưa vào dự án. Nếu kịch bản đổi sau khi gửi bộ này,
Claude sẽ gửi bộ mới.)

{probes}## Danh sách câu
{table}
"""

PROBE_GUIDE = """## Nghe thử cách đọc
Script đọc thêm vài câu thử, lưu ở `{mac_root}/{project}/ket_qua/thu/`. Nghe rồi báo Claude cách nào đúng nhất
(file nằm sẵn trong gói gửi lại, không cần làm gì thêm). Kịch bản đang dùng cách đánh dấu ★.

| File | Từ | Cách đọc | Câu thử |
|---|---|---|---|
{rows}

"""


def _probe_guide(project: Path, ps: list[dict], name: str) -> str:
    if not ps:
        return ""
    script = load_yaml(project, "01_script/script.yaml") or {}
    pron = (script.get("meta") or {}).get("pronunciation") or script.get("pronunciation") or {}
    rows = "\n".join(f"| {p['stem']}.wav | {p['word']} | {p['way']}{' ★' if pron.get(p['word']) == p['way'] else ''} "
                     f"| {p['text']} |" for p in ps)
    return PROBE_GUIDE.format(mac_root=MAC_ROOT, project=name, rows=rows)


def make_kit(project: Path, takes: int = 3, out_dir: Path | None = None) -> Path:
    project = Path(project)
    brief = load_yaml(project, "00_brief/brief.yaml") or {}
    brand = brief.get("brand") or {}
    if not brand.get("voice"):
        raise VoiceError("brief.brand.voice chưa có — không biết dùng giọng nào")
    sents = sentences(project)
    if not sents:
        raise VoiceError("Kịch bản chưa có đoạn giọng nào (kind: voice)")
    name = project.name
    data = {"project": name, "mode": "v3turbo", "voice": voice_name(brand["voice"]), "takes": int(takes),
            "pitch_semitones_applied_later": float(brand.get("voice_pitch_semitones") or 0),
            "script_digest": _digest(sents), "sentences": sents, "probes": probes(project)}
    d = Path(out_dir or project / DIR / KIT)
    d.mkdir(parents=True, exist_ok=True)
    (d / "doan_giong.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    table = "\n".join(f"| {s['stem']} | {s['text']} |" for s in sents)
    guide = GUIDE.format(project=name, n=len(sents), takes=takes, total=len(sents) * takes, voice=data["voice"],
                         pitch=f"{data['pitch_semitones_applied_later']:g}".replace(".", ","), mac_root=MAC_ROOT,
                         probes=_probe_guide(project, data["probes"], name),
                         table="| Mã câu | Lời đọc |\n|---|---|\n" + table)
    z = d / f"{name}_bo_giong.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
        f.writestr(f"{name}/doan_giong.json", json.dumps(data, ensure_ascii=False, indent=1))
        f.writestr(f"{name}/tao_giong.py", MAC_SCRIPT)
        f.writestr(f"{name}/HUONG_DAN.md", guide)
    return z


def import_results(project: Path, zip_path: Path) -> dict:
    """Nhập zip kết quả từ Mac: chỉ nhận <mã câu>_t<lượt>.wav của bộ đã gửi; thiếu câu nào là từ chối cả gói."""
    project = Path(project)
    kit = project / DIR / KIT / "doan_giong.json"
    if not kit.is_file():
        raise VoiceError("Chưa có bộ giọng đã gửi (04_voice/bo_giong/doan_giong.json) — chạy `python -m vp voice kit` trước.")
    data = json.loads(kit.read_text(encoding="utf-8"))
    if _digest(sentences(project)) != data["script_digest"]:
        raise VoiceError("Kịch bản đã đổi sau khi gửi bộ giọng — câu không còn khớp. Chạy `python -m vp voice kit` để gửi bộ mới.")
    want = {s["stem"] for s in data["sentences"]}
    try:
        zf = zipfile.ZipFile(zip_path)
    except (OSError, zipfile.BadZipFile) as e:
        raise VoiceError(f"Không mở được {Path(zip_path).name}: {e}") from e
    take, ignored, probe = {}, [], {}
    probe_names = {f"{p['stem']}.wav" for p in data.get("probes", [])}
    with zf:
        for n in zf.namelist():
            base = n.rsplit("/", 1)[-1]
            m = STEM.match(base)
            if n.endswith("/") or not base:
                continue
            if base in probe_names and ".." not in n.split("/") and not n.startswith("/"):
                probe[base] = zf.read(n)
                continue
            if not m or ".." in n.split("/") or n.startswith("/") or m.group(1) not in want:
                ignored.append(n)
                continue
            take[base] = zf.read(n)
    have = {STEM.match(b).group(1) for b in take}
    miss = sorted(want - have)
    if miss:
        raise VoiceError(f"Gói giọng thiếu {len(miss)} câu: {', '.join(miss)} — chạy lại tao_giong.py (hoặc --only) rồi gửi lại.")
    rec = project / DIR / "recordings"
    if rec.is_dir():
        old = rec.parent / "recordings_cu"
        if old.exists():
            shutil.rmtree(old)
        rec.rename(old)                                     # giữ bản cũ để so, không xoá
    rec.mkdir(parents=True)
    for b, data_ in sorted(take.items()):
        (rec / b).write_bytes(data_)
    thu = project / DIR / "thu_phat_am"
    for b, data_ in sorted(probe.items()):
        thu.mkdir(exist_ok=True)
        (thu / b).write_bytes(data_)
    return {"sentences": len(want), "files": len(take), "ignored": ignored, "dir": str(rec), "probes": len(probe)}

"""Tool 09 — Mix âm thanh & ghép video: giọng + SFX tự tổng hợp → loudnorm −14 LUFS → ghép với video 08 (giữ nguyên hình).
Thiết kế: docs/superpowers/specs/2026-11-28-tool-mix-design.md"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile

from vp import mix, review, sfx
from vp.checks.files import load_yaml

DIR = "09_mix"
TARGET_I, TARGET_TP, TARGET_LRA = -14.0, -1.5, 11.0
MixError = mix.MixError


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def library_path(channel: str, channels_dir: Path | None = None) -> Path:
    from vp.channel import CHANNELS_DIR
    return Path(channels_dir or CHANNELS_DIR) / channel / "sfx.yaml"


def _ref(path: Path) -> str:
    """'@channels/…' khi nằm trong repo (như artifact của cổng), đường dẫn tuyệt đối khi ở ngoài (test)."""
    p = path.resolve()
    try:
        return "@" + p.relative_to(review.REPO_ROOT.resolve()).as_posix()
    except ValueError:
        return str(p)


def resolve_ref(project: Path, rel: str) -> Path:
    if rel.startswith("@"):
        return review.REPO_ROOT / rel[1:]
    return Path(rel) if Path(rel).is_absolute() else Path(project) / rel


def _channel(project: Path) -> str:
    ref = (load_yaml(project, "00_brief/brief.yaml") or {}).get("channel_ref")
    if not ref:
        raise MixError("brief.yaml chưa có channel_ref — không biết dùng kho tiếng động của kênh nào")
    return ref


def _timeline(project: Path) -> dict:
    tl = load_yaml(project, "05_timeline/timeline.yaml")
    if not tl:
        raise MixError("Chưa có 05_timeline/timeline.yaml")
    return tl


def _file_name(name: str) -> str:
    return sfx.norm_name(name).replace(":", "").replace(" ", "_") + ".wav"


def _write16(path: Path, x: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    wavfile.write(str(path), mix.SR, (np.clip(x, -1, 1) * 32767).round().astype(np.int16))


def build_sfx(project: Path, channels_dir: Path | None = None) -> Path:
    """09_mix/sfx/<tên>.wav cho mọi tiếng động của timeline + sfx_preview.wav (cách nhau 0,5 giây) để nghe duyệt."""
    project = Path(project)
    lib = sfx.load_library(_channel(project), channels_dir)
    out = project / DIR
    d = out / "sfx"
    if d.is_dir():
        shutil.rmtree(d)
    parts, seen = [], set()
    tl = _timeline(project)
    for item in tl.get("sfx") or []:
        key = sfx.norm_name(item["name"])
        if key in seen:
            continue
        seen.add(key)
        e = sfx.resolve(item["name"], lib)
        src = mix.voice_source(project, tl, sfx.split_source(item["name"])[1]) if e["recipe"] in sfx.SOURCE_RECIPES else None
        x = sfx.synth(e, src) * 10 ** (e["gain_db"] / 20)
        _write16(d / _file_name(item["name"]), x)
        parts += [x, np.zeros(mix.SR // 2)]
    _write16(out / "sfx_preview.wav", np.concatenate(parts) if parts else np.zeros(mix.SR // 2))
    return out


def _loudnorm_json(stderr: str) -> dict:
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", stderr)
    if not m:
        raise MixError("loudnorm không trả về số đo:\n" + stderr[-600:])
    return json.loads(m.group(0))


def _run(cmd: list[str], what: str) -> str:
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise MixError(f"{what} thất bại:\n" + r.stderr.strip()[-800:])
    return r.stderr


def build(project: Path, check_gate: bool = True, channels_dir: Path | None = None) -> Path:
    """Dựng 09_mix/video.mp4 (+ subtitles.srt, stems, sfx, manifest.json)."""
    project = Path(project)
    if check_gate:
        g = review.gate(project, "render")
        if not g.ok:
            raise MixError(f"Cổng 'render' chưa mở: {g.message}")
    if not shutil.which("ffmpeg"):
        raise MixError("Thiếu ffmpeg")
    tl = _timeline(project)
    lib = sfx.load_library(_channel(project), channels_dir)
    video = project / "08_render" / "video_silent.mp4"
    srt = project / "05_timeline" / "subtitles.srt"
    for f in (video, srt):
        if not f.is_file():
            raise MixError(f"Thiếu {f.relative_to(project)}")
    out = project / DIR
    out.mkdir(parents=True, exist_ok=True)
    final = out / "video.mp4"
    # Bản cũ bị gỡ trước khi đụng vào stems: dựng hỏng giữa chừng thì mọi mục kiểm trượt, không chấm đạt nhầm trên bản cũ
    for f in (out / "manifest.json", final):
        f.unlink(missing_ok=True)

    voice = mix.voice_stem(project, tl)
    vl = mix.integrated_lufs(voice)
    if vl <= -70:
        raise MixError("Không có giọng trong timeline — không đặt được mức SFX")
    fx, placed = mix.sfx_stem(tl, lib, voice, vl, project=project)
    (out / "stems").mkdir(exist_ok=True)
    wavfile.write(str(out / "stems" / "voice.wav"), mix.SR, voice.astype(np.float32))
    wavfile.write(str(out / "stems" / "sfx.wav"), mix.SR, fx.astype(np.float32))
    build_sfx(project, channels_dir)

    tmp_mp4 = out / "video.tmp.mp4"
    total_s = mix.n_samples(tl) / mix.SR
    try:
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "mix.wav"
            m = mix.finish(voice + fx).astype(np.float32)
            # stereo TRƯỚC loudnorm: BS.1770 cộng công suất hai kênh, nền tảng đo bản stereo
            wavfile.write(str(wav), mix.SR, np.stack([m, m], axis=1))
            base = f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}"
            m1 = _loudnorm_json(_run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(wav), "-af", base + ":print_format=json",
                                      "-f", "null", "-"], "Đo độ to (loudnorm lượt 1)"))
            flt = (f"[1:a]{base}:measured_I={m1['input_i']}:measured_TP={m1['input_tp']}:measured_LRA={m1['input_lra']}"
                   f":measured_thresh={m1['input_thresh']}:offset={m1['target_offset']}:linear=true:print_format=json,"
                   f"aresample={mix.SR}[a]")
            m2 = _loudnorm_json(_run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", str(video), "-i", str(wav),
                                      "-filter_complex", flt, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                                      "-c:a", "aac", "-b:a", "192k", "-ar", str(mix.SR), "-ac", "2", "-t", f"{total_s:.6f}",
                                      "-movflags", "+faststart", str(tmp_mp4)], "Ghép video (loudnorm lượt 2)"))
        tmp_mp4.replace(final)
    finally:
        tmp_mp4.unlink(missing_ok=True)
    shutil.copyfile(srt, out / "subtitles.srt")
    ver = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout.splitlines()[0]
    (out / "manifest.json").write_text(json.dumps({
        "video_sha256": sha256(video), "timeline_sha256": sha256(project / "05_timeline" / "timeline.yaml"),
        "inputs": {**{v["file"]: sha256(project / v["file"]) for v in tl.get("voice") or []},
                   _ref(library_path(_channel(project), channels_dir)): sha256(library_path(_channel(project), channels_dir))},
        "channel": _channel(project), "voice_lufs": round(vl, 2), "sfx": placed,
        "loudnorm": {"target_i": TARGET_I, "target_tp": TARGET_TP, "input_i": float(m1["input_i"]),
                     "input_tp": float(m1["input_tp"]), "output_i": float(m2["output_i"]),
                     "output_tp": float(m2["output_tp"]), "normalization_type": m2["normalization_type"]},
        "audio": {"codec": "aac", "bitrate": "192k", "sample_rate": mix.SR, "channels": 2},
        "ffmpeg": ver,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    return final


def lint(project: Path, checklist_dir: Path | None = None):
    from vp.checklist import load_checklist
    from vp.checks import run_check
    cl = load_checklist("mix", checklist_dir)
    return [(it, run_check(it["check"], Path(project), it.get("params"))) for it in cl["items"] if it["method"] == "auto"]

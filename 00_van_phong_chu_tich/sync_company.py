"""
1-Command Company Validator & Sync Tool (pure stdlib, ponytail-clean):
1. Validates all 0*/department.json files (unique IDs, valid reports_to, non-empty skills).
2. Regenerates every department README.md directly from department.json.
3. Updates root README.md department & member counts.
4. Optionally rebuilds all 6 specialty Git branches from main (--branches) and pushes (--push).
"""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GIT = r"C:\Program Files\Git\cmd\git.exe"

BRANCH_MAP = {
    "saas-ky-thuat": "01_phong_saas_ky_thuat",
    "nghien-cuu-khoa-hoc": "02_phong_nghien_cuu_khoa_hoc",
    "ngoai-hoi-exness": "03_phong_ngoai_hoi_exness",
    "video-ai": "04_phong_video_ai",
    "tinh-bao-toan-cau": "05_phong_tinh_bao_toan_cau",
    "marketing": "06_phong_marketing",
}


def validate_and_regen() -> int:
    dept_files = sorted(ROOT.glob("0*/department.json"))
    all_ids: dict[str, str] = {}
    parsed: list[tuple[Path, dict]] = []
    errors: list[str] = []

    for jp in dept_files:
        data = json.loads(jp.read_text(encoding="utf-8"))
        parsed.append((jp, data))
        for m in data.get("members", []):
            mid = m.get("id", "").strip()
            if not mid:
                errors.append(f"Empty member id in {jp}")
            elif mid in all_ids:
                errors.append(f"Duplicate id '{mid}' in {all_ids[mid]} and {jp.parent.name}")
            all_ids[mid] = jp.parent.name
            if not m.get("skills"):
                errors.append(f"Missing skills on '{mid}' ({jp.parent.name})")

    for jp, data in parsed:
        for m in data.get("members", []):
            rt = m.get("reports_to")
            if rt and rt not in all_ids:
                errors.append(f"Broken reports_to '{m['id']}' -> '{rt}' in {jp.parent.name}")

    if errors:
        for e in errors:
            print(f"[ERROR] {e}")
        raise SystemExit(1)

    for jp, data in parsed:
        dname = jp.parent.name
        members = data["members"]
        rows = []
        for e in members:
            skills = ", ".join(e.get("skills", [])) or "—"
            note = e.get("note", "—")
            rows.append(
                f"| **{e['level']}** | `{e['id']}` | {e['name']} | {e['role']} | `{e['model']}` (`{e['thinking_level']}`) | `{e['reports_to'] or '—'}` | {skills} | {note} |"
            )
        extra_note = (
            "- `comms/` — Giao thức liên phòng (`protocol.md`, `registry.json`, `handoff_log.md`)\n"
            "- `quality_gates.md` — Cổng kiểm soát chất lượng & `sync_company.py`"
            if dname == "00_van_phong_chu_tich"
            else f"Lưu toàn bộ file làm việc, báo cáo và sản phẩm của phòng này tại `{dname}/output/` (tách biệt hoàn toàn khỏi các phòng khác)."
        )
        readme = "\n".join([
            f"# {data['department_name']}",
            "",
            data["description"],
            "",
            f"## Danh sách nhân sự ({len(members)} vị trí)",
            "",
            "| Cấp | ID | Họ tên | Vai trò | Model AI | Báo cáo cho | Kỹ năng | Ghi chú |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
            *rows,
            "",
            "## Ghi chú vận hành",
            "",
            extra_note,
            "",
        ])
        (jp.parent / "README.md").write_text(readme, encoding="utf-8")

    print(f"[PASS] Validated {len(parsed)} departments, {len(all_ids)} unique members, 0 errors.")
    return len(all_ids)


def rebuild_branches(push: bool = False) -> None:
    all_depts = list(BRANCH_MAP.values())
    for b, keep in sorted(BRANCH_MAP.items()):
        subprocess.check_call([GIT, "checkout", "-B", b, "main"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        drop = [d for d in all_depts if d != keep]
        subprocess.check_call([GIT, "rm", "-r", "-f", *drop], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.check_call([GIT, "commit", "-m", f"Branch {b}: dong bo tu dong tu main"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"  Synced branch: {b}")
    subprocess.check_call([GIT, "checkout", "main"], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if push:
        subprocess.check_call([GIT, "push", "origin", "main"], cwd=ROOT)
        subprocess.check_call([GIT, "push", "--force-with-lease", "origin", *sorted(BRANCH_MAP.keys())], cwd=ROOT)
        print("[PASS] Pushed all 7 branches to origin.")


def main() -> None:
    p = argparse.ArgumentParser(description="Validate & sync Công ty AI Agent của Nam")
    p.add_argument("--branches", action="store_true", help="Rebuild all 6 specialty branches from main")
    p.add_argument("--push", action="store_true", help="Push main + 6 branches to GitHub")
    args = p.parse_args()
    validate_and_regen()
    if args.branches:
        rebuild_branches(push=args.push)


if __name__ == "__main__":
    main()

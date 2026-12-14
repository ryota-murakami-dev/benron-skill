#!/usr/bin/env python3
"""ベンチマークの準備：条件ごとのスキルの用意と、実行役・採点役への指示の生成を行う。

使い方（/test コマンドから呼ばれる。手でも実行できる）:
  python3 tools/bench/prepare.py init <skill> [--compare <git-ref>] [--compare-path <path>]
                                      [--quick] [--label <label>] [--tasks T1,T2] [--no-base] [--base]
                                      [--refresh-fixtures]
  python3 tools/bench/prepare.py blind <結果フォルダ>

init が作るもの:
  benchmarks/<skill>/<日付>-<label>/        結果フォルダ（コミットする）
    plan.json                              条件・課題・手順の一覧
    runs/  grades/                         実行結果・採点結果の置き場
  .bench/<skill>-<日付>-<label>/            作業フォルダ（コミットしない）
    skills/<条件>/<skill>/                  条件ごとのスキル
    skills/upstream/<stage>/               入力資料を作るための前段のスキル（現在の版）
    prompts/upstream/  prompts/run/        実行役への指示
  benchmarks/<skill>/fixtures/             前段が作った入力資料（コミットし、次回から使い回す）
  （eval.json の tasks[].inputs は固定の入力資料、tasks[].answer_key は採点役だけに渡す正解リスト）

blind が作るもの:
  grades/blind-mapping.json               匿名化の対応表（記号 → 条件）
  .bench/.../blind/<課題>-<記号>.md        匿名化した回答
  .bench/.../prompts/grade/<課題>.md      採点役への指示
"""
import argparse
import datetime
import io
import json
import random
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BENCH = Path(__file__).resolve().parent
LETTERS = "ABCDEFGH"
COND_LABELS = {"base": "スキルなし", "current": "現在のスキル"}
STAGE_TASKS = {"analysis": "事実から何が言えるかを分析して", "argument": "論証を組み立てて"}
STAGE_LABELS = {"research": "research のみ", "analysis": "analysis のみ", "argument": "argument のみ", "logic-check": "原稿の検証のみ"}
NO_COPY = shutil.ignore_patterns("evals")  # 実行役に評価課題・正解を見せない


def load_eval(skill):
    path = ROOT / "skills" / skill / "evals" / "eval.json"
    if not path.exists():
        sys.exit(f"{path.relative_to(ROOT)} がありません。")
    return json.loads(path.read_text(encoding="utf-8"))


def snapshot_ref(ref, src, dest):
    """git の ref 時点のフォルダ src を dest に取り出す。"""
    try:
        data = subprocess.run(["git", "archive", ref, src], cwd=ROOT, check=True, capture_output=True).stdout
    except subprocess.CalledProcessError as e:
        sys.exit(f"git archive {ref} {src} に失敗しました：{e.stderr.decode().strip()}")
    tmp = dest.parent / f".{dest.name}-tmp"
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(tmp, filter="data")
    shutil.move(str(tmp / src), str(dest))
    shutil.rmtree(tmp)
    shutil.rmtree(dest / "evals", ignore_errors=True)  # 実行役に評価課題・正解を見せない


def fill(template, **kw):
    text = (BENCH / "prompts" / template).read_text(encoding="utf-8")
    return text.format(**kw)


def skill_block(path):
    if path is None:
        return ""
    return (
        f"- 作業の前に、まず {path}/SKILL.md を読み、その指示に従ってください。"
        "SKILL.md から参照される references/ と templates/ のファイルも、指示されたタイミングで読んでください。\n"
    )


def input_block(paths, answer_key=None):
    text = ""
    if paths:
        lines = "".join(f"  - {p}\n" for p in paths)
        text += f"\n手元の資料（前の段階の成果物やユーザーが渡した資料。これを使って作業する）:\n{lines}"
    if answer_key:
        text += f"\n採点用の正解リスト（回答者には見せていない。照合に使う）:\n  - {answer_key}\n"
    return text


def task_inputs(t, stages, fixtures):
    """課題の入力資料：前段が作った資料と、eval.json の inputs に書いた固定の資料。"""
    return [fixtures / f"{t['id']}-{s}.md" for s in stages] + [ROOT / p for p in t.get("inputs", [])]


def init(args):
    ev = load_eval(args.skill)
    date = datetime.date.today().isoformat()
    label = args.label or ("compare" if args.compare else "run")
    run_id = f"{date}-{label}"
    run = ROOT / "benchmarks" / args.skill / run_id
    work = ROOT / ".bench" / f"{args.skill}-{run_id}"
    if run.exists() or work.exists():
        sys.exit(f"{run.relative_to(ROOT)} か {work.relative_to(ROOT)} がすでにあります。--label で別名にしてください。")
    tasks = ev["tasks"]
    if args.tasks:
        want = args.tasks.split(",")
        tasks = [t for t in tasks if t["id"] in want]
    depth = "quick" if args.quick else "standard"

    # 条件ごとのスキル
    # --compare のときは、スキルなしを既定で省く（過去の結果を基準にする）。--base で含める
    with_base = args.base or (not args.compare and not args.no_base)
    conds = ["base"] if with_base else []
    conds.append("current")
    skills_dir = work / "skills"
    (skills_dir / "current").mkdir(parents=True)
    shutil.copytree(ROOT / "skills" / args.skill, skills_dir / "current" / args.skill, ignore=NO_COPY)
    labels = dict(COND_LABELS)
    if args.compare:
        conds.append("ref")
        (skills_dir / "ref").mkdir(parents=True)
        snapshot_ref(args.compare, args.compare_path or f"skills/{args.skill}", skills_dir / "ref" / args.skill)
        labels["ref"] = f"{args.compare} 時点"

    # 前段（入力資料づくり）。作った資料は benchmarks/<skill>/fixtures/ に保存し、次回から使い回す
    upstream, reused = [], []
    stages = ev.get("input_from", [])
    fixtures = ROOT / "benchmarks" / args.skill / "fixtures"
    if stages:
        fixtures.mkdir(parents=True, exist_ok=True)
    for t in tasks:
        prev = []
        for i, stage in enumerate(stages):
            out = fixtures / f"{t['id']}-{stage}.md"
            if out.exists() and not args.refresh_fixtures:
                reused.append(str(out.relative_to(ROOT)))
                prev.append(out)
                continue
            if not (skills_dir / "upstream" / stage).exists():
                shutil.copytree(ROOT / "skills" / stage, skills_dir / "upstream" / stage, ignore=NO_COPY)
            first = t.get("upstream_prompt", t["prompt"])
            prompt = first if i == 0 else f"手元の資料をもとに、{STAGE_TASKS.get(stage, stage)}（テーマ：{first}）"
            text = fill(
                "runner.md",
                prompt=prompt,
                scope=STAGE_LABELS.get(stage, stage),
                depth=depth,
                input_block=input_block(prev),
                skill_block=skill_block(skills_dir / "upstream" / stage),
                output=out,
            )
            p = work / "prompts" / "upstream" / f"{t['id']}-{i + 1}-{stage}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            upstream.append({"task": t["id"], "order": i + 1, "stage": stage, "prompt": str(p.relative_to(ROOT)), "output": str(out.relative_to(ROOT))})
            prev.append(out)

    # 本番
    runs = []
    (run / "runs").mkdir(parents=True)
    (run / "grades").mkdir()
    for t in tasks:
        inputs = task_inputs(t, stages, fixtures)
        for c in conds:
            out = run / "runs" / f"{t['id']}-{c}.md"
            text = fill(
                "runner.md",
                prompt=t["prompt"],
                scope=STAGE_LABELS.get(args.skill, args.skill),
                depth=depth,
                input_block=input_block(inputs),
                skill_block=skill_block(None if c == "base" else skills_dir / c / args.skill),
                output=out,
            )
            p = work / "prompts" / "run" / f"{t['id']}-{c}.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            runs.append({"task": t["id"], "cond": c, "prompt": str(p.relative_to(ROOT)), "output": str(out.relative_to(ROOT))})

    plan = {
        "skill": args.skill,
        "run_id": run_id,
        "date": date,
        "depth": depth,
        "compare": args.compare,
        "conditions": conds,
        "labels": labels,
        "check": ev.get("check", "web"),
        "input_from": stages,
        "tasks": tasks,
        "work": str(work.relative_to(ROOT)),
        "inputs": {t["id"]: [str(p.relative_to(ROOT)) for p in task_inputs(t, stages, fixtures)] for t in tasks},
        "upstream": upstream,
        "runs": runs,
    }
    (run / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"run": str(run.relative_to(ROOT)), "work": plan["work"], "conditions": conds,
                      "tasks": [t["id"] for t in tasks], "upstream_steps": len(upstream), "reused_fixtures": len(reused), "run_steps": len(runs)},
                     ensure_ascii=False, indent=1))


def blind(args):
    run = (ROOT / args.run).resolve() if not Path(args.run).is_absolute() else Path(args.run)
    plan = json.loads((run / "plan.json").read_text(encoding="utf-8"))
    ev = load_eval(plan["skill"])
    common = json.loads((BENCH / "common-metrics.json").read_text(encoding="utf-8"))
    metrics = common["metrics"] + ev["metrics"]
    work = ROOT / plan["work"]
    rng = random.Random(plan["run_id"] + plan["skill"])
    mapping, grades = {}, []
    for t in plan["tasks"]:
        conds = [c for c in plan["conditions"] if (run / "runs" / f"{t['id']}-{c}.md").exists()]
        missing = set(plan["conditions"]) - set(conds)
        if missing:
            print(f"警告：{t['id']} の {', '.join(sorted(missing))} の結果がありません（除いて採点します）")
        rng.shuffle(conds)
        letters = LETTERS[: len(conds)]
        mapping[t["id"]] = dict(zip(letters, conds))
        answers = []
        for L, c in zip(letters, conds):
            dest = work / "blind" / f"{t['id']}-{L}.md"
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(run / "runs" / f"{t['id']}-{c}.md", dest)
            answers.append(f"- 回答 {L}: {dest}")
        inputs = [ROOT / p for p in plan.get("inputs", {}).get(t["id"], [])]
        rows = "".join(f"| {m['key']} | {m['desc']} |\n" for m in metrics)
        shape = ", ".join(f'"{L}": {{...指標...}}' for L in letters)
        out = run / "grades" / f"{t['id']}.md"
        text = fill(
            "grader.md",
            n=len(letters),
            letters="・".join(letters),
            prompt=t["prompt"],
            input_block=input_block(inputs, ROOT / t["answer_key"] if t.get("answer_key") else None),
            answers="\n".join(answers),
            check=common["check"][plan["check"]],
            metric_rows=rows,
            json_shape=shape,
            output=out,
        )
        p = work / "prompts" / "grade" / f"{t['id']}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        grades.append({"task": t["id"], "prompt": str(p.relative_to(ROOT)), "output": str(out.relative_to(ROOT))})
    (run / "grades" / "blind-mapping.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")
    plan["grades"] = grades
    (run / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"grade_steps": grades}, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("init")
    a.add_argument("skill")
    a.add_argument("--compare", help="比べる git の ref（ブランチ・タグ・コミット）")
    a.add_argument("--compare-path", help="ref 時点のスキルのパス（改名前の場合。既定 skills/<skill>）")
    a.add_argument("--quick", action="store_true", help="深さを quick にする")
    a.add_argument("--label", help="結果フォルダ名の後半（既定 run / compare）")
    a.add_argument("--tasks", help="実行する課題の ID（カンマ区切り）")
    a.add_argument("--no-base", action="store_true", help="スキルなしの条件を省く")
    a.add_argument("--base", action="store_true", help="--compare のときもスキルなしの条件を含める")
    a.add_argument("--refresh-fixtures", action="store_true", help="保存済みの入力資料を使わず、前段から作り直す")
    b = sub.add_parser("blind")
    b.add_argument("run", help="結果フォルダ（benchmarks/<skill>/<日付>-<label>）")
    args = ap.parse_args()
    init(args) if args.cmd == "init" else blind(args)


if __name__ == "__main__":
    main()

#!/usr/bin/env bash
# Lean 4 を探して、抜け穴レポートの Lean ファイルを実行する。
# 使い方: bash scripts/verify.sh <ファイル.lean>
# 終了コード: 0 = エラーなし（sorry の警告はあってよい）／1 = エラーあり／2 = Lean が見つからない
set -u
file="${1:?使い方: bash scripts/verify.sh <ファイル.lean>}"

# 実際に動く Lean を探す（ツールチェーンの入っていない elan などは飛ばす）
LEAN=()
for cand in "lean" "$HOME/.elan/bin/lean"; do
  if "$cand" --version >/dev/null 2>&1; then LEAN=("$cand"); break; fi
done
if [ ${#LEAN[@]} -eq 0 ] && command -v nix >/dev/null 2>&1; then
  LEAN=(nix --extra-experimental-features 'nix-command flakes' shell nixpkgs#lean4 -c lean)
  "${LEAN[@]}" --version >/dev/null 2>&1 || LEAN=()
fi
if [ ${#LEAN[@]} -eq 0 ]; then
  echo "Lean 4 が見つかりません。references/verify.md の「Lean がない場合」を参照してください。" >&2
  exit 2
fi

"${LEAN[@]}" --version
out=$("${LEAN[@]}" "$file" 2>&1)
code=$?
echo "$out"
sorries=$(printf '%s\n' "$out" | grep -c "declaration uses .sorry.")
echo "---"
echo "結果: $([ "$code" -eq 0 ] && echo 'エラーなし' || echo 'エラーあり')、sorry の警告 ${sorries} 件"
[ "$code" -eq 0 ] || exit 1

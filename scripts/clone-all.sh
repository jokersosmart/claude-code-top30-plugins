#!/usr/bin/env bash
# 一次把 37 個 Claude Code 外掛 / Skill 儲存庫下載到新專案
#
# 用法：
#   ./clone-all.sh                     下載到 ./claude-code-plugins
#   ./clone-all.sh my-project/plugins  下載到指定資料夾
#   SOURCE=upstream ./clone-all.sh     改抓原始上游專案（預設抓你的 Fork）
#   DEPTH=0 ./clone-all.sh             抓完整歷史（預設只抓最新一版，快很多）
#   PARALLEL=8 ./clone-all.sh          同時開 8 條連線
#   DRY_RUN=1 ./clone-all.sh           只印出會執行的指令，不真的下載
#
# 特性：
#   - 已存在的資料夾會跳過，可以重複執行，不會覆蓋你改過的東西
#   - 平行下載，速度取決於連線數
#   - 結束時列出成功 / 跳過 / 失敗清單，失敗的直接給重試指令

set -uo pipefail

SOURCE="${SOURCE:-fork}"
DEPTH="${DEPTH:-1}"
PARALLEL="${PARALLEL:-4}"
DRY_RUN="${DRY_RUN:-0}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIST="${LIST:-$SCRIPT_DIR/repos.txt}"
TARGET="${1:-claude-code-plugins}"

if [[ ! -f "$LIST" ]]; then
  echo "找不到清單檔：$LIST" >&2
  exit 1
fi

mkdir -p "$TARGET" || exit 1
TARGET="$(cd "$TARGET" && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# 逐行解析清單：目錄名稱、Fork、上游
parse() {
  awk -F'\t' -v src="$SOURCE" '
    /^[[:space:]]*#/ { next }
    NF < 3 { next }
    {
      dir = $1; fork = $2; upstream = $3
      repo = (src == "upstream") ? upstream : fork
      print dir "\t" repo
    }' "$LIST"
}

clone_one() {
  local dir repo
  IFS=$'\t' read -r dir repo <<< "$1"
  local dest="$TARGET/$dir"
  if [[ -d "$dest" ]]; then
    echo "skip|$dir" > "$WORK/$dir"
    return 0
  fi
  local args=(clone)
  [[ "$DEPTH" != "0" ]] && args+=(--depth "$DEPTH")
  args+=("https://github.com/$repo.git" "$dest")
  if git "${args[@]}" --quiet 2>"$WORK/$dir.err"; then
    echo "ok|$dir" > "$WORK/$dir"
  else
    echo "fail|$dir" > "$WORK/$dir"
  fi
}
export -f clone_one
export TARGET DEPTH WORK

echo "來源：$SOURCE    深度：$([[ "$DEPTH" == 0 ]] && echo 完整歷史 || echo "只抓最新（depth=$DEPTH）")    連線數：$PARALLEL"
echo "目的：$TARGET"
echo

if [[ "$DRY_RUN" == "1" ]]; then
  parse | while IFS=$'\t' read -r dir repo; do
    echo "git clone $([[ "$DEPTH" != 0 ]] && echo "--depth $DEPTH ")https://github.com/$repo.git $TARGET/$dir"
  done
  exit 0
fi

parse | xargs -P "$PARALLEL" -d '\n' -n 1 bash -c 'clone_one "$@"' _

ok=(); skip=(); fail=()
shopt -s nullglob
for f in "$WORK"/*; do
  [[ "$f" == *.err ]] && continue
  IFS='|' read -r st name < "$f"
  case "$st" in
    ok) ok+=("$name") ;;
    skip) skip+=("$name") ;;
    fail) fail+=("$name") ;;
  esac
done
shopt -u nullglob

echo
echo "完成：${#ok[@]} 個新下載、${#skip[@]} 個已存在、${#fail[@]} 個失敗"

if (( ${#skip[@]} > 0 )); then
  printf '  [已存在] %s\n' "${skip[@]}"
fi
if (( ${#fail[@]} > 0 )); then
  echo
  echo "以下失敗，可個別重試："
  for name in "${fail[@]}"; do
    echo "  cd \"$TARGET\" && git clone https://github.com/jokersosmart/$name.git"
    [[ -s "$WORK/$name.err" ]] && sed 's/^/      /' "$WORK/$name.err" | tail -n 3
  done
  exit 1
fi

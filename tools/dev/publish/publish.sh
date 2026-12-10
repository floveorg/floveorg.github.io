#!/usr/bin/env bash
# publish.sh <ama|futbolia|liberada|risa> — publish one project to its Pages repo.
#
# Source of truth stays in flove/projects/... (futbolia) or flove/projects/liberada/...
# (ama, liberada, risa). This single script replaces the former per-project wrappers:
# it preserves the target repo's meta (CNAME, .github, README.md, .gitignore), syncs
# the working tree, commits and pushes. GitHub Pages serves the target domain.
set -euo pipefail

TARGET="${1:-}"
case "$TARGET" in
  ama)
    SRC_REL="projects/liberada/ama"
    TOKEN_FILE="token-github-ama.md"
    REPO="floveorg/ama"
    LABEL="ama"
    DOMAIN="ama.liberada.net"
    ;;
  liberada)
    SRC_REL="projects/liberada/liberada.net"
    TOKEN_FILE="token-github-liberada.md"
    REPO="floveorg/liberada"
    LABEL="liberada.net"
    DOMAIN="liberada.net"
    ;;
  risa)
    SRC_REL="projects/liberada/risa"
    TOKEN_FILE="token-github-risa.md"
    REPO="floveorg/risa"
    LABEL="risa"
    DOMAIN="risa.liberada.net"
    ;;
  futbolia)
    SRC_REL="projects/futbolia"
    TOKEN_FILE="token-github-futbolia.md"
    REPO="flovegit/futbolia"
    LABEL="futbolia"
    DOMAIN="futbolia.org"
    ;;
  *)
    echo "usage: $(basename "$0") <ama|futbolia|liberada|risa>" >&2
    exit 2
    ;;
esac

REPO_ROOT="$(cd "$(dirname "$(readlink -f "$0")")/../../.." && pwd)"
SRC="$REPO_ROOT/$SRC_REL"
TOKEN=$(grep -oP 'github_pat_[A-Za-z0-9_]+|gh[pousr]_[A-Za-z0-9]+' "$HOME/agents/$TOKEN_FILE" 2>/dev/null | head -1 || true)
[ -n "${TOKEN:-}" ] || { echo "no GitHub token in ~/agents/$TOKEN_FILE"; exit 1; }
command -v rsync >/dev/null || { echo "need 'rsync'"; exit 1; }
[ -d "$SRC" ] || { echo "no existe $SRC"; exit 1; }

STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
git clone -q "https://x-access-token:${TOKEN}@github.com/${REPO}.git" "$STAGE"

rsync -a --delete \
  --exclude='.git' --exclude='.github/' --exclude='CNAME' --exclude='README.md' --exclude='.gitignore' \
  --exclude='.nojekyll' \
  --exclude='publish.sh' \
  "$SRC/" "$STAGE/"

cd "$STAGE"
git add -A
if git diff --cached --quiet; then
  echo "$LABEL: sin cambios que publicar"
else
  git -c user.name='Marc' -c user.email='marc@futbolia.org' commit -q -m "publish $LABEL from $SRC_REL"
  git push -q origin main
  echo "published → $DOMAIN ($REPO)"
fi

#!/bin/sh
# Cria e envia a tag da release. Roda no GitHub Actions (.github/workflows/release.yml).
#
#   sh scripts/release.sh            próxima versão (último número + 1; a primeira é v1.0.0)
#   sh scripts/release.sh v2.0.0     versão escolhida (com hífen, ex. v2.0.0-rc1, é pré-release)
set -eu

die() {
    echo "erro: $*" >&2
    exit 1
}

cd "$(git rev-parse --show-toplevel)"

[ "$(git branch --show-current)" = main ] || die "a release sai da main"
[ -z "$(git status --porcelain)" ] || die "há mudanças sem commit"
git fetch --quiet --tags origin main
[ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] || die "a main local difere da origin/main"

version=${1:-}
if [ -z "$version" ]; then
    last=$(git tag --list 'v*' --sort=-v:refname | grep -E '^v[0-9]+\.[0-9]+\.[0-9]+$' | head -n 1 || true)
    if [ -z "$last" ]; then
        version=v1.0.0
    else
        version="${last%.*}.$((${last##*.} + 1))"
    fi
fi

echo "$version" | grep -Eq '^v[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.]+)?$' || die "versão inválida: $version"
! git rev-parse --quiet --verify "refs/tags/$version" >/dev/null || die "a tag $version já existe"

git tag -a "$version" -m "$version"
git push origin "$version"
echo "version=$version" >>"${GITHUB_OUTPUT:-/dev/null}"
echo "Tag $version enviada."

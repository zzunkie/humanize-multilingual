#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="humanize-multilingual"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALL_ROOT="${HOME}/.agents/skills/${SKILL_NAME}"

TARGETS=(
  "${HOME}/.claude/skills"
  "${HOME}/.codex/skills"
  "${HOME}/.gemini/config/skills"
  "${HOME}/.cursor/skills"
)

if [[ "${1:-}" == "--uninstall" ]]; then
  for dir in "${TARGETS[@]}"; do
    link="${dir}/${SKILL_NAME}"
    if [[ -L "${link}" ]]; then
      rm "${link}"
      echo "Removed symlink: ${link}"
    fi
  done
  if [[ -d "${INSTALL_ROOT}/personal" ]]; then
    rm -rf "${INSTALL_ROOT:?}/rules" "${INSTALL_ROOT:?}/genres" "${INSTALL_ROOT:?}/scripts"
    rm -f "${INSTALL_ROOT:?}/SKILL.md" "${INSTALL_ROOT:?}/CREDITS.md"
    echo "Removed skill files and kept your personal style: ${INSTALL_ROOT}/personal"
  elif [[ -d "${INSTALL_ROOT}" ]]; then
    rm -rf "${INSTALL_ROOT:?}"
    echo "Removed skill directory: ${INSTALL_ROOT}"
  fi
  exit 0
fi

mkdir -p "${INSTALL_ROOT}"
rm -rf "${INSTALL_ROOT:?}/rules" "${INSTALL_ROOT:?}/genres" "${INSTALL_ROOT:?}/scripts"
cp "${SCRIPT_DIR}/SKILL.md" "${INSTALL_ROOT}/SKILL.md"
cp "${SCRIPT_DIR}/CREDITS.md" "${INSTALL_ROOT}/CREDITS.md"
cp -R "${SCRIPT_DIR}/rules" "${INSTALL_ROOT}/rules"
cp -R "${SCRIPT_DIR}/genres" "${INSTALL_ROOT}/genres"
cp -R "${SCRIPT_DIR}/scripts" "${INSTALL_ROOT}/scripts"
chmod +x "${INSTALL_ROOT}/scripts/check_humanize.py"

echo "Installed ${SKILL_NAME} to ${INSTALL_ROOT}"

linked=0
for dir in "${TARGETS[@]}"; do
  parent="$(dirname "${dir}")"
  if [[ -d "${parent}" ]]; then
    mkdir -p "${dir}"
    ln -sfn "${INSTALL_ROOT}" "${dir}/${SKILL_NAME}"
    echo "Linked: ${dir}/${SKILL_NAME} -> ${INSTALL_ROOT}"
    linked=$((linked + 1))
  fi
done

if [[ "${linked}" -eq 0 ]]; then
  echo "No agent skill directories detected automatically."
  echo "Link manually: ln -sfn \"${INSTALL_ROOT}\" ~/.claude/skills/${SKILL_NAME}"
fi

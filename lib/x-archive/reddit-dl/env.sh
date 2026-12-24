# Load ~/.ssh/zak.dir/reddit.json into the current shell.
#
#   source /path/to/reddit-dl/env.sh
#   REDDIT_ACCOUNT=newalexandria source /path/to/reddit-dl/env.sh
#   reddit_env other-account
#
# Exports REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_REDIRECT_URI,
# REDDIT_APP_NAME, REDDIT_ACCOUNT, REDDIT_USERNAME, REDDIT_PASSWORD,
# REDDIT_USER_AGENT, and REDDIT_CREDENTIALS. Values are not printed.
# Do not run this file with `set -x`.
#
# The downloader authenticates with the app id and secret. It does not
# send REDDIT_PASSWORD.

if [ -n "${ZSH_VERSION-}" ]; then
  eval '_reddit_dl_root="$(CDPATH= cd -- "$(dirname -- "${(%):-%x}")" && pwd)"'
elif [ -n "${BASH_VERSION-}" ]; then
  _reddit_dl_root="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
else
  echo "reddit-dl env.sh: source this file from bash or zsh" >&2
  return 1 2>/dev/null || exit 1
fi

reddit_env() {
  local _account _out
  _account="${1-}"
  if [ -z "$_account" ]; then
    _account="${REDDIT_ACCOUNT-}"
  fi
  if [ -n "$_account" ]; then
    _out="$(
      PYTHONPATH="${_reddit_dl_root}${PYTHONPATH:+:$PYTHONPATH}" \
        python3 -m reddit_dl.credentials "$_account"
    )" || return $?
  else
    _out="$(
      PYTHONPATH="${_reddit_dl_root}${PYTHONPATH:+:$PYTHONPATH}" \
        python3 -m reddit_dl.credentials
    )" || return $?
  fi
  # shellcheck disable=SC2163
  eval "$_out"
  unset _out _account
}

_reddit_dl_sourced=0
if [ -n "${ZSH_VERSION-}" ]; then
  case ${ZSH_EVAL_CONTEXT-} in
    *:file*) _reddit_dl_sourced=1 ;;
  esac
elif [ -n "${BASH_VERSION-}" ] && [ "${BASH_SOURCE[0]-}" != "$0" ]; then
  _reddit_dl_sourced=1
fi

if [ "$_reddit_dl_sourced" -eq 1 ]; then
  reddit_env "${REDDIT_ACCOUNT-}"
else
  echo "source this file: source ${_reddit_dl_root}/env.sh" >&2
  exit 1
fi
unset _reddit_dl_sourced

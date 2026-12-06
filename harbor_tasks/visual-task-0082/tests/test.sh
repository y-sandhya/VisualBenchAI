#!/bin/sh
set -eu

REWARD_FILE="/logs/verifier/reward.txt"
mkdir -p /logs/verifier

if [ ! -f /app/answer.txt ]; then
    echo "0" > "$REWARD_FILE"
    echo "FAIL: answer file missing" >&2
    exit 1
fi

expected="$(tr -d '\r\n' < /tests/answer.txt | tr '[:upper:]' '[:lower:]')"
actual="$(tr -d '\r\n' < /app/answer.txt | tr '[:upper:]' '[:lower:]')"

if [ "$actual" = "$expected" ]; then
    echo "1" > "$REWARD_FILE"
    echo "PASS: correct answer"
    exit 0
fi

echo "0" > "$REWARD_FILE"
echo "FAIL: incorrect answer" >&2
exit 1

#!/bin/bash
# pytest and pytest-json-ctrf are baked into the environment image
# (see environment/Dockerfile) so no network access is required here.

mkdir -p /logs/verifier

pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# The verifier ran to completion; the reward file expresses pass/fail.
# Exiting 0 prevents Harbor from treating a test failure as a verifier crash.
exit 0

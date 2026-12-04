#!/bin/sh
# Unpack the 1357 cached openFDA responses so every script reproduces the
# published numbers with no network access at all.
set -e
tar xzf cache.tar.gz
echo "restored $(ls .cache | wc -l) cached responses"

#!/bin/sh
# Domain registration lookups for the ten candidate names (plus the hyphenated working name).
# Asks each registry's own RDAP server. 200 = a registration record exists. 404 = no record found.
# 404 is NOT a promise the name can be bought: registries hold back reserved and premium names.
# Also asks DNS for nameservers. Run: sh checks/domain_check.sh
cd "$(dirname "$0")"
ep() { case $1 in
  com) echo https://rdap.verisign.com/com/v1/domain/ ;;
  ai|io) echo https://rdap.identitydigital.services/rdap/domain/ ;;
  app) echo https://pubapi.registry.google/rdap/domain/ ;;
esac; }
{
echo "Run (UTC): $(date -u '+%Y-%m-%d %H:%M')   Run (local): $(date '+%Y-%m-%d %H:%M %Z')"
echo "Controls (known registered names; each should say 200):"
for d in github.com claude.ai github.io web.app; do
  echo "  $d $(curl -s -m 20 -o /dev/null -w '%{http_code}' "$(ep ${d##*.})$d")"
done
echo "domain | RDAP status | registered since | registrar | nameservers"
for n in jungai jung-ai archetypecheck archetypemeter archetypescore archetypemonitor copyarchetype twelvefold soundslike twelvespoke mythoscope; do
  for t in com ai io app; do
    body=$(curl -s -m 20 -w '\n%{http_code}' "$(ep $t)$n.$t")
    code=$(printf '%s' "$body" | tail -1)
    info=$(printf '%s' "$body" | sed '$d' | python3 -c "
import json,sys
try:
    j=json.load(sys.stdin)
    reg=[e['eventDate'][:10] for e in j.get('events',[]) if e.get('eventAction')=='registration']
    rr=[v[3] for e in j.get('entities',[]) if 'registrar' in e.get('roles',[]) for v in e.get('vcardArray',[0,[]])[1] if v[0]=='fn']
    print((reg[0] if reg else '-')+' | '+(rr[0] if rr else '-'))
except Exception:
    print('- | -')
")
    ns=$(dig +short NS $n.$t | sort | head -2 | tr '\n' ' ')
    echo "$n.$t | $code | $info | ${ns:--}"
    sleep 0.3
  done
done
} | tee domain-results.txt

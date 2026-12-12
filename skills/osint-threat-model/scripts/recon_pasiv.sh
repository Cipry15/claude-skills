#!/usr/bin/env bash
# Recunoastere OSINT 100% PASIVA pentru un domeniu. Nu trimite pachete direct spre tinta.
# Utilizare: ./recon_pasiv.sh <domeniu> [director_output]
# Surse: whois/RDAP, dig @1.1.1.1, crt.sh, HackerTarget, RapidDNS, ipinfo.io, Shodan InternetDB, Wayback.
set -u
D="${1:?Dă un domeniu: ./recon_pasiv.sh exemplu.eu}"
OUT="${2:-raw}"; R=1.1.1.1
mkdir -p "$OUT"; cd "$OUT"
echo "### Recon pasiv pentru $D  ($(date -u +%FT%TZ)) ###"

echo "[1/6] WHOIS + RDAP"; whois "$D" > whois.txt 2>&1
curl -s "https://rdap.org/domain/$D" > rdap.json 2>/dev/null

echo "[2/6] DNS via rezolver public $R"
{ for T in A AAAA MX NS TXT SOA CAA; do echo "--- $T ---"; dig +noall +answer @$R "$D" $T; done
  echo "--- DMARC ---"; dig +short @$R "_dmarc.$D" TXT
  echo "--- DKIM ---"; for s in default google selector1 selector2 k1 dkim mail; do v=$(dig +short @$R "$s._domainkey.$D" TXT); [ -n "$v" ] && echo "$s: $v"; done
  echo "--- DNSKEY (DNSSEC) ---"; dig +short @$R "$D" DNSKEY | head -2; } > dns.txt

echo "[3/6] Subdomenii (crt.sh + HackerTarget + RapidDNS)"
curl -s "https://crt.sh/?q=%25.$D&output=json" -H "User-Agent: Mozilla/5.0" --max-time 60 > crtsh.json
jq -r '.[]|(.common_name,.name_value)' crtsh.json 2>/dev/null | tr ' ' '\n' | sed 's/\*\.//g' | tr '[:upper:]' '[:lower:]' | grep "$D" | sort -u > _crt
curl -s "https://api.hackertarget.com/hostsearch/?q=$D" --max-time 30 | cut -d, -f1 > _ht
curl -s "https://rapiddns.io/subdomain/$D?full=1" -H "User-Agent: Mozilla/5.0" --max-time 30 | grep -oE "[a-zA-Z0-9._-]+\.$D" > _rd
cat _crt _ht _rd "$D" <(echo) 2>/dev/null | grep -iE "\.?$D$" | grep -viE "\.$D\.$D$" | tr '[:upper:]' '[:lower:]' | sort -u > subdomenii_all.txt
rm -f _crt _ht _rd
echo "   $(wc -l < subdomenii_all.txt) subdomenii"

echo "[4/6] Rezolvare + IP unice"
: > rezolvare.txt
while read -r h; do ip=$(dig +short @$R "$h" A | grep -E '^[0-9]' | head -1); printf "%-40s %s\n" "$h" "${ip:--}"; done < subdomenii_all.txt | tee -a rezolvare.txt
grep -oE '([0-9]{1,3}\.){3}[0-9]{1,3}' rezolvare.txt | sort -u > ip_unice.txt

echo "[5/6] ASN + porturi ISTORICE per IP (Shodan InternetDB)"
: > porturi_istorice.txt
while read -r ip; do
  org=$(curl -s "https://ipinfo.io/$ip/json" --max-time 15 | jq -r '.org' 2>/dev/null)
  j=$(curl -s "https://internetdb.shodan.io/$ip" --max-time 15)
  printf "%-16s %s\n  porturi=%s vulns=%s\n  cpes=%s\n" "$ip" "$org" \
    "$(echo "$j"|jq -rc '.ports' 2>/dev/null)" "$(echo "$j"|jq -rc '.vulns|length' 2>/dev/null)" \
    "$(echo "$j"|jq -rc '.cpes' 2>/dev/null)"
done < ip_unice.txt | tee -a porturi_istorice.txt

echo "[6/6] Documente indexate (Wayback CDX)"
curl -s "https://web.archive.org/cdx/search/cdx?url=*.$D/*&output=text&fl=original&collapse=urlkey&filter=original:.*\.(pdf|docx?|xlsx?|pptx?)&limit=300" --max-time 60 | sort -u > wayback_docs_unique.txt
echo "   $(wc -l < wayback_docs_unique.txt) documente"
echo "### Gata. Evidente in $(pwd) ###"

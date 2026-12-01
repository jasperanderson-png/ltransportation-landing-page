#!/usr/bin/env bash
# Upload the website and form handler to the server. Run from the project folder (Git Bash works):
#   bash deploy/deploy.sh
# Uploads public/ to /var/www/legacy and server/forms.js to /opt/legacy-forms, then restarts the
# form handler. Does not touch the Caddy config (one-time setup, see README).
set -euo pipefail
SERVER="${SERVER:-root@209.97.132.149}"
cd "$(dirname "$0")/.."

# Point every page at the current style.css / main.js (?v=<content hash>) so phones and
# browsers can never combine new HTML with a stale cached copy of the CSS or JS.
for f in style.css main.js; do
  h=$(md5sum "public/$f" | cut -c1-8)
  sed -i -E "s#/$f(\?v=[0-9a-f]*)?\"#/$f?v=$h\"#g" public/*.html
done

tar -czf - public server/forms.js | ssh "$SERVER" '
  set -e
  tmp=$(mktemp -d); tar -xzf - -C "$tmp"
  mkdir -p /var/www /opt/legacy-forms
  # Swap in the new site in one step so visitors never see a half-uploaded folder
  rm -rf /var/www/legacy.new && mv "$tmp/public" /var/www/legacy.new
  chmod -R a+rX /var/www/legacy.new
  rm -rf /var/www/legacy.old
  if [ -d /var/www/legacy ]; then mv /var/www/legacy /var/www/legacy.old; fi
  mv /var/www/legacy.new /var/www/legacy
  install -m 0644 "$tmp/server/forms.js" /opt/legacy-forms/forms.js
  rm -rf "$tmp"
  systemctl restart legacy-forms
  systemctl is-active legacy-forms
'
echo "Deployed. Previous version kept on the server at /var/www/legacy.old"

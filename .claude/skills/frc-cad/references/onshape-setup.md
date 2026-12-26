# Onshape API setup (read-only first)

Source [S-015]: Onshape help "My Account - Developer" and developer docs "API Keys" / "API Limits"
(read 2026-12-26). The client is `scripts/onshape_client.py` (GET-only, 6 tests).

## 1. A mentor creates the key (in Onshape, by hand)
1. Onshape → account icon (top right) → **My account** → **Developer** → **API keys** →
   **Create new API key**. (Classroom or company accounts: an admin can use Company/Classroom
   Settings → Developer instead; those keys count toward the company's API limits.)
2. Name it, e.g. `3658 Claude read-only`.
3. Permissions: tick **only** "Application can read your documents" (OAuth2Read). Nothing else.
4. Optional but recommended: **Enable TTL** with an end-of-season expiry date.
5. Create, then copy the access key and secret key once (the secret is shown only once).
   Individual accounts can have at most 2 active keys.

The key acts as that Onshape user and sees what they can see. Use an account that has the
robot documents shared with it, and no more.

## 2. Store the keys on the lead laptop (never in the repo, chat or a file)
In PowerShell, run the following. The values are typed at hidden prompts, so they don't land in
command history:
```
$a = Read-Host "Onshape access key" -AsSecureString; [Environment]::SetEnvironmentVariable('ONSHAPE_ACCESS_KEY', [System.Net.NetworkCredential]::new('', $a).Password, 'User')
$s = Read-Host "Onshape secret key" -AsSecureString; [Environment]::SetEnvironmentVariable('ONSHAPE_SECRET_KEY', [System.Net.NetworkCredential]::new('', $s).Password, 'User')
```
The client reads them from the user environment. To revoke: delete the key in Onshape (step 1
page, "X"), then clear both variables the same way with an empty value.

## 3. Test (Claude runs these; they print no secrets)
- `python .claude/skills/frc-cad/scripts/onshape_client.py whoami`: confirms the keys work.
- `... docs gusset`: lists documents matching a search.
- `... mass <Part Studio URL>`: mass properties of a scratch Part Studio. Compare with the
  Onshape Mass properties tool. Add a validation row.

## Limits
- Annual API call limits by plan (Onshape "API Limits" page; for example 2,500 calls per user on
  Standard and some education plans). Usage is under My account → Developer. Keep calls few:
  no polling loops.
- Rate limits return HTTP 429. The client reports it and stops; it doesn't retry in a loop.

## Later (separate decision)
Write access (`OAuth2Write`) for creating features or exports only in a scratch or branched
document, after the read-only path has validation rows. STEP export is an async translation
(`createPartStudioExportStep` → `getTranslation` → `downloadExternalData` in the OpenAPI spec).

# Public data sources

## The Blue Alliance (TBA) Read API v3 (docs read 2026-12-26: https://www.thebluealliance.com/apidocs)
- Base URL: `https://www.thebluealliance.com/api/v3`.
- Auth: header `X-TBA-Auth-Key: <key>`. Generate the key under Read API Keys on the TBA account
  dashboard. Keep it in an environment variable, never in the repo.
- Caching: send `If-None-Match` with the last `ETag`; a `304 Not Modified` means no change.
  Respect `Cache-Control: max-age`.
- Endpoints (event teams, matches, OPRs, rankings): take the exact paths from the API's Swagger
  page linked from the docs. **Don't guess paths**; mark any unchecked one `TODO: VERIFY`.
- Event keys for Chelsea and Lakeview: look them up on TBA once the 2027 events are listed. Don't
  construct them from patterns.

## Others (not yet verified; check before relying on them)
- FIRST's official FRC Events API: official results; needs its own registration (TODO: VERIFY
  current terms and endpoints).
- Statbotics: public statistics models built on TBA data (TODO: VERIFY API and method).

## Use
Pre-scouting: for each team on the event list, prior-event OPR and win rate if they played,
robot photos, and reveal videos from team or community sources. Label it "prior event / prior
season" because robots change between events.

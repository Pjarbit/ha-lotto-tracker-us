# Security Policy

## Scope

Lotto Tracker US is a small Home Assistant integration that reads three public web pages and shows the results as sensors.

- **No endpoints.** It registers no HTTP views, no REST API and no WebSocket commands.
- **No panel.** It adds no sidebar panel and no iframe.
- **No files served.** It serves nothing from disk and fetches, stores or serves no images or files.
- **Three fixed outbound URLs.** The only requests it makes are to:
  - `https://nylottery.ny.gov/nyl-api/games/powerball/draws`
  - `https://nylottery.ny.gov/nyl-api/games/megamillions/draws`
  - `https://nylottery.ny.gov/nyl-api/games/million4life/draws`

  These are fixed in the code and cannot be changed by users. Redirects are not followed.
- No secrets or API keys are stored. Response bodies are not logged.
- Setup and the Configure screen are Home Assistant's own config and options flows, which only administrators can open.
- The only data saved is the previous jackpot and the Prev Won date for each game, kept in Home Assistant's `.storage` folder.

## Supported Versions

Only the latest release receives security updates.

## Reporting a Vulnerability

Please do not open a public GitHub issue. Report it privately through [GitHub Security Advisories](https://github.com/Pjarbit/ha-lotto-tracker-us/security/advisories/new).

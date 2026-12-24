# Penny's changes

Fork of [rtammekivi/hikconnect_intercom](https://github.com/rtammekivi/hikconnect_intercom) (MIT),
based on 0.16.0, so it works with **LTS Connect** accounts.

- `brands.py`: LTS's cloud needs LTS's own identity on each request (`clientType` 522,
  `customno` 3000022). With Hik-Connect's it answers 1226, "user does not exist".
- "LTS Connect" is in the server list of the login form.
- On LTS the second alert channel (`longlink.py`) is always started, because LTS accepts the MQTT alert
  registration but sent nothing over it for a real ring. LTS answers 404 to its token request, so
  it does not run there (a harmless warning at startup).
- A failed login keeps the account and server you entered instead of going back to Global.

Version: `manifest.json`, `0.16.0-penny.N`.

## Storage health (0.16.0-penny.3)

The cloud sends `optionals.diskHealth` as "-1" ("not reported") for every slot on our door
station and recorder, which the old code read as a failed disk, so "Storage health" showed
Problem. `_disk_ok` now treats "-1" as unknown and falls back to `diskStatus` (0 = normal) for
the fitted slots. `_disk_capacity_gb` sums the fitted slots and reads values too big to be GB
as MB (the recorder reports "5723166", a 5.5 TB drive). Tests: `tests/test_disk.py`.

## Call status from intercoms only (0.16.0-penny.4)

Call status is polled only for intercoms (devices with door locks). The cloud took about 12 s to
answer for the building's camera recorder, which takes no calls, and devices are polled one after
another, so every ring reached Home Assistant up to 12 s late. The recorder no longer gets a
"Call status" sensor. Tests: `tests/test_call_polling.py`.

## Pause between failed video starts (0.16.0-penny.5)

When the station refuses or can't be reached, the camera waits 2, 4, 8, then 15 seconds before
trying again. On 2026-12-23 a page asking for pictures caused about 200 refused attempts in a few
minutes, each with a key request to the cloud. Tests: `tests/test_camera.py`.

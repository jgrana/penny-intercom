# Penny's changes

Fork of [rtammekivi/hikconnect_intercom](https://github.com/rtammekivi/hikconnect_intercom) (MIT),
based on 0.16.0, so it works with **LTS Connect** accounts.

- `brands.py`: LTS's cloud needs LTS's own identity on each request (`clientType` 522,
  `customno` 3000022). With Hik-Connect's it answers 1226, "user does not exist".
- "LTS Connect" is in the server list of the login form.
- On LTS the second alert channel (`longlink.py`) is always started, because LTS accepts the MQTT alert
  registration but sent nothing over it for a real ring. Not proven on LTS yet.
- A failed login keeps the account and server you entered instead of going back to Global.

Version: `manifest.json`, `0.16.0-penny.N`.

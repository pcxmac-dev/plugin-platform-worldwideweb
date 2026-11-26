# Changelog

## 0.1.0 (at landing)

The first release: the World Wide Web tab as a plugin of its own (Monday list item 33), moved from the firewalls
(firewall-windows 0.9.0, firewall-linux 0.12.0) when liminal-libs 1.105.0 took it out of the Firewall base. Built on the
library's `WorldWideWeb` base, `SECTION = "os"`, `ICON = "globe"`, `order = 712`, on Windows and on Linux.

- **The tab**, as the firewalls had it: the traffic watched at this machine's adapter (Npcap on Windows, libpcap on
  Linux), placed by the GeoIP files on this machine, the busiest ports, the routes traced, the hosts recorded by
  program, port, direction and time, the internet's infrastructure, the GeoIP sources table and the watching's switch.
- **What it asks of a firewall**, through the platform, importing none: `netstat_seen`, `hosts_found`, `hosts_routes`,
  `hosts_keep_route`, `hosts_keep_places`, `hosts_clear_places`, `rules_covering` (a busiest port's rules, told in its
  pick), and on Linux `capture_unseen`. The firewall serving it is the one `LIMINAL_WWW_FIREWALL` names, else the
  first that answers; with none, the traffic alone and why.
- **`places`**, the one service it offers: the GeoIP places of up to 2,000 addresses, for a firewall's Netstat tab.
- **Its cards and data**, moved word for word: Windows' (Npcap, DB-IP, OpenDNS, Google, the data sets' sources) from
  firewall-windows' apis.py, Linux's (libpcap, DB-IP, OpenDNS, Google, the data sets' sources) from firewall-linux's;
  what both named alike (the GeoIP sources, the data sets, the RDAP bootstrap files, the name servers, DB-IP's
  addresses and credit) named once, the two copies checked alike.
- **Main**: the firewall serving the tab, the firewalls attached that can, the capture and the GeoIP file.
- Settings and files keep their names: LIMINAL_HOME_PLACE, LIMINAL_TRAFFIC_WATCHING, the GeoIP sources chosen and the
  licences accepted; the GeoIP files, the infrastructure's layers and composite.db.

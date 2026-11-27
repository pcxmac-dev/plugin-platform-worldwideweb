# plugin-platform-worldwideweb

The World Wide Web tab for Liminal's platform, as a plugin of its own: the traffic at this machine's adapter, the hosts
each program talks with and the internet's infrastructure, on a globe.

The user's words: 2026-11-14, "so for the firewall's both are going to get a 'world wide web view' that shows the globe
and the routes incoming all traffic, as well as monitoring port traffic stats"; 2026-11-23 (Monday list item 33), the
World Wide Web tab "as a plugin of its own".

Until liminal-libs 1.105.0 the tab was the firewalls' (firewall-windows from 0.6.0, firewall-linux from 0.8.0), drawn by
the library's Firewall base. It is this plugin's now, built on the library's `WorldWideWeb` base
(`liminal_libs.machines.worldweb`); it needs liminal-libs 1.107.0 with its geo extra (maxminddb, which reads the GeoIP
files). The firewalls keep their rules, their Netstat tab and the hosts' recording, and nothing of the tab
(firewall-windows 0.11.0, firewall-linux 0.14.0: the user, 2026-11-26, "Delete now").

## What it holds

- The tab's page and hooks (the library's base), and this plugin's own names for what the tab reaches: its cards,
  each system's (`windows.py`: Npcap; `linux.py`: libpcap and the right to capture, CAP_NET_RAW alone for the
  platform alone), and what both name alike once (`apis.py`): DB-IP's files and the GeoIP sources, OpenDNS's and
  Google's name servers, IANA's RDAP bootstrap files, and the globe's data sets (`INFRASTRUCTURE`, their digest
  pinned in `tests/test_globe_sets.py`, the same the two firewalls pinned).
- The sgp4 package's pin for this machine (`SKY_PACKAGE`): the wheel PyPI gives for this system, its sum, its licence.

## What it shows

Drawn under the platform's OS plugins, beside the firewalls, its icon the globe. Its page has Main (the firewall serving
the tab, the capture, the GeoIP file) and the World Wide Web tab, asked every two seconds while it is shown:

- **The traffic watched now**: every TCP and UDP packet at the adapter of this machine's way out, its headers alone,
  counted and never kept, while the tab is shown and for 20 s after (or all the time the platform runs, on the
  Watching the traffic switch). Through Npcap on Windows and libpcap on Linux, never asking for a password: a capture
  that cannot run says why and how.
- **Places**: each public network placed by the GeoIP file on this machine (DB-IP's IP to City Lite, its ASN Lite file
  beside it); no address is sent anywhere. Home is the place you set (LIMINAL_HOME_PLACE), else this network's public
  address, asked of OpenDNS's and Google's name servers and placed by the file.
- **The busiest ports**, charted and tabled, and **the routes** traced to the hosts this machine talks with, drawn
  along the installed lines alone (as a heat map, violet to red by how often), off them only the short link from
  where they end into a place or into this machine (lit, 150 km at most); a place they do not reach shows its dot.
  The hubs each route passes (landing stations, exchange points, data centres, backbones' cities, cities) are named
  on the globe, larger and brighter with the traffic through them, and a route or a hub picked is told in the
  right-hand panel.
- **The hosts recorded**: each program's remote hosts by place, filtered by program, port, direction and when they were
  last seen, as the firewall recorded them.
- **The internet's infrastructure**: data centres, exchange points, cables, backbone networks, airports and cities,
  fibre on land in Africa (AfTerFibre) with Natural Earth's roads and railways drawn dashed as its stand-ins, TopoHub's
  backbones and RIPE Atlas's probes and newest traceroutes, drawn from the data sets you download and kept in the
  plugin's own `infrastructure/infrastructure.db`, each layer read by area as the globe comes nearer.
- **The map** (0.3.0): the countries' and the states' names and the states' boundaries from the start, the counties'
  names from 16x, the cities and towns from 32x, and the major roads and buildings from 64x of a region 20 km across
  round your home place and of each region you add on the tab (Add a region…), each downloaded on your click and
  drawn from this machine's disk, "© OpenStreetMap contributors" credited while they are drawn.
- **The sky**: the satellites of Starlink, OneWeb and HughesNet, their orbits from CelesTrak, placed with the sgp4
  package once you download it, each footprint at 25 degrees of elevation; refreshed by themselves every 2 hours at
  the soonest, only while the tab is open.

## What it asks of a firewall, and why

What only a firewall knows, the plugin asks through the platform; it imports no other plugin. The firewall serving the
tab is the one `LIMINAL_WWW_FIREWALL` names (one of its settings, kept through your login), else the first attached
that answers: firewall-windows on Windows, firewall-linux inside a Linux's platform. One that refuses is passed over
for the next. With none, the tab draws the traffic it captures alone and says why.

| It asks | What for |
|---|---|
| `netstat_seen` | the socket table's reading now: the open connections it watches and traces |
| `hosts_found` | the hosts recorded, for the globe's hosts view |
| `hosts_routes` | the routes traced before, read back |
| `hosts_keep_route` | a route traced, kept in the hosts database |
| `hosts_keep_places` | the places its GeoIP files gave the hosts recorded, kept with them |
| `hosts_clear_places` | the places of a GeoIP file removed, cleared from the hosts recorded |
| `capture_unseen` | on Linux, what an XDP program drops before the capture sees it |
| `rules_covering` | the rules covering a port of the ten busiest here, told in the port's pick (asked again after 30 s) |

The three changes are asked only by another plugin, never by a page. It offers one service back, `places`: the GeoIP
places of up to 2,000 addresses, nothing private or local placed, which a firewall's Netstat tab asks for its place
column. No lock is held while asking, and no service asks back, so the two cannot wait on each other.

## What it downloads, only on your word

Nothing is downloaded until you say so, each as a job with its size, its host and its licence said first and the licence
accepted in a second confirmation, kept in your own login store:

- DB-IP's IP to City Lite and ASN Lite files (CC BY 4.0), from download.db-ip.com, this month's or last month's;
  IPinfo Lite is named and not offered.
- The globe's data sets: OpenStreetMap's through the Overpass API (ODbL), Wikidata's (CC0), EMODnet's cable routes
  (CC BY 4.0), the Internet Topology Zoo (CC BY 4.0), OurAirports (public domain) and GeoNames (CC BY 4.0); and
  liminal-libs 1.104.0's: AfTerFibre (its licence unconfirmed, said so), Natural Earth (public domain), TopoHub (no
  licence stated for its data, said so), RIPE Atlas (its terms 3.5, non-commercial) and CelesTrak (no licence stated;
  its usage policy kept); and 0.3.0's: Natural Earth's countries and states (public domain), GeoNames' cities500 and
  its divisions' names (CC BY 4.0), and a region's roads and buildings from OpenStreetMap through the Overpass API
  (ODbL), asked a piece at a time within its usage policy.
- The sgp4 package (MIT), the wheel pinned for this machine from PyPI, its sum checked; removed on your word.
- IANA's RDAP bootstrap files, to name the networks of the routers on a route.

Every outside host it reaches is named in its own `apis.py` (with `windows.py` and `linux.py`), never in the library.
Those cards and data were moved word for word from the two firewalls when the tab left them.

## Settings

`LIMINAL_HOME_PLACE` (the globe's home: "lat,lon[,label]"), `LIMINAL_TRAFFIC_WATCHING` (shown or always) and
`LIMINAL_WWW_FIREWALL` (the firewall serving the tab), each optional and set on its page. The first two, the GeoIP
sources chosen and each licence accepted keep the names they had on the firewalls, and its files are where they were
(the GeoIP files in the data folder, the infrastructure's layers, composite.db): nothing kept is lost.

## Tests

`python -m pytest -q`, on stand-ins: the platform is a real app of the library, the firewall a stand-in on the
library's Firewall base, the capture, the socket table and the downloads stand-ins, and the GeoIP file a tiny one
written by the tests. Nothing is captured, downloaded, traced or looked up, and no process is started.

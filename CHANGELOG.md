# Changelog

## 0.3.0 (2026-11-26, provisional)

Street maps on the globe (the Monday list's item 25; the user, 2026-11-22: "the street maps should account for all
states/counties/countries/ and cities world wide", "so the world map should look a lot more detailed"; 2026-11-26:
"From 64x" and "Your area only"). Floor: liminal-libs 1.107.0, whose World Wide Web base draws and reads them. Five data
sets at the end of `INFRASTRUCTURE` (their pages read on 2026-11-26, `VERIFIED_MAPS`, nothing downloaded), the same in
`windows.py` and `linux.py`, each downloaded only on your click with its size and its licence first:

- **Countries' names** (`ne-countries`): Natural Earth's ne_10m_admin_0_countries.zip, 4.7 MB (5.1.1), public domain:
  each country's name at its label point (LABEL_X, LABEL_Y), from the zoom its MIN_LABEL ranks it at; its records alone
  are read, the borders being the globe's own map.
- **States' and provinces' names** (`ne-states`): ne_10m_admin_1_states_provinces.zip, 14.22 MB (5.1.1): some 4,600
  names at their label points (longitude, latitude), ranked by min_label.
- **States' and provinces' boundaries** (`ne-state-lines`): ne_10m_admin_1_states_provinces_lines.zip, 5.72 MB
  (5.1.0), a point every 0.01 degrees, dashed.
- **Cities, towns and counties** (`geonames-places`): GeoNames' cities500.zip (13 MB, some 185,000 places) and
  admin2Codes.txt (2.3 MB) on one click, CC BY 4.0: the towns from 32x by their people, each county named at the middle
  of its towns from 16x; its limit raised to 48 MB for it alone.
- **Major roads and buildings** (`osm-streets`): OpenStreetMap through the Overpass API, ODbL, credited "© OpenStreetMap
  contributors" while drawn: a region 20 km across round your home place (as the globe knows it) and round each region
  you add on the tab (Add a region…, 8 at most, kept through your login as LIMINAL_WWW_REGIONS), its motorways to
  tertiary roads, buildings and counties' boundaries, in pieces of 0.05 degrees (24 requests at 51.5 degrees north)
  asked one after another; its size an estimate (60 MB, its limit 128 MB).
- The cards: GeoNames' and Natural Earth's name the new files and requests, the Overpass API's the region's pieces in XML.

## 0.2.0 (2026-11-26)

The routes on real infrastructure, their cities and hubs named (the Monday list's item 27; the user, 2026-11-22: "the
straightlines are meaningless, they need to show the cities that the lines go to, the hubs, the fiber bones, etc.").
Floor: liminal-libs 1.106.0, whose World Wide Web base does it; nothing of the plugin's own changes but
its floor and its words.

- **The tab's globe**: a route is drawn along the installed lines alone, and off them only its short links into its
  place and into this machine, lit, 150 km at most; a place its way does not reach on the lines shows its dot. A heat
  always, an empty one where the routes fail, so the globe never draws a straight line.
- **The hubs each route passes**, from this plugin's data sets once downloaded: the cable landing stations (OpenStreetMap's
  submarine cables set), the exchange points (Wikidata's), the data centres (OpenStreetMap's), the backbones' points of
  presence (the Topology Zoo's), the backbone model's cities (TopoHub's) and the cities (GeoNames'), each named on the
  globe, larger and brighter with the traffic through it, and told in the right-hand panel when it or a route is picked.
  Read by the cells the lines cross, never a layer whole.

## 0.1.0 (2026-11-26)

The first release: the World Wide Web tab as a plugin of its own (Monday list item 33), moved from the firewalls
(firewall-windows 0.10.0, firewall-linux 0.13.0) when liminal-libs 1.105.0 took it out of the Firewall base; the
firewalls keep nothing of it from firewall-windows 0.11.0 and firewall-linux 0.14.0 (the user, 2026-11-26: "Delete
now"). Floor: liminal-libs 1.105.0, with its geo extra. Built on the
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
- **The globe's newer sources and the sky** (liminal-libs 1.104.0's, firewall-windows 0.10.0's and firewall-linux
  0.13.0's, moved word for word): Natural Earth, AfTerFibre, TopoHub, RIPE Atlas, CelesTrak and the sgp4 package, each
  system's cards (GLOBE2), their data sets at the end of INFRASTRUCTURE (the nineteen's digest pinned, the same the
  firewalls pinned), and the sgp4 wheel each system pins (`SKY_PACKAGE`). The satellites are the tab's (world_sky; the
  package's download and removal page-only), and each layer is read by area as the globe comes nearer.
- **Main**: the firewall serving the tab, the firewalls attached that can, the capture and the GeoIP file.
- Settings and files keep their names: LIMINAL_HOME_PLACE, LIMINAL_TRAFFIC_WATCHING, the GeoIP sources chosen and the
  licences accepted; the GeoIP files, the infrastructure's layers and composite.db.

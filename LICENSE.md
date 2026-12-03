# Licence

What you may do with this repository's code, and what the parts of it that are not Liminal's ask of you.

## This repository's code

Everything in this repository that Liminal's authors wrote (its code, tests, test data and documents: all of it but
what the next section names) is under the BSD Zero Clause License (0BSD, SPDX `0BSD`). Its full text is in
[LICENSE](LICENSE). In short: you may use, copy, change and pass it on for any purpose, with or without a fee, with no
conditions at all, not even keeping a notice. It comes with no warranty of any kind.

The copyright holder may release future versions under a stricter licence. Every version already released stays under
0BSD for good: what you have under 0BSD, you keep under 0BSD. Contributions from outside are accepted only under 0BSD,
on terms that keep that freedom for the holder.

## Third-party parts in this repository

None. No map, GeoIP file, route or font is committed in this repository: every data set below is downloaded on your
click and kept on your machine. The globe itself, its coastlines and borders among them, is drawn by liminal-libs, whose
LICENSE.md names the data it bundles.

## Dependencies (installed, not included)

What pip installs with this package. None of it is in this repository.

- **liminal-libs**[geo] (`>=1.108.0`, pcxmac-dev/liminal-libs): Liminal's own library, under 0BSD (decision D21). Its
  own dependencies and their licences are listed in its LICENSE.md.
- **maxminddb** (`>=3.2`, brought by liminal-libs' `geo` extra; 3.2.0 installed here): Apache-2.0. It reads the GeoIP
  files in the platform's own process.

For the tests only (the `dev` extra, never installed with the plugin): pytest (MIT). The CI workflow
(`.github/workflows/ci.yml`) runs on GitHub with GitHub's `actions/checkout` and `actions/setup-python` (both MIT):
build-time only, never shipped.

All of these are notice-only at most: whoever redistributes one of them keeps its licence and copyright notices with it
(and, for an Apache-2.0 package, any NOTICE file). None asks more than that.

## Software and services it drives

- **Npcap** (Windows; Nmap Software LLC's Npcap licence, a proprietary EULA, its source published for review):
  `wpcap.dll`, which you install, is loaded by liminal-libs' capture into the platform's own process to count the
  packets at this PC's adapter while the World Wide Web tab is shown. Its free licence covers up to five computers and
  users (virtual machines and containers count); copies used only with Nmap, Wireshark or Microsoft Defender for
  Identity do not count, but Liminal uses it directly, so yours does. More computers, or passing Npcap on, need a paid
  Npcap OEM licence, and its licence says Npcap is not to be used in other software without the Nmap Project's
  permission. Liminal never ships Npcap. Without it the tab still works, with no packet counts.
- **libpcap** (Linux; BSD licence): the system's library, loaded the same way, with your distribution's licence terms.
- **sgp4 2.27** (MIT, Brandon Rhodes): downloaded from PyPI on your click (checked against its pinned size and sha256)
  and imported into the platform's own process to place the satellites. MIT asks that its copyright notice and licence
  go with any copy passed on.
- **Name servers asked for this network's public address**: OpenDNS (myip.opendns.com) and Google Public DNS
  (o-o.myaddr.l.google.com), through the system's `nslookup`. Their terms are linked on the plugin's cards: not read
  here, to confirm.
- **IANA's RDAP bootstrap files and the regional internet registries' RDAP services**, asked by liminal-libs for the
  networks routes pass through, within each registry's rate limits. Their terms (registries commonly restrict bulk
  collection and passing their data on): not read here, to confirm.
- **The public Overpass server** (overpass-api.de, run by FOSSGIS), its usage policy: about 10,000 queries and 1 GB a
  day.

Npcap is not open source, and sgp4 runs inside Liminal's process; everything else above is a separate program or a
service. None of it is in this repository or shipped by Liminal: you install each program (or the plugin installs it on
your click, from its maker's own servers) and accept its terms yourself.

## Data terms

Every data set is downloaded only on your click, after its size and its licence are shown and accepted, and kept on
your machine alone (the plugin's own database, `infrastructure.db`, and the GeoIP folder). Wherever its features are
drawn, the page shows the credit given below. What each licence allows, as the plugin states it:

- **DB-IP IP to City Lite and IP to ASN Lite** (monthly files from download.db-ip.com): CC BY 4.0. Personal and
  commercial use, changes and redistribution allowed; attribution required: "IP Geolocation by DB-IP", linked to
  db-ip.com, on every page that shows or uses its results.
- **IPinfo Lite** (ipinfo.io, needs your IPinfo token): CC BY-SA 4.0. Named but not offered (no button, nothing
  downloaded) until you agree to it. If offered: use of any kind allowed, credit "IP address data powered by IPinfo",
  linked to ipinfo.io, and anything shared of it, changed or not, stays under CC BY-SA 4.0 (share-alike).
- **OpenStreetMap** through the Overpass API (data centres, exchange points, submarine cables and landing stations,
  telecom lines on land, and a region's major roads, buildings and county boundaries round a place you choose): ODbL
  1.0. Use, copying and adapting allowed; attribution required: "© OpenStreetMap contributors", linked to
  openstreetmap.org/copyright. Share-alike for databases: a changed database passed on publicly stays under the ODbL,
  with its source offered.
- **Wikidata** (exchange points, ground stations and teleports, through its query service): CC0, public domain. No
  conditions; the page names Wikidata all the same.
- **EMODnet Human Activities telecom cable routes** (six layers of its WFS): CC BY 4.0. Any use, commercial included;
  credit, a link to the licence and a statement of changes required. Its record asks for: "This data was downloaded
  from the EMODnet Portal (https://emodnet.ec.europa.eu/en/). The data originator is Cogea Srl." The page says
  "EMODnet Human Activities; data originator Cogea Srl" and draws the routes thinned.
- **Internet Topology Zoo** (gml.tar.gz from its GitHub repository): CC BY 4.0. Any use, commercial included; credit
  "Internet Topology Zoo (Knight, Nguyen, Falkner, Bowden, Roughan, IEEE JSAC 2011), Adelaide University, CC BY 4.0",
  a link to the licence and a statement of changes (only each network's newest map is drawn, as great circles).
- **OurAirports** (airports.csv, from its data's mirror on GitHub): public domain. No conditions; credited as
  "OurAirports".
- **GeoNames** (cities15000, cities500 and admin2Codes.txt): CC BY 4.0. Any use, commercial included; credit "GeoNames",
  linked to geonames.org, a link to the licence and a statement of changes (counties named at the middle of their
  towns).
- **Natural Earth** (roads, railways, North America's roads, countries' and states' names, states' boundaries, all at
  1:10m): public domain. No conditions; the page says "Made with Natural Earth", as Natural Earth suggests.
- **AfTerFibre (NSRC)**, Africa's terrestrial fibre, read from its map's tiles: licence UNKNOWN (to check). Its site
  states none; records elsewhere say CC BY 4.0, unconfirmed. Until confirmed, treat it as all rights reserved: for
  your own viewing only, not to be passed on. The page credits "AfTerFibre, NSRC" and states its changes, as CC BY
  would ask; its contributors' names and e-mail addresses are never kept.
- **TopoHub** backbone model (data/backbone/world.json): the repository is MIT (keep its copyright notice with a copy);
  no licence is stated for its data or the sources it is built from: UNKNOWN (to check). Credited as "TopoHub (P.
  Jurkiewicz, SoftwareX 24, 2023)".
- **RIPE Atlas** (the probes archive, and the newest results of built-in measurements 5151 and 6152): the RIPE Atlas
  Service Terms and Conditions 3.5. Personal, non-commercial use only: commercial use needs the RIPE NCC's prior
  permission (article 4.5), and its data may be passed on only with its written authorisation (article 10.2). So it
  is kept on this machine and never passed on. Credited as "RIPE Atlas (RIPE NCC)".
- **CelesTrak** GP orbital elements (Starlink, OneWeb, HughesNet): no licence stated: UNKNOWN (to check). They are the
  US Space Force's elements passed on by CelesTrak; its usage policy (at most once an update, every 2 hours,
  compressed, a 15-minute pause after a 500 or 503) is followed. Credited as "CelesTrak (T.S. Kelso)".

Because the composite picture of routes mixes OpenStreetMap (share-alike), RIPE Atlas (no passing on) and others,
the downloaded data and the databases built from it are for use on your own machine and are not to be published.

Liminal's master licence summary: https://github.com/pcxmac-dev/liminal/blob/main/LICENSES.md

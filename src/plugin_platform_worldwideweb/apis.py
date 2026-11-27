"""What the World Wide Web plugin attaches to (plugin API 2.2, liminal_libs.sources.apis), by the system it runs on.

Its cards and its data moved from the two firewall plugins, word for word, when the tab left them (liminal-libs 1.105.0,
Monday list item 33): Windows' from plugin-platform-firewall-windows 0.9.0 (windows.py), Linux's from
plugin-platform-firewall-linux 0.12.0 (linux.py). What both named alike is named here once: the GeoIP sources
(GEOIP_SOURCES), the globe's data sets (INFRASTRUCTURE), IANA's RDAP bootstrap files (RDAP_BOOTSTRAP), the name servers
asked for this network's public address (PUBLIC_DNS), DB-IP's files' addresses and the credit its places carry
(ATTRIBUTION). Both firewalls' tests pinned the same digest of the first two, and this plugin's tests check the two
copies alike. What differs by system is each card (Npcap or libpcap, the name servers' tools) and the licences' plain
words, which each firewall wrote for itself: `for_system` picks them.

The globe's newer sources (liminal-libs 1.104.0: firewall-windows 0.10.0's and firewall-linux 0.13.0's, moved here word
for word with the tab): Natural Earth, AfTerFibre, TopoHub, RIPE Atlas, CelesTrak and the sgp4 package, each system's
cards (GLOBE2) after the others, their data sets at the end of INFRASTRUCTURE (named alike by both, so once: the
digest both firewalls' tests pinned), and the sgp4 wheel each system pins for its machine (SGP4_PACKAGE, for_system's
"sky").

The library names no outside host: every address the tab reaches is named here."""
from __future__ import annotations

from . import linux, windows

# named alike by both firewalls (checked by the tests): one copy, Windows'
GEOIP_SOURCES = windows.GEOIP_SOURCES
INFRASTRUCTURE = windows.INFRASTRUCTURE
RDAP_BOOTSTRAP = windows.RDAP_BOOTSTRAP
PUBLIC_DNS = windows.NAME_SERVERS
ATTRIBUTION = windows.DBIP_CREDIT
GEOIP_URL = windows.CITY_LITE
GEOIP_ASN_URL = windows.ASN_LITE

WINDOWS = (windows.NPCAP, windows.DBIP, windows.OPENDNS, windows.GOOGLE, windows.OVERPASS_API, windows.WIKIDATA,
           windows.EMODNET, windows.TOPOLOGY_ZOO, windows.OURAIRPORTS_API, windows.GEONAMES_API,
           *windows.GLOBE2)  # liminal-libs 1.104.0: the fibre, its stand-ins, backbones, RIPE Atlas, the satellites
LINUX = (linux.CAPTURE, linux.DBIP_LITE, linux.OPENDNS, linux.GOOGLE, linux.OVERPASS_API, linux.WIKIDATA,
         linux.EMODNET, linux.TOPOLOGY_ZOO, linux.OURAIRPORTS_API, linux.GEONAMES_API, *linux.GLOBE2)


def for_system(system: str) -> dict:
    """The cards and the words of `system` ("win32", else Linux's): {"apis", "capture", "geoip", "layers" (each data
    set's format -> its card's name), "licence", "asn_licence", "sky" (the sgp4 package's pin for this machine)}. A
    system that is neither is given Linux's: the capture there is libpcap's too."""
    if system == "win32":
        w = windows
        return {"apis": WINDOWS, "capture": w.NPCAP, "geoip": w.DBIP, "licence": w.CITY_LITE_LICENCE,
                "asn_licence": w.ASN_LITE_LICENCE, "layers": _layers(w), "sky": w.SGP4_PACKAGE}
    x = linux
    return {"apis": LINUX, "capture": x.CAPTURE, "geoip": x.DBIP_LITE, "licence": x.GEOIP_LICENCE,
            "asn_licence": x.GEOIP_ASN_LICENCE, "layers": _layers(x), "sky": x.SGP4_PACKAGE}


def _layers(module) -> dict[str, str]:
    """Each data set's format, by the card of the source it is downloaded from."""
    return {"overpass": module.OVERPASS_API.name, "sparql": module.WIKIDATA.name, "geojson": module.EMODNET.name,
            "gml": module.TOPOLOGY_ZOO.name, "ourairports": module.OURAIRPORTS_API.name,
            "geonames": module.GEONAMES_API.name,
            # liminal-libs 1.104.0: the fibre, roads and railways, backbones, RIPE Atlas and the orbits
            "shapefile": module.NATURAL_EARTH_API.name, "mvt": module.AFTERFIBRE_API.name,
            "topohub": module.TOPOHUB_API.name, "atlas-probes": module.RIPE_ATLAS.name,
            "atlas-latest": module.RIPE_ATLAS.name, "omm-csv": module.CELESTRAK_API.name,
            # liminal-libs 1.107.0: the towns and counties, and a region's roads and buildings
            "geonames-places": module.GEONAMES_API.name, "osm-xml": module.OVERPASS_API.name}

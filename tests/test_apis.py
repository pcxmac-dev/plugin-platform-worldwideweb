"""What the plugin attaches to (apis.py, windows.py, linux.py): the cards of the system it runs on, each sound
(liminal_libs.sources.apis.problems), their links https; the data both firewalls named alike named once, and the two
copies moved from them still alike (the GeoIP sources' digest both firewalls' tests pinned); every outside host named
here and none in the library."""
from __future__ import annotations

import hashlib
import json
import re

from liminal_libs.sources.apis import problems

from plugin_platform_worldwideweb import WorldWideWebPlugin, apis, linux, windows

# the digest of the GeoIP sources (sha256 of the sources as canonical JSON: sorted keys, no spaces, UTF-8), as both
# firewalls' tests pinned it before the tab moved here (firewall-windows 0.9.0, firewall-linux 0.12.0)
GEOIP_SOURCES_SHA256 = "d51938accb2b636d7f4f261f1c5aeb8307cdf547060090aacacfbd069fa2ba95"


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                          .encode("utf-8")).hexdigest()


def test_each_systems_cards_are_sound_and_its_own():
    for system, capture in (("win32", "Npcap (packet capture)"), ("linux", "libpcap (packet capture)")):
        p = WorldWideWebPlugin(system)
        assert problems(p.apis) == [] and p.apis[0].name == capture
        assert len({a.name for a in p.apis}) == len(p.apis)
        for api in p.apis:
            for link in api.links:
                assert link.url.startswith("https://"), (api.name, link.url)
    assert WorldWideWebPlugin("darwin").apis == apis.LINUX  # libpcap's there too


def test_the_data_both_firewalls_named_alike_is_named_once_and_the_copies_agree():
    assert digest(list(apis.GEOIP_SOURCES)) == GEOIP_SOURCES_SHA256
    for name in ("GEOIP_SOURCES", "INFRASTRUCTURE", "RDAP_BOOTSTRAP"):
        assert digest(getattr(windows, name)) == digest(getattr(linux, name)), name
    assert apis.PUBLIC_DNS == linux.PUBLIC_DNS and apis.ATTRIBUTION == linux.ATTRIBUTION
    assert (apis.GEOIP_URL, apis.GEOIP_ASN_URL) == (linux.GEOIP_URL, linux.GEOIP_ASN_URL)
    p = WorldWideWebPlugin()
    assert (p.GEOIP_SOURCES, p.INFRASTRUCTURE, p.RDAP_BOOTSTRAP) == (apis.GEOIP_SOURCES, apis.INFRASTRUCTURE,
                                                                   apis.RDAP_BOOTSTRAP)


def test_the_licences_words_are_each_systems_own():
    assert WorldWideWebPlugin("win32").GEOIP_LICENCE == windows.CITY_LITE_LICENCE
    assert WorldWideWebPlugin("linux").GEOIP_LICENCE == linux.GEOIP_LICENCE
    for p in (WorldWideWebPlugin("win32"), WorldWideWebPlugin("linux")):
        assert "Creative Commons Attribution 4.0" in p.GEOIP_LICENCE and p.GEOIP_ASN_LICENCE


def test_every_data_set_has_its_sources_card():
    for system in ("win32", "linux"):
        layers = apis.for_system(system)["layers"]
        names = {a.name for a in apis.for_system(system)["apis"]}
        assert {d["format"] for d in apis.INFRASTRUCTURE} <= set(layers) and set(layers.values()) <= names


def test_every_outside_host_is_named_here_not_in_the_library():
    import liminal_libs.machines.worldweb as base

    source = open(base.__file__, encoding="utf-8").read()
    assert not re.search(r"https?://", source)
    hosts = {re.match(r"https://([^/]+)", d["url"]).group(1) for d in apis.INFRASTRUCTURE if d.get("url")}
    assert "overpass-api.de" in hosts

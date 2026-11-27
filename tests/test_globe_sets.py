"""The globe's newer data sets, their cards and the sky (liminal-libs 1.104.0, the Monday list's items 24, 27, 28, 29
and 32, with the user's answers of 2026-11-26), moved here from both firewalls' tests with the tab (firewall-windows
0.10.0's and firewall-linux 0.13.0's test_netstat.py), their assertions kept: each system's copy is checked alike
(`cards`: windows.py, linux.py), and the data sets' digest both firewalls pinned is pinned here. Nothing is downloaded:
the data sets' forms and the sky's spec are read on this machine alone."""
from __future__ import annotations

import hashlib
import json

import pytest

from liminal_libs.machines import infrastructure, satellites
from liminal_libs.machines.infrastructure import DataSet, Index, form
from liminal_libs.machines.world import size_words
from liminal_libs.sources.apis import problems

from plugin_platform_worldwideweb import WorldWideWebPlugin, apis, linux, windows

# the data sets' digest (sha256 of INFRASTRUCTURE as canonical JSON: sorted keys, no spaces, UTF-8), as both firewalls'
# tests pinned it (firewall-windows 0.10.0, firewall-linux 0.13.0: nineteen data sets); 0.3.0 (liminal-libs 1.107.0,
# Monday list item 25): twenty-four, the map's five after them, this plugin's alone
INFRASTRUCTURE_SHA256 = "63cb77f1560e273a8b1dc1afa3c5dcff2e71a65d75024839a9406b019b5f9d11"
FIREWALLS_SHA256 = "15a12e765ec87d2314e9510c29d62e600901001d7600a122a9d0c09774f48e8a"  # the nineteen
SYSTEMS = {"win32": windows, "linux": linux}


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                          .encode("utf-8")).hexdigest()


@pytest.fixture(params=sorted(SYSTEMS))
def system(request):
    return request.param


@pytest.fixture
def cards(system):
    return SYSTEMS[system]


def _newer_sets(cards) -> dict:
    return {d["id"]: DataSet.of(d) for d in cards.INFRASTRUCTURE[8:]}


def test_the_nineteen_data_sets_are_both_firewalls_and_their_digest_is_the_one_they_pinned(cards):
    ids = [d["id"] for d in cards.INFRASTRUCTURE]
    assert ids == ["osm-datacentres", "osm-cables", "osm-lines", "wikidata", "emodnet-cables", "topology-zoo",
                   "ourairports", "geonames-cities",  # liminal-libs 1.73.0: the airports and the cities
                   # liminal-libs 1.104.0: fibre, its stand-ins, backbones, RIPE Atlas, the satellites
                   "afterfibre", "ne-roads", "ne-railways", "ne-roads-na", "topohub-world", "atlas-probes",
                   "atlas-traceroutes", "atlas-traceroutes6", "celestrak-starlink", "celestrak-oneweb",
                   "celestrak-hughesnet",
                   # liminal-libs 1.107.0: the map's names, boundaries, towns, roads and buildings
                   "ne-countries", "ne-states", "ne-state-lines", "geonames-places", "osm-streets"]
    assert digest(list(cards.INFRASTRUCTURE)) == INFRASTRUCTURE_SHA256 == digest(list(apis.INFRASTRUCTURE))
    assert digest(list(cards.INFRASTRUCTURE[:19])) == FIREWALLS_SHA256  # the nineteen both firewalls pinned, as were
    for said in cards.INFRASTRUCTURE:
        d = DataSet.of(said)  # https only, a licence and a credit, a size, a known format: else a ValueError
        assert d.address().startswith("https://") and d.host in {
            "overpass-api.de", "query.wikidata.org", "ows.emodnet-humanactivities.eu", "raw.githubusercontent.com",
            "davidmegginson.github.io", "download.geonames.org", "d316kar6yg8hyq.cloudfront.net",
            "www.naturalearthdata.com", "ftp.ripe.net", "atlas.ripe.net", "celestrak.org"}


def test_the_newer_data_sets_are_read_by_the_library_each_with_its_licence_and_credit_said_first(cards, tmp_path):
    """Item 24: AfTerFibre's fibre as its map's 56 tiles at zoom 5 (its site offers no file now), Natural Earth's roads
    and railways as stand-ins for fibre, their one redirect to its CDN alone; items 28 and 29: TopoHub's model and RIPE
    Atlas's probes and traceroutes, the traceroutes read with the probes; item 32: CelesTrak's three constellations,
    asked compressed, never twice on a busy answer, Update… held back 2 hours, HughesNet's three satellites by their
    numbers. Each said whole and offered as the eight before them (form)."""
    sets = _newer_sets(cards)
    fibre = sets["afterfibre"]
    assert (fibre.format, fibre.layer, fibre.member, len(fibre.tiles)) == ("mvt", "fibre", "fiber", 56)
    assert {z for z, _, _ in fibre.tiles} == {5} and fibre.host == "d316kar6yg8hyq.cloudfront.net"
    assert "never kept" in fibre.about and "contributors' names and e-mail addresses are never kept" in fibre.licence
    for ident, layer, member in (("ne-roads", "roads", "ne_10m_roads"),
                                 ("ne-railways", "railways", "ne_10m_railroads")):
        d = sets[ident]
        assert (d.format, d.layer, d.member, d.stand_in, d.step) == ("shapefile", layer, member, True, 0.05)
        assert d.hosts == ("naciscdn.org",) and d.url.endswith(f"/download/10m/cultural/{member}.zip")
        assert "a stand-in for fibre" in d.title and d.licence_name == "Public domain"
    assert dict(sets["ne-roads"].drop) == {"featurecla": ("Ferry",)}
    assert dict(sets["ne-railways"].drop) == {"featurecla": ("Railroad ferry",)}
    assert sets["topohub-world"].format == "topohub" and "No licence is stated" in sets["topohub-world"].licence
    probes, traces = sets["atlas-probes"], sets["atlas-traceroutes"]
    assert (probes.format, traces.format, traces.needs) == ("atlas-probes", "atlas-latest", "atlas-probes")
    assert traces.addresses(range(1, 601)) == [f"{cards.ATLAS_LATEST}?format=json&probe_ids="
                                               + ",".join(str(i) for i in range(at, at + 300)) for at in (1, 301)]
    for d in (probes, traces):
        assert "article 4.5" in d.licence and "non-commercial" in d.licence_name
    sky = [sets[f"celestrak-{c}"] for c in ("starlink", "oneweb", "hughesnet")]
    assert [d.constellation for d in sky] == ["starlink", "oneweb", "hughesnet"]  # their colours' order
    assert all((d.format, d.retry, d.every, d.gzip, d.host) == ("omm-csv", False, 7200.0, True, "celestrak.org")
               for d in sky)
    assert sky[2].addresses() == [f"{cards.CELESTRAK_GP}?CATNR={n}&FORMAT=csv" for n in ("38551", "41893", "57479")]
    for d in sets.values():
        assert d.credit["text"] in d.licence and d.about and d.title  # the credit the licence asks for, in its words
        f = form(d, tmp_path)
        words = f["confirm"]["words"]
        assert f["job"] is True and f["hook"] == "world_layer_get" and size_words(d.size) in words
        assert words.index(d.licence) < words.index("You are asked to accept it next")  # the licence first


def test_hughesnets_satellites_are_drawn_with_their_full_cap(cards, tmp_path):
    """The user, 2026-11-26 ("Full 25° cap"): no beams' countries are named, so the sky gives each HughesNet satellite
    its full 25-degree cap: no beams in the globe's spec."""
    assert _newer_sets(cards)["celestrak-hughesnet"].beams == ()
    assert not hasattr(cards, "HUGHESNET_BEAMS") and not hasattr(cards, "AMERICAS")
    view = satellites.SkyView(Index(tmp_path / "infrastructure", cards.INFRASTRUCTURE), cards.SGP4_PACKAGE,
                              data_dir=tmp_path)
    assert [c["beams"] for c in view.spec()["constellations"]] == [{}, {}, {}]


def test_the_users_answers_of_2026_11_26_are_in_the_data_sets_and_their_words(cards, tmp_path):
    """The user, 2026-11-26: RIPE Atlas's every connected probe, and IPv6 (6152) beside IPv4 (5151), their limits
    raised for them alone and said in their confirmations; CelesTrak's orbits refreshed by themselves while the tab is
    open, nothing asked for 15 minutes after a 500 or 503; North America's roads offered on their own, their limit
    raised; AfTerFibre's licence said unconfirmed; TopoHub's data said to state no licence."""
    sets = _newer_sets(cards)
    v4, v6 = sets["atlas-traceroutes"], sets["atlas-traceroutes6"]
    assert (v4.ask, v4.family, v4.needs, v4.url) == ("probes", 4, "atlas-probes", cards.ATLAS_LATEST)
    assert (v6.ask, v6.family, v6.needs, v6.url) == ("probes", 6, "atlas-probes", cards.ATLAS_LATEST6)
    assert "/measurements/6152/" in v6.url and (v4.most, v6.most) == (100 << 20, 64 << 20)
    assert v4.limit > infrastructure.MAX_ANSWER and sets["atlas-probes"].most == 0
    words = form(v4, tmp_path)["confirm"]["words"]
    assert size_words(v4.size) in words and "a limit raised for this data set alone" in words
    for d in (v4, v6, sets["atlas-probes"]):
        assert "non-commercial" in d.licence_name and "article 4.5" in d.licence
        assert d.credit["text"] == "RIPE Atlas (RIPE NCC)" and d.credit["text"] in d.licence
    sky = [sets[f"celestrak-{c}"] for c in ("starlink", "oneweb", "hughesnet")]
    assert all((d.refresh, d.pause, d.every, d.retry, d.gzip) == (True, 900.0, 7200.0, False, True) for d in sky)
    assert ("fetched again by themselves every 2 hours at the soonest, and only while the World Wide Web tab is open"
            in sky[0].licence) and "never again by themselves" not in sky[0].licence
    assert "again by itself every 2 hours at the soonest" in form(sky[0], tmp_path)["confirm"]["words"]
    na = sets["ne-roads-na"]
    assert (na.layer, na.stand_in, na.most, na.size, na.hosts) == ("roads", True, 96 << 20, 45_570_000,
                                                                   ("naciscdn.org",))
    assert na.url == cards.NATURAL_EARTH_DOWNLOAD + "ne_10m_roads_north_america.zip" and na.member == ""
    words = form(na, tmp_path)["confirm"]["words"]
    assert size_words(na.size) in words and "a limit raised for this data set alone" in words
    assert "(whose link sends it on to naciscdn.org, the only host it may go to)" in words
    assert "sends it on once to naciscdn.org" in na.licence
    fibre = sets["afterfibre"]
    assert fibre.licence_name.startswith("unconfirmed") and fibre.licence.startswith(
        "AfTerFibre's licence is unconfirmed.")
    assert "No licence is stated for its data" in sets["topohub-world"].licence
    assert "no licence stated for its data" in sets["topohub-world"].about


def test_the_sgp4_package_is_pinned_offered_with_its_sum_and_licence_and_nothing_is_placed_without_it(system, cards,
                                                                                                    tmp_path):
    """Item 32: the orbit math is the sgp4 package's, pinned here (its wheel's address, size and sha256 as PyPI's own
    file list gave them), offered on the tab beside the data sets, and until it is downloaded the sky says it needs it
    and places nothing. Each constellation its own colour, in the data sets' order. The plugin pins its system's."""
    package = satellites.Package.of(cards.SGP4_PACKAGE)
    assert package.version == "2.27" and package.licence_name == "MIT" and "MIT licence" in package.licence
    assert package.source.url.startswith("https://files.pythonhosted.org/packages/")
    assert package.source.url.endswith("/" + package.source.name) and len(package.source.sha256) == 64
    assert WorldWideWebPlugin(system).SKY_PACKAGE is cards.SGP4_PACKAGE and "satellites" in cards.SGP4_API.about
    assert dict(WorldWideWebPlugin(system).KEEPS)["licence-sgp4-2.27"].startswith(
        "your acceptance of the sgp4 package 2.27's licence")  # one pair a version (the user, 2026-11-26)
    view = satellites.SkyView(Index(tmp_path / "infrastructure", cards.INFRASTRUCTURE), cards.SGP4_PACKAGE,
                              data_dir=tmp_path)
    spec = view.spec()
    assert [(c["id"], c["slot"], c["count"]) for c in spec["constellations"]] == [
        ("starlink", 1, 0), ("oneweb", 2, 0), ("hughesnet", 3, 0)]
    assert spec["needs"] and "sgp4" in view.read(0)["needs"]  # nothing placed without the package
    [offer] = view.forms()
    words = offer["confirm"]["words"]
    assert offer["job"] is True and package.source.sha256 in words and "files.pythonhosted.org" in words
    assert size_words(package.source.size) in words and offer["fields"][0]["words"] == package.licence
    assert not (tmp_path / "packages").exists()  # nothing downloaded, nothing made


def test_the_newer_sources_cards_name_their_pages_and_the_requests_made_of_them(system, cards):
    named = {a.name: a for a in apis.for_system(system)["apis"]}
    for card in cards.GLOBE2:
        assert named[card.name] is card and card.verified == cards.VERIFIED_GLOBE2 == "2026-11-26"
        assert card.used and all("on the World Wide Web tab" in c.used for c in card.used)
    for card in (cards.NATURAL_EARTH_API, cards.AFTERFIBRE_API, cards.TOPOHUB_API, cards.RIPE_ATLAS):
        assert card.link("terms")
    assert "never decoded or kept" in cards.AFTERFIBRE_API.about and "art. 4.5" in cards.RIPE_ATLAS.limits
    assert "every 2 hours" in cards.CELESTRAK_API.limits and cards.SGP4_PACKAGE["url"] in cards.SGP4_API.used[0].name
    assert problems(apis.for_system(system)["apis"]) == []
    layers = apis.for_system(system)["layers"]
    assert {layers[f] for f in ("shapefile", "mvt", "topohub", "atlas-probes", "atlas-latest", "omm-csv")} == {
        c.name for c in cards.GLOBE2 if c is not cards.SGP4_API}


def test_the_cards_kept_word_for_word_per_system_say_the_same_of_the_same_sources():
    """Each system's cards moved word for word from its own firewall: the same names, kinds, links and calls of the
    same sources (their words differ only where a firewall wrote its own), and the data sets once."""
    for w, x in zip(windows.GLOBE2, linux.GLOBE2):
        assert (w.name, w.kind, w.verified) == (x.name, x.kind, x.verified)
        assert [lk.url for lk in w.links] == [lk.url for lk in x.links]
    assert digest(list(windows.GLOBE2_SETS)) == digest(list(linux.GLOBE2_SETS))


def test_the_sgp4_wheel_pinned_is_this_machines_on_windows():
    """The user, 2026-11-26: the right wheel a machine, as PyPI's own file list of 2.27 gave it: on x86-64 with Python
    3.11 or later the abi3 win_amd64 wheel (its C extension); on arm64 (no Windows arm64 wheel is published) or an
    older Python, the pure Python one, the same math, slower."""
    cards = windows
    assert cards.sgp4_wheel("AMD64", (3, 15)) == "win_amd64" and cards.sgp4_wheel("ARM64", (3, 15)) == "any"
    assert cards.sgp4_wheel("AMD64", (3, 10)) == "any"
    fast, pure = cards.sgp4_package("win_amd64"), cards.sgp4_package("any")
    assert (fast["name"], fast["size"], fast["sha256"]) == (
        "sgp4-2.27-cp311-abi3-win_amd64.whl", 148_879,
        "827c63feb60987ad177c2c80f3a927e721ead2f444d6560cd2a4337ca90d2490")
    assert (pure["name"], pure["size"], pure["sha256"]) == (
        "sgp4-2.27-py3-none-any.whl", 123_299, "5f3f5716649988b638fbe7fcda592830e0956f548ca273b93cfa5f75917b9087")
    assert fast["url"] == ("https://files.pythonhosted.org/packages/d5/b5/"
                           "6e76ddece37a130c1c4c33a0ca2ae381c7aad733ca8e3d9b451594711fc0/"
                           "sgp4-2.27-cp311-abi3-win_amd64.whl")
    for pinned in (fast, pure):
        assert satellites.Package.of(pinned).source.url.endswith("/" + pinned["name"])


def test_the_sgp4_wheel_pinned_is_this_machines_on_linux():
    """The user, 2026-11-26: on Linux the faster manylinux abi3 wheel, as PyPI's own file list of 2.27 gave it, on
    x86-64 with glibc and Python 3.11 or later; the pure wheel on arm64, on musl's libc and on an older Python."""
    cards = linux
    assert cards.sgp4_wheel("x86_64", "glibc", (3, 12)) == "manylinux_x86_64"
    assert cards.sgp4_wheel("aarch64", "glibc", (3, 12)) == "any"  # arm64: the pure wheel
    assert cards.sgp4_wheel("x86_64", "", (3, 12)) == "any"  # musl's libc: no manylinux wheel loads
    assert cards.sgp4_wheel("x86_64", "glibc", (3, 10)) == "any"  # abi3 for 3.11 on
    fast, pure = cards.sgp4_package("manylinux_x86_64"), cards.sgp4_package("any")
    assert fast["name"] == "sgp4-2.27-cp311-abi3-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl"
    assert (fast["size"], pure["size"]) == (218_130, 123_299)
    assert cards.SGP4_PACKAGE == cards.sgp4_package(cards.sgp4_wheel())
    for pinned in (fast, pure):
        assert satellites.Package.of(pinned).source.url.endswith("/" + pinned["name"])


def test_the_maps_data_sets_are_read_by_the_library_with_their_sizes_licences_and_credits_said_first(cards, tmp_path):
    """0.3.0 (liminal-libs 1.107.0, Monday list item 25; the user, 2026-11-26: "From 64x" and "Your area only"): the
    countries' and the states' names and the states' boundaries (Natural Earth, public domain), the towns and the
    counties (GeoNames, CC BY 4.0, two files on one click), and a region's roads and buildings round a place
    (OpenStreetMap through the Overpass API, ODbL, its credit drawn while they are), each offered with its size and
    licence, nothing downloaded; the region asked round no place until the globe has a home or one is added."""
    sets = {d["id"]: DataSet.of(d) for d in cards.MAPS_SETS}
    assert [d.layer or d.format for d in sets.values()] == ["countrynames", "statenames", "states", "geonames-places",
                                                            "osm-xml"]
    countries, states, lines = sets["ne-countries"], sets["ne-states"], sets["ne-state-lines"]
    assert countries.label == ("LABEL_X", "LABEL_Y", "MIN_LABEL") and states.label == ("longitude", "latitude",
                                                                                     "min_label")
    assert (countries.size, states.size, lines.size) == (4_700_000, 14_220_000, 5_720_000)
    assert not any(d.stand_in for d in (countries, states, lines)) and lines.step == 0.01
    assert all(d.hosts == ("naciscdn.org",) and d.licence_name == "Public domain" for d in (countries, states, lines))
    assert "label goes" in countries.licence and "roads and railways" not in countries.licence
    places = sets["geonames-places"]
    assert places.addresses() == ["https://download.geonames.org/export/dump/cities500.zip",
                                  "https://download.geonames.org/export/dump/admin2Codes.txt"]
    assert places.credit == cards.GEONAMES_CREDIT and places.limit == 48 << 20 and "middle of its towns" in (
        places.licence)
    streets = sets["osm-streets"]
    assert streets.region == (20.0, 0.05) and streets.addresses() == [] and streets.credit == cards.OSM_CREDIT
    assert streets.credit["text"] == "© OpenStreetMap contributors" and streets.limit == 128 << 20
    home = streets.placed(51.5072, -0.1276, "London")
    assert home.id == "osm-streets-n5151w00013" and len(home.addresses()) == 24  # 4 by 6 pieces of 0.05 degrees
    assert all(a.startswith("https://overpass-api.de/api/interpreter?data=") for a in home.addresses())
    assert "never this machine's address" in streets.licence
    index = Index(tmp_path, list(cards.INFRASTRUCTURE))
    table = {r[0]["text"] if isinstance(r[0], dict) else r[0]: r for r in index.table()["rows"]}
    assert table["Major roads and buildings"][4]["text"] == "needs a place"  # round no place yet
    assert "Another region: Major roads and buildings" in table
    index.place_regions({"lat": 51.5072, "lon": -0.1276, "label": "London"})
    words = {f["id"]: f for f in index.forms()}["world-layer-osm-streets-n5151w00013"]["confirm"]["words"]
    assert "overpass-api.de" in words and size_words(60_000_000) in words and "in 24 requests" in words
    geonames = form(places, tmp_path)["confirm"]["words"]
    assert "in 2 requests" in geonames and size_words(15_600_000) in geonames
    layers = apis.for_system("win32" if cards is windows else "linux")["layers"]
    assert layers["geonames-places"] == cards.GEONAMES_API.name and layers["osm-xml"] == cards.OVERPASS_API.name

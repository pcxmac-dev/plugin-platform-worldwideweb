"""The World Wide Web tab, as the firewalls' tests had it until it moved here (firewall-windows 0.9.0's test_world.py,
its assertions kept over the plugin and a stand-in firewall): watching starts with the tab's ask and stops by itself
after the viewing timeout, and on detach; the GeoIP file is DB-IP's, downloaded only once its licence is accepted, its
places then credited to DB-IP; home is the place set through the login; the tab's facts are what it knows, asking
nothing; the watching's switch is the plugin's. Nothing is captured or downloaded: the capture and the download are
stand-ins, and the GeoIP file is a tiny one written here."""
from __future__ import annotations

import gzip

import pytest

from liminal_libs import geo
from liminal_libs.capture import ACK, SYN
from liminal_libs.machines import geosources
from liminal_libs.machines.world import LicenceRefused
from liminal_libs.machines.worldweb import HOME_PLACE_VAR

from conftest import wait_for, watching
from mmdb import PLACES, mmdb
from standins import (LAN, LONDON, Clock, Downloads, Feed, StandInFirewall, Watched, page, pk, platform,
                      sock)

needs_reader = pytest.mark.skipif(not geo.available()[0], reason="maxminddb is not installed here")
NOVEMBER = "https://download.db-ip.com/free/dbip-city-lite-2026-11.mmdb.gz"  # as DB-IP's download page gives it


@needs_reader
def test_the_tab_watches_this_machines_adapter_while_it_is_asked_and_stops_by_itself(tmp_path):
    clock, feeds = Clock(), []

    def factory():
        feeds.append(Feed([pk(1.0, LONDON, 51000, LAN, 8765, SYN), pk(1.1, LAN, 8765, LONDON, 51000, SYN | ACK)]))
        return feeds[-1]
    web = Watched(capture_factory=factory, geo_folder=tmp_path / "geoip", clock=clock, timeout=20.0)
    app, web = platform(StandInFirewall(rows=[sock(LONDON, 443)]), plugin=web)
    assert feeds == [] and watching() == []  # nothing runs before the tab is asked
    out = page(app, "worldwideweb", "world")
    view = web.world_view()
    assert view.running and feeds[0].opened == 1 and web.made == 1
    assert "Watching every packet at this machine's network adapter (192.168.1.20)" in out["note"]
    assert wait_for(lambda: view.watcher.status()["packets"] == 2)
    clock.t += 21  # nobody looked for longer than the timeout
    assert wait_for(lambda: not view.running) and feeds[0].closed == 1
    page(app, "worldwideweb", "world")
    assert view.running and len(feeds) == 2
    web.detach()
    assert not view.running and watching() == [] and web.world_view(make=False) is None


@needs_reader
def test_db_ips_file_is_downloaded_only_once_its_licence_is_accepted_and_its_places_credited(tmp_path):
    downloads = Downloads({NOVEMBER: gzip.compress(mmdb(PLACES))})
    web = Watched(geo_folder=tmp_path / "geoip", fetch=downloads)
    app, web = platform(StandInFirewall(), plugin=web)
    out = page(app, "worldwideweb", "world")
    assert out["forms"] and downloads.asked == []  # its install offered, nothing fetched
    with pytest.raises(LicenceRefused):
        web.world_geoip(False)
    assert downloads.asked == []
    said = web.world_geoip(True)
    assert said["ok"] and downloads.asked == [NOVEMBER]
    out = page(app, "worldwideweb", "world")
    assert out["globe"]["attribution"]["text"] == "IP Geolocation by DB-IP"
    web.detach()


@needs_reader
def test_home_is_the_place_set_through_the_login(tmp_path):
    folder = tmp_path / "geoip"
    folder.mkdir()
    (folder / "dbip-city-lite-2026-11.mmdb").write_bytes(mmdb(PLACES))
    web = Watched(geo_folder=folder)
    app, web = platform(StandInFirewall(), plugin=web, pairs={HOME_PLACE_VAR: "-33.87,151.21,Sydney"})
    home = page(app, "worldwideweb", "world")["globe"]["home"]
    assert home["label"] == "Sydney" and (home["lat"], home["lon"]) == (-33.87, 151.21)
    web.detach()


def test_the_tabs_facts_are_what_it_knows_and_asking_them_starts_nothing(tmp_path):
    web = Watched(geo_folder=tmp_path / "geoip")
    app, web = platform(StandInFirewall(), plugin=web)
    assert web.api_facts() == {} and web.made == 0  # nothing made for them
    page(app, "worldwideweb", "world")
    facts = web.api_facts()
    capture = facts["Npcap (packet capture)"]
    assert capture["Watching"].startswith("watching") and capture["The firewall serving it"] == "firewall-windows"
    assert facts["DB-IP IP to City Lite"]["GeoIP file"]
    layers = [card for card in facts if card != "Npcap (packet capture)" and card != "DB-IP IP to City Lite"]
    assert layers and all("not downloaded" in words for card in layers for words in facts[card].values())
    web.detach()


def test_the_watching_switch_is_the_plugins_by_its_old_name(tmp_path):
    web = Watched(geo_folder=tmp_path / "geoip")
    app, web = platform(StandInFirewall(), plugin=web)
    out = page(app, "worldwideweb", "world")
    assert "world-watching" in {f["id"] for f in out["forms"]}
    assert web.world_watching("always")["ok"] and web.world_watch_mode(fresh=True) == "always"
    assert web.world_view().watcher.timeout == float("inf")
    web.world_watching("shown")
    assert web.world_view().watcher.timeout == web.world_view().timeout
    web.detach()


def test_on_linux_the_capture_is_libpcaps(tmp_path):
    web = Watched("linux", geo_folder=tmp_path / "geoip")
    assert web.apis[0].name == "libpcap (packet capture)"
    app, web = platform(StandInFirewall("firewall-linux"), plugin=web)
    page(app, "worldwideweb", "world")
    assert "libpcap (packet capture)" in web.api_facts()
    web.detach()


def test_the_sky_and_the_layers_by_area_are_the_plugins_tab_now(tmp_path):
    """liminal-libs 1.104.0's sky, moved with the tab: the globe names the satellites' hook (world_sky) and its
    constellations in the data sets' order, the sgp4 package is offered beside the data sets, its places say they need
    it until it is downloaded, and its download and removal are the page's alone; the layers are read by area. None
    of it is a firewall's any more."""
    fw = StandInFirewall()
    app, web = platform(fw)
    out = page(app, "worldwideweb", "world")
    g = out["globe"]
    assert g["layer_hook"] == "world_layer" and g["layer_area"] is True
    assert g["sky"]["hook"] == "world_sky" and [c["id"] for c in g["sky"]["constellations"]] == [
        "starlink", "oneweb", "hughesnet"]
    assert "world-sky-package" in {f["id"] for f in out["forms"]}
    assert "sgp4" in page(app, "worldwideweb", "world_sky", 0)["needs"]  # nothing placed without the package
    with pytest.raises(geosources.NotAsked):
        web.world_sky_get(True)  # not asked from the page: refused inside the hook too
    with pytest.raises(geosources.NotAsked):
        web.world_sky_remove()
    assert {"world_sky_get", "world_sky_remove"} <= set(web.PAGE_ONLY_HOOKS) and "world_sky" in web.READ_HOOKS
    assert not {"world_sky", "world_sky_get", "world_sky_remove", "world_layer"} & set(fw.interface()["hooks"])
    web.detach()


def test_the_globe_has_a_heat_always_and_a_data_set_for_every_kind_of_hub(tmp_path):
    """liminal-libs 1.106.0 (the Monday list's item 27): the tab's globe always has a heat, an empty one with nothing
    traced (no straight line drawn), and its hubs; each kind of hub the library names a route by is fed by one of this
    plugin's data sets, so every kind can be downloaded here."""
    from liminal_libs.machines import network

    from plugin_platform_worldwideweb import apis
    fw = StandInFirewall()
    app, web = platform(fw)
    g = page(app, "worldwideweb", "world")["globe"]
    assert g["heat"] == [] and g["heat_by"] == "connections" and g.get("hubs", []) == []
    feeds = {"landings": "osm-cables", "exchanges": "wikidata", "datacentres": "osm-datacentres",
             "pops": "topology-zoo", "modelcities": "topohub-world", "cities": "geonames-cities"}
    assert set(feeds) == set(network.HUB_LAYERS)
    assert set(feeds.values()) <= {d["id"] for d in apis.INFRASTRUCTURE}
    web.detach()

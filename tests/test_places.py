"""The one service the plugin offers, `places`: the GeoIP places of addresses, from the file on this machine, which a
firewall's Netstat tab asks for its place column (liminal-libs 1.105.0); at most 2,000 addresses, nothing private or
local placed, none with no file installed. And the firewall's Netstat tab asking it through the platform."""
from __future__ import annotations

import pytest

from liminal_libs import geo
from liminal_libs.machines import worldweb

from mmdb import PLACES, mmdb
from standins import LONDON, StandInFirewall, page, platform, sock

needs_reader = pytest.mark.skipif(not geo.available()[0], reason="maxminddb is not installed here")


@pytest.fixture
def geo_folder(tmp_path):
    folder = tmp_path / "data" / "geoip"
    folder.mkdir(parents=True)
    (folder / "dbip-city-lite-2026-11.mmdb").write_bytes(mmdb(PLACES))
    return folder


@needs_reader
def test_places_are_the_files_and_nothing_private_is_placed(geo_folder):
    app, web = platform()
    got = page(app, "worldwideweb", "places", [LONDON, "192.168.1.20", "127.0.0.1", "::1", "not an address"])
    assert got["why"] == "" and got["stamp"].startswith("2026-11")
    assert got["places"][LONDON]["city"] == "London" and got["places"][LONDON]["country"] == "GB"
    assert all(got["places"][a] is None for a in ("192.168.1.20", "127.0.0.1", "::1", "not an address"))


@needs_reader
def test_at_most_two_thousand_are_taken(geo_folder):
    app, web = platform()
    got = web.places([f"81.2.{i // 250}.{i % 250}" for i in range(3000)])
    assert len(got["places"]) == worldweb.PLACES_MOST == 2000


def test_with_no_file_none_is_placed_and_why():
    app, web = platform()
    got = web.places([LONDON])
    assert got == {"places": {}, "stamp": "", "why": "no GeoIP file is installed: the World Wide Web tab offers one"}
    with pytest.raises(ValueError):
        web.places(LONDON)


@needs_reader
def test_a_firewalls_netstat_tab_places_its_hosts_through_it(geo_folder):
    fw = StandInFirewall(rows=[sock(LONDON, 443)])
    app, web = platform(fw)
    out = page(app, "firewall-windows", "netstat")
    flows = out["flows"]["rows"]
    assert flows[0]["name"] == "London, United Kingdom"  # the place column, from this plugin's file
    fw.netstat_view().book.flush()
    (host,) = [h for h in fw.netstat_view().book.hosts() if h["host"] == LONDON]
    assert host["city"] == "London" and host["placed"].startswith("2026-11")  # kept in the firewall's database


def test_a_firewalls_netstat_tab_says_why_with_no_plugin_to_place():
    from liminal_libs.apps import App
    from liminal_libs.apps.authorization import EnvironmentLogin

    app = App(log=lambda m: None, login=EnvironmentLogin(env={}))
    fw = StandInFirewall(rows=[sock(LONDON, 443)])
    app.attach(fw)
    out = page(app, "firewall-windows", "netstat")
    assert "No place is shown: the World Wide Web plugin is not attached" in out["note"]

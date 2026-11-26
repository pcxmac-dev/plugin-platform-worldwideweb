"""What the plugin asks of a firewall, through the platform (it imports none): which firewall serves the tab (the one
LIMINAL_WWW_FIREWALL names, else the first attached that answers; another after a refusal), the tab drawn with none and
why, no lock of the plugin held while a firewall answers, the hosts recorded and the routes kept there, Linux's words on
what an XDP program drops, and the changes only another plugin may ask refused to the page."""
from __future__ import annotations

import pytest

from liminal_libs import sockets
from liminal_libs.apps import asking
from liminal_libs.machines import worldweb
from liminal_libs.machines.worldweb import NO_FIREWALL

from standins import LONDON, NOW, WEB6, LinuxStandIn, StandInFirewall, page, platform, sock


def rows():
    return [sock(LONDON, 443), sock(WEB6, 443, local="2001:db8:1::20", local_port=52000)]


def test_the_first_firewall_that_answers_serves_and_another_after_a_refusal(monkeypatch):
    monkeypatch.setattr(sockets, "READ_S", 0.0)  # each ask reads anew
    linux = StandInFirewall("firewall-linux", refuse="for a native Linux machine")
    windows = StandInFirewall("firewall-windows", rows())
    app, web = platform(linux, windows)
    assert web.firewalls() == ["firewall-linux", "firewall-windows"]
    out = page(app, "worldwideweb", "world")
    assert web.firewall() == "firewall-windows" and NO_FIREWALL not in out["note"] and windows.readings == 1
    windows.refuse, linux.refuse = "detached", ""
    page(app, "worldwideweb", "world")
    assert web.firewall() == "firewall-linux"


def test_the_setting_names_the_firewall_serving_it():
    first, second = StandInFirewall("firewall-windows"), StandInFirewall("firewall-linux")
    app, web = platform(first, second, pairs={worldweb.FIREWALL_VAR: "firewall-linux"})
    page(app, "worldwideweb", "world")
    assert web.firewall() == "firewall-linux" and first.readings == 0
    status = web.status()
    facts = dict(status["tables"][0]["rows"])
    assert facts["The firewall serving it"] == "firewall-linux" and facts["Named by LIMINAL_WWW_FIREWALL"]


def test_with_no_firewall_the_traffic_alone_and_why():
    app, web = platform()
    out = page(app, "worldwideweb", "world")
    assert NO_FIREWALL in out["note"] and "globe" in out
    assert "no firewall serving yet" in web.status()["summary"]


def test_no_lock_of_the_plugin_is_held_while_a_firewall_answers(monkeypatch):
    fw = StandInFirewall(rows=rows())
    held = []
    original = fw.netstat_seen

    def seen():
        held.append(worldweb._WORLD_LOCK.locked() or worldweb._NETSTAT_LOCK.locked())
        return original()
    monkeypatch.setattr(fw, "netstat_seen", seen)
    app, web = platform(fw)
    page(app, "worldwideweb", "world")
    page(app, "worldwideweb", "world_show", "hosts")
    page(app, "worldwideweb", "world")
    assert held and not any(held)


def test_the_hosts_view_shows_what_the_firewall_recorded():
    fw = StandInFirewall(rows=rows())
    app, web = platform(fw)
    page(app, "worldwideweb", "world")  # the reading, recorded by the firewall
    fw.netstat_view().book.flush()
    assert page(app, "worldwideweb", "world_show", "hosts")["ok"]
    out = page(app, "worldwideweb", "world")
    titles = [t["title"] for t in out["tables"]]
    assert titles[:4] == ["What the globe shows", "Programs", "Ports", "Hosts"]
    hosts = next(t for t in out["tables"] if t["title"] == "Hosts")
    assert {LONDON, WEB6} <= {str(c.get("text") if isinstance(c, dict) else c) for r in hosts["rows"] for c in r}
    with pytest.raises(ValueError, match="recorded by firewall-windows"):
        web.netstat_view().forget(True)


def test_a_route_traced_is_kept_by_the_firewall():
    fw = StandInFirewall(rows=rows())
    app, web = platform(fw)
    page(app, "worldwideweb", "world")
    assert web.traced == [] and web.world_routes().describe()["waiting"] == 2  # handed the internet's two, not traced
    web._keep_route(LONDON, NOW, True, "icmp", [{"n": 1, "address": LONDON, "ms": 9.0}], "London")
    fw.netstat_view().book.flush()
    assert fw.hosts_routes() == [LONDON] and web._routed() == {LONDON}


def test_linuxs_words_on_what_the_capture_cannot_see(monkeypatch):
    fw = LinuxStandIn(unseen="An XDP program at eth0 drops packets before libpcap sees them.")
    app, web = platform(fw)
    page(app, "worldwideweb", "world")
    monkeypatch.setattr(web.world_view(), "address", "192.168.1.20")
    out = page(app, "worldwideweb", "world")
    assert out["note"].endswith("An XDP program at eth0 drops packets before libpcap sees them.")


def test_the_changes_only_another_plugin_asks_are_refused_to_the_page():
    fw = StandInFirewall()
    app, web = platform(fw)
    for hook, args in (("hosts_keep_route", (LONDON, NOW, True, "icmp", [], "")),
                       ("hosts_keep_places", ("2026-11-01", {})), ("hosts_clear_places", ("places", "x%"))):
        with pytest.raises(asking.AskRefused):
            page(app, "firewall-windows", hook, *args)

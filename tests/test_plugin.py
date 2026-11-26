"""The plugin as the platform lists it: valid on every system, its Main tab (the firewall serving the tab, those that
can, the capture, the GeoIP file) asking nothing anew, its tab asked through the platform, and the command line."""
from __future__ import annotations

import plugin_platform_worldwideweb as module
from plugin_platform_worldwideweb import __main__ as cli

from standins import LinuxStandIn, StandInFirewall, page, platform


def test_it_is_for_every_system_and_always_present():
    for system in ("win32", "linux", "darwin"):
        p = module.WorldWideWebPlugin(system)
        assert p.not_for_here() == "" and p.present() is True


def test_its_main_tab_before_the_tab_is_asked_and_after():
    app, web = platform(StandInFirewall(), LinuxStandIn())
    st = web.status()
    assert st["present"] and st["valid"] and st["summary"].startswith("no firewall serving yet")
    facts = dict(st["tables"][0]["rows"])
    assert facts["Firewalls attached that can serve it"] == "firewall-windows, firewall-linux"
    assert facts["Capture"] == "not started: the tab is not shown yet"
    page(app, "worldwideweb", "world")
    st = web.status()
    assert st["summary"].startswith("served by firewall-windows")
    assert dict(st["tables"][0]["rows"])["The firewall serving it"] == "firewall-windows"
    web.detach()


def test_its_tab_is_the_world_wide_web_tab_and_its_hooks_the_bases():
    app, web = platform(StandInFirewall())
    face = app.plugins()["worldwideweb"]
    assert {"world", "world_geoip_get", "world_show", "world_layer", "places"} <= set(face["hooks"])
    assert [t.id for t in web.TABS] == ["world"]
    assert page(app, "worldwideweb", "world")["title"] == "World Wide Web"
    web.detach()


def test_the_command_line_says_its_status_and_places_nothing_without_a_file(capsys):
    assert cli.main(["status"]) == 0
    out = capsys.readouterr().out
    assert out.startswith("no firewall serving yet") and "Capture: not started" in out
    assert cli.main(["places", "81.2.69.142"]) == 1
    assert "no GeoIP file is installed" in capsys.readouterr().err
    assert cli.main([]) == 2 and cli.main(["--help"]) == 0 and cli.main(["capture"]) == 2

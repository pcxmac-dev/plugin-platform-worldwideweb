"""What the plugin needs of a machine (0.3.1: NEEDS, the needs plan's rows, liminal-libs 1.103.0): the two rows the
firewalls left to it with the World Wide Web tab (firewall-windows 0.11.2), each a part: the internet, for the GeoIP
files' download and home's place (this network's public address, asked of the name servers PUBLIC_DNS names); Npcap on
Windows alone, for the capture. Its base's NEEDS is read through getattr alone (by ast here: a plain WorldWideWeb.NEEDS
would fail to load, the library's base declaring none). Judged against the library's recorded machines; nothing of this
machine is read."""
from __future__ import annotations

import ast
import copy
import inspect

import pytest

import plugin_platform_worldwideweb as module
from plugin_platform_worldwideweb import WorldWideWebPlugin, apis as cards, windows

needs = pytest.importorskip("liminal_libs.needs", reason="the library has no needs module yet (1.103.0)")
machines = pytest.importorskip("liminal_libs.needs_machines")


def test_the_bases_needs_are_read_through_getattr_alone():
    tree = ast.parse(inspect.getsource(module))
    assert [n for n in ast.walk(tree) if isinstance(n, ast.Attribute) and n.attr == "NEEDS"] == []
    read = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "getattr"
            and len(n.args) == 3 and isinstance(n.args[1], ast.Constant) and n.args[1].value == "NEEDS"]
    assert len(read) == 1 and read[0].args[0].id == "WorldWideWeb"
    assert isinstance(read[0].args[2], ast.Tuple) and not read[0].args[2].elts
    assert not [n for n in ast.walk(tree) if isinstance(n, ast.AnnAssign) and getattr(n.target, "id", "") == "NEEDS"]


def test_its_rows_the_internet_and_npcap_on_windows_each_a_part():
    rows = WorldWideWebPlugin.NEEDS
    assert [(r[0], r[1], r[2]) for r in rows] == [("internet", "yes", "part"), ("windows:tool", "npcap", "part")]
    assert all(len(r) == 4 and all(isinstance(x, str) and x for x in r) for r in rows)
    words = {r[0]: r[3] for r in rows}
    assert "GeoIP" in words["internet"] and "home" in words["internet"]
    assert "capture" in words["windows:tool"] and "Npcap" in words["windows:tool"]


def test_its_words_name_what_its_cards_say_it_reaches():
    """The internet row's two uses are on its cards: the GeoIP file's download (DB-IP's card) and the name servers asked
    for this network's address (PUBLIC_DNS: OpenDNS's and Google's, each its own card); Npcap's row is the capture card
    Windows is given (for_system), and Linux's capture card is libpcap's, which no row names."""
    words = {r[0]: r[3] for r in WorldWideWebPlugin.NEEDS}
    on_windows = cards.for_system("win32")
    assert on_windows["capture"] is windows.NPCAP and "wpcap.dll" in windows.NPCAP.base
    assert "wpcap.dll" in words["windows:tool"]
    assert on_windows["geoip"] is windows.DBIP and windows.DBIP in on_windows["apis"]
    assert {whose for *_, whose in cards.PUBLIC_DNS} == {"OpenDNS", "Google"}
    assert "OpenDNS" in words["internet"] and "Google" in words["internet"]
    assert all(any(c is a for a in on_windows["apis"]) for c in (windows.OPENDNS, windows.GOOGLE))
    assert cards.for_system("linux")["capture"] is not windows.NPCAP


def test_the_librarys_own_check_of_them():
    assert needs.says(WorldWideWebPlugin) and needs.problems(WorldWideWebPlugin) == []
    assert needs.problems(module.MACHINE) == []


def _judged(raw, **over):
    from liminal_libs import facts

    raw = copy.deepcopy(raw)
    raw.update(over)
    a = needs.judge(needs.declared(WorldWideWebPlugin), facts.parse_windows(raw))
    return a, {r["attribute"]: r["state"] for r in a["rows"]}


def test_judged_met_or_unknown_on_every_recorded_machine_and_never_hidden():
    """Parts alone: no machine's facts take it out of the list. On a Linux the Npcap row is not that system's (na)."""
    rows = needs.declared(WorldWideWebPlugin)
    for name in machines.WINDOWS:
        a = needs.judge(rows, machines.facts_of(name))
        assert a["met"] is True and a["sort"] == "", name
    for name in machines.LINUX:
        a = needs.judge(rows, machines.facts_of(name))
        assert a["met"] is True and a["sort"] == "", name
        assert {r["attribute"]: r["state"] for r in a["rows"]}["windows:tool"] == "na", name


def test_its_parts_each_said_alone_the_plugin_staying():
    pc = machines.WINDOWS["this-pc"][1]
    a, states = _judged(pc, tools={"npcap": True})
    assert a["met"] is True and states == {"internet": "met", "windows:tool": "met"}
    a, states = _judged(pc, tools={"npcap": False})
    assert a["met"] is True and a["sort"] == ""  # its part alone: the tab draws the hosts a firewall recorded
    assert states == {"internet": "met", "windows:tool": "unmet"}
    offline = {"nlm": 0x1, "probing": True, "proxy": "", "sunk": "", "why": ""}  # NCSI: no internet
    a, states = _judged(pc, tools={"npcap": True}, internet=offline,
                        readings=[[1763419200.0, "no"], [1763419230.0, "no"]])  # two readings 30 s apart
    assert a["met"] is True and a["sort"] == ""  # the GeoIP file kept and a place set still place everything
    assert states == {"internet": "unmet", "windows:tool": "met"}
    said = {r["attribute"]: r for r in a["rows"]}["internet"]
    assert said["strength"] == "part" and "GeoIP" in said["words"]

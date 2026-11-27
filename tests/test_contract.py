"""The plugin conforms to the class contract (plugin API 2.2): liminal_libs.sources.conformance, read from the plugin
alone (nothing runs). Drawn under the platform's OS plugins beside the firewalls, its icon the library's globe; what it
says of the interface it shares sound (internal.problems): what it asks of a firewall, the one service it offers; its
version as pyproject says it."""
from __future__ import annotations

import re
import tomllib
from pathlib import Path

import plugin_platform_worldwideweb as module
from liminal_libs import internal
from liminal_libs.machines.worldweb import WorldWideWeb
from liminal_libs.sources import conformance
from liminal_libs.sources.conformance import assert_module_conforms
from liminal_libs.ui import STATIC

HERE = Path(__file__).resolve().parent.parent
PYPROJECT = tomllib.loads((HERE / "pyproject.toml").read_text(encoding="utf-8"))


def test_it_conforms_to_the_class_contract():
    found = assert_module_conforms(module)
    assert [p.name for p in found] == ["worldwideweb"] and all(p.api == "2.2" and not p.is_record for p in found)
    assert {p.SYSTEM for p in found} == {"platform"} and {p.KIND for p in found} == {"machine"}
    assert all(p.apis and p.interface()["apis"] == [a.name for a in p.apis] for p in found)
    p = module.MACHINE
    assert isinstance(p, WorldWideWeb) and p.title == "World Wide Web" and len(p.about) <= 120



def test_every_hook_it_answers_says_who_may_ask_it_closed_by_default():
    """0.3.0 (liminal-libs 1.108.0, on 1.107.0's closed default): every hook it answers is declared for its audience,
    so conformance warns of nothing, on both systems: its reads anyone's, every change and download its page's alone
    (a region added round a place and a data set removed among them, the second now also editing the regions)."""
    for system in ("win32", "linux"):
        p = module.WorldWideWebPlugin(system)
        assert conformance.warnings(p) == [], system
        audiences = {hook: a["audience"] for hook, a in internal.audiences(p).items()}
        assert all(internal.audiences(p)[h]["declared"] for h in audiences)
        assert {h for h, a in audiences.items() if a == "read"} == {"places", "present", "status", "world",
                                                                     "world_layer", "world_sky"}
        assert audiences["world_region"] == audiences["world_layer_remove"] == audiences["world_layer_get"] == "page"
        assert "plugin" not in audiences.values()


def test_it_is_drawn_under_the_os_plugins_beside_the_firewalls_with_the_globe():
    p = module.MACHINE
    assert (p.SECTION, p.ICON, p.order) == ("os", "globe", 712)
    drawn = set(re.findall(r"^\s*([a-z]+):\s*'", (STATIC / "icons.js").read_text(encoding="utf-8"), re.M))
    assert "globe" in drawn


def test_what_it_shares_is_sound_its_tab_its_asks_and_its_service():
    p = module.MACHINE
    assert internal.problems(p) == []
    assert [t.id for t in p.TABS] == ["world"]
    assert set(internal.declared(p, "SERVICE_HOOKS")) == {"places"}
    assert {row[1] for row in p.ASKS} == {"netstat_seen", "hosts_found", "hosts_routes", "hosts_keep_route",
                                          "hosts_keep_places", "hosts_clear_places", "capture_unseen",
                                          "rules_covering"}
    assert all(row[0] == "" for row in p.ASKS)  # whichever firewall offers it: it imports none


def test_its_version_is_pyprojects_and_its_floor_the_library_with_the_base():
    assert module.__version__ == PYPROJECT["project"]["version"] == module.MACHINE.version == "0.3.0"
    assert PYPROJECT["project"]["dependencies"] == ["liminal-libs[geo]>=1.108.0"]  # 1.108.0: the street maps
    assert PYPROJECT["project"]["entry-points"]["liminal.providers"] == {"worldwideweb": "plugin_platform_worldwideweb"}


def test_it_imports_no_other_plugin():
    for path in (HERE / "src" / "plugin_platform_worldwideweb").glob("*.py"):
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"^\s*(from|import)\s+plugin_platform_(?!worldwideweb)", text, re.M), path.name

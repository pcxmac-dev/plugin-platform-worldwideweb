"""python -m plugin_platform_worldwideweb status | places ADDRESS ...

From a terminal, with no platform: `status`, the plugin's Main tab in words (no firewall is attached here, so none
serves it); `places`, the GeoIP places of the addresses given, from the file on this machine (nothing is sent
anywhere, nothing downloaded). No capture is started from the command line: the tab's watching is the platform's."""
from __future__ import annotations

import json
import sys

from . import MACHINE

USAGE = "usage: python -m plugin_platform_worldwideweb status | places ADDRESS ..."


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help"):
        print(USAGE)
        return 0 if args else 2
    if args[0] == "status":
        st = MACHINE.status()
        print(st["summary"])
        for what, now in st["tables"][0]["rows"]:
            print(f"  {what}: {now}")
        return 0
    if args[0] == "places" and len(args) > 1:
        try:
            got = MACHINE.places(args[1:])
        finally:
            MACHINE.detach()
        if got["why"]:
            print(got["why"], file=sys.stderr)
            return 1
        print(json.dumps(got, indent=2, ensure_ascii=False))
        return 0
    print(USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

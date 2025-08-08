#!/usr/bin/env python3

# Copyright © 2025, Meheret Tesfaye Batu <meherett.batu@gmail.com>
# Distributed under the MIT software license, see the accompanying
# file COPYING or https://opensource.org/license/mit

# nuitka-project: --onefile
# nuitka-project: --standalone
# nuitka-project: --follow-imports
# nuitka-project: --output-dir=build
# nuitka-project: --include-package=hdwallet
# nuitka-project: --include-package-data=hdwallet
# nuitka-project: --include-data-dir=hdwallet/mnemonics=hdwallet/mnemonics
# nuitka-project: --windows-console-mode=force

from hdwallet.cli.__main__ import cli_main

if __name__ == "__main__":
    cli_main()

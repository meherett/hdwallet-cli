# HDWallet - Command Line Interface

A standalone command-line tool for the [Python-HDWallet](https://github.com/hdwallet-io/python-hdwallet) library, compiled into a single binary using [Nuitka](https://nuitka.net).
It provides secure, user-friendly tools for managing Hierarchical Deterministic (HD) wallets, including key generation, wallet inspection, and data export.

![HDWallet-CLI](https://raw.githubusercontent.com/hdwallet-io/python-hdwallet/refs/heads/master/docs/static/svg/hdwallet-cli.svg)

## Build

Compile with Nuitka to produce a self-contained executable

```aiignore
python -m nuitka cli.py
```

## License

Distributed under the [MIT](https://github.com/hdwallet-io/python-hdwallet/blob/master/LICENSE) license. See `LICENSE` for more information.

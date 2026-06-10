# REDCoin 🧪

**A blockchain built from scratch in Python — as a learning project.**

This is not a cryptocurrency you should use. It's the project I built to understand how one works: blocks, hashing, chaining, proof of work — implemented by hand, with no libraries doing the thinking for me.

It stays public because reading Bitcoin's source teaches you less than building a bad version of it yourself.

## Run it

```bash
python3 REDCoin.py
```

## What it demonstrates

- How blocks are structured and linked by hash
- Why changing one historical transaction breaks every block after it
- What "mining" actually computes, and why difficulty matters
- Why decentralized consensus is the hard part (this has none — that's the lesson)

## What it deliberately lacks

No networking, no consensus, no wallets, no signatures, no mempool. Each missing piece is a question this project taught me to ask. For the real answers, see [Bitcoin](https://github.com/bitcoin/bitcoin).

## Where this led

Understanding the base layer is why my real projects build on Bitcoin instead of reinventing it: [Disrupt](https://github.com/ericscalibur/Disrupt) (Lightning payroll), [Merit](https://github.com/ericscalibur/Merit) (sats for merged PRs), and [Legacy](https://github.com/ericscalibur/Legacy_Encryption) (seed phrase inheritance).

## License

MIT — learn from it freely.

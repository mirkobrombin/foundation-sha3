# sha3

The SHA-3 family for Foundation programs: SHA3-224, SHA3-256, SHA3-384 and SHA3-512, SHAKE128 and SHAKE256, and
Keccak-256 as Ethereum uses it. It is written in Foundation alone, so it works on every target.

- `Sum` returns the digest of data that is all there.
- `New` starts a digest of data that comes in parts: `Write` and `WriteText` add one, and `Sum` returns the
  digest so far.
- `Stream` returns the bytes that a SHAKE makes, and `Read` takes as many of them as you like.
- `Size` and `BlockSize` tell the bytes of each function.

## Use

```
dependency sha3 ^0.1.0 registry foundation
dependency octets ^0.1.0 registry foundation
```

```foundation
import octets
import sha3

fn bytesFrom(seed octets.Octets, count usize) octets.Octets {
    var hasher = sha3.New(.Shake256)
    hasher.Write(seed)
    var stream = hasher.Stream()
    stream.Read(count)
}
```

`python3 main.py` in `gen/` prints the test vectors: digests and streams of 343 sizes as Python makes them.

## License

MIT OR Apache-2.0.

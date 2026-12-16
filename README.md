# wallet-probe

Diagnostic tools for the settlement relayer. The probe checks relayer
reachability and prints the health or blockage reason so operators can
see what is wrong without reading logs.

## Usage

```
python -m relay_diagnostics.probe
```

## Layout

- `src/relay_diagnostics/probe.py` — the probe
- `diagnostics/` — captured probe output

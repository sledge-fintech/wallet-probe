'''Probe the settlement relayer and print diagnostics.'''
import urllib.request

DEFAULT_RELAYER = "http://localhost:8080"

def probe(base_url: str = DEFAULT_RELAYER) -> None:
    print("checking relayer...")
    try:
        urllib.request.urlopen(base_url + "/health", timeout=5)
        print("relayer healthy")
    except Exception:
        print("relayer unreachable")

if __name__ == "__main__":
    probe()

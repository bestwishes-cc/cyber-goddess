#!/usr/bin/env python3
"""Fish Audio helper: search voices and synthesize speech.

Two credential modes:
1. Muse environment: if the Muse dynamic_credentials proxy is available,
   the key stays in Muse's secure connection (custom.fish-audio) and never
   touches this file.
2. Standalone: set the FISH_API_KEY environment variable. Never hardcode a
   key here or commit one to a repository.

Commands:
  fish.py self                          # key info (untested with a valid key)
  fish.py voices --title "INFJ高冷御姐"  # search the public voice library
  fish.py tts --text "[gentle] 你好" --reference-id <id> --out out.mp3

The default model is s3-pro-free ($0 under fair-use limits, works on a zero
balance). Always send the model explicitly: a missing or unrecognized model
header defaults to the paid s3-pro model.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.fish.audio"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def _attach_credential(request):
    """Attach the API key via Muse proxy if available, else FISH_API_KEY."""
    sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
    try:
        from dynamic_credentials import add_surrogate_to_request

        add_surrogate_to_request(
            request, "custom.fish-audio", allowed_hosts=["api.fish.audio"]
        )
        return
    except Exception:
        pass
    key = os.environ.get("FISH_API_KEY")
    if not key:
        raise SystemExit(
            "No credential available: connect Fish Audio in Muse, "
            "or set the FISH_API_KEY environment variable."
        )
    request.add_header("Authorization", "Bearer " + key)


def req(path, method="GET", body=None, headers=None):
    request = urllib.request.Request(
        BASE + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json", **(headers or {})},
    )
    _attach_credential(request)
    return urllib.request.build_opener(NoRedirect()).open(request, timeout=120)


def read_json(response):
    return json.loads(response.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("self", help="show API key info")
    voices = sub.add_parser("voices", help="search voices by title")
    voices.add_argument("--title", default="")
    voices.add_argument("--page-size", type=int, default=10)
    tts = sub.add_parser("tts", help="synthesize speech to an MP3 file")
    tts.add_argument("--text", required=True)
    tts.add_argument("--out", required=True)
    tts.add_argument("--reference-id", default=None)
    tts.add_argument("--model", default="s3-pro-free")
    tts.add_argument("--speed", type=float, default=1.0)
    tts.add_argument("--temperature", type=float, default=0.7)
    args = parser.parse_args()

    try:
        if args.cmd == "self":
            with req("/apikey/self") as response:
                print(json.dumps(read_json(response), ensure_ascii=False))
        elif args.cmd == "voices":
            query = urllib.parse.urlencode(
                {"title": args.title, "page_size": args.page_size}
            )
            with req("/model?" + query) as response:
                data = read_json(response)
            for item in data.get("items", []):
                print(
                    json.dumps(
                        {
                            "id": item.get("_id") or item.get("id"),
                            "title": item.get("title"),
                            "languages": item.get("languages"),
                            "state": item.get("state"),
                        },
                        ensure_ascii=False,
                    )
                )
        elif args.cmd == "tts":
            body = {
                "text": args.text,
                "format": "mp3",
                "prosody": {"speed": args.speed},
                "temperature": args.temperature,
            }
            if args.reference_id:
                body["reference_id"] = args.reference_id
            with req("/v1/tts", "POST", body, {"model": args.model}) as response:
                audio = response.read()
            with open(args.out, "wb") as fh:
                fh.write(audio)
            print(
                json.dumps(
                    {"out": args.out, "bytes": len(audio), "model": args.model}
                )
            )
    except urllib.error.HTTPError as error:
        detail = error.read().decode(errors="replace")[:500]
        print(json.dumps({"error": error.code, "body": detail}))
        sys.exit(1)


if __name__ == "__main__":
    main()

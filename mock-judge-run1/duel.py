#!/usr/bin/env python3
"""Mock-judge duel via KiosAPI glm-5.3-flash-free (upstream z-ai/glm-5.3-flash,
the real judge model). Posts TWO images + the judge criteria, returns the
raw JSON reply. Usage: duel.py <imageA> <imageB> <prompt-file> <out-json>
Credential handling identical to bin/kiosapi.py (surrogate, never the key).
"""
import base64
import json
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://kiosapi.com/v1"
CONNECTION = "custom.kiosapi"
ALLOWED_HOSTS = ["kiosapi.com"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def main():
    img_a, img_b, prompt_file, out = sys.argv[1:5]
    prompt = open(prompt_file).read()
    body = {
        "model": "glm-5.3-flash-free",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url",
                     "image_url": {"url": f"data:image/png;base64,{b64(img_a)}"}},
                    {"type": "image_url",
                     "image_url": {"url": f"data:image/png;base64,{b64(img_b)}"}},
                ],
            }
        ],
    }
    req = urllib.request.Request(BASE + "/chat/completions", data=json.dumps(body).encode(), method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    add_surrogate_to_request(req, CONNECTION, allowed_hosts=ALLOWED_HOSTS)
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=300) as resp:
        data = read_json_response(resp)
    with open(out, "w") as f:
        json.dump(data, f, indent=2)
    content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
    usage = data.get("usage", {})
    print("USAGE:", json.dumps(usage))
    print("CONTENT:")
    print(content)


if __name__ == "__main__":
    main()

"""Validate public crawler destinations and prepare pinned HTTP transport."""

import argparse
from ipaddress import ip_address, ip_network
import json
import os
import re
from pathlib import Path
from urllib.parse import parse_qsl, quote, unquote, urlencode, urlsplit, urlunsplit

PORT_BY_SCHEME = {"http": 80, "https": 443}

CREDENTIAL_QUERY_FIELDS = {
    "access_token", "api_key", "apikey", "auth", "authorization", "key", "password",
    "secret", "signature", "sig", "token", "x-amz-credential", "x-amz-security-token",
    "x-amz-signature",
}


AUTH_FIELDS = {
    "accesstoken", "apikey", "auth", "authorization", "authorizationsessionid",
    "codechallenge", "credentials", "email", "emailhash", "invitationcode", "invitationtoken", "invitecode", "invitetoken", "memberid",
    "optout", "password", "recipient", "redirecturi", "refreshtoken", "resetkey",
    "resettoken", "sessionid", "subscriberid", "token", "unsubscribe", "verificationcode",
}
ACTION_SEGMENTS = {
    "authorize", "authenticate", "callback", "confirm-unsubscribe", "delete-account", "email-optout",
    "contact-sales", "invitation", "invite", "login", "logout", "opt-out", "optout", "password-reset", "register",
    "reset-password", "sign-in", "sign-up", "signin", "signup", "unsubscribe", "verify-email",
    "privacy-opt-out", "do-not-sell", "manage-subscriptions", "preference-center",
}
MARKETING_HOSTS = ("mkt4468.com", "rm02.net", "list-manage.com")
BLOGGER_ACTION_PATHS = {
    "/blogger.g", "/go/report-abuse", "/post-create.g", "/post-edit.g", "/template-edit.g",
}
BLOGGER_ACTION_PREFIXES = (
    "/blog/post/edit/", "/comment/delete/", "/comment/fullpage/", "/share-page/", "/share-post/",
)


def referral_restriction(url):
    try:
        parts = urlsplit(url)
    except ValueError:
        return "malformed referral"
    if parts.scheme not in PORT_BY_SCHEME or not parts.hostname:
        return None
    host = parts.hostname.lower().rstrip(".")
    if any(host == domain or host.endswith("." + domain) for domain in MARKETING_HOSTS):
        return "marketing referral service"
    if host.split(".")[0] in {"auth", "account", "accounts", "login", "workos"}:
        return "account or authentication service"
    if host == "api.workos.com":
        return "account or authentication service"
    pairs = parse_qsl(parts.query, keep_blank_values=True)
    if (
        (host == "chatgpt.com" and parts.path in {"", "/"})
        or (host == "claude.ai" and parts.path.rstrip("/") == "/new")
    ) and any(key.casefold() in {"q", "prompt"} and value for key, value in pairs):
        return "external chatbot prompt action"
    fragment_fields = parse_qsl(unquote(parts.fragment), keep_blank_values=True) if "=" in unquote(parts.fragment) else []
    fields = {re.sub(r"[^a-z0-9]", "", key.casefold()) for key, _ in pairs + fragment_fields}
    if fields & AUTH_FIELDS:
        return "account, authentication or individualized query parameters"
    if any(key.casefold().startswith("utm_") or key.casefold() in TRACKING_QUERY_FIELDS
           for key, _ in fragment_fields):
        return "individualized tracking fragment"
    path = unquote(parts.path).casefold().rstrip("/")
    if host in {"blogger.com", "www.blogger.com"} and (
        path in BLOGGER_ACTION_PATHS or (path + "/").startswith(BLOGGER_ACTION_PREFIXES)
    ):
        return "Blogger interactive action"
    segments = set(path.split("/"))
    account_actions = {segment.replace("_", "-") for segment in segments}
    if account_actions & ACTION_SEGMENTS and not segments & {"docs", "documentation", "guides", "reference"}:
        return "account or consent action"
    if host in {"help.github.com", "support.github.com"} and path == "/request/landing":
        return "account or support request action"
    if any(
        (key.casefold() == "action" and value.casefold() in {"edit", "delete", "submit", "register", "subscribe", "unsubscribe"})
        or (key.casefold() == "share" and value)
        for key, value in pairs
    ):
        return "interactive or sharing action"
    if parts.username is not None or parts.password is not None:
        return "URL credentials"
    return None


TRACKING_QUERY_FIELDS = {
    "trk", "gclid", "dclid", "fbclid", "msclkid", "mc_cid", "mc_eid", "mkt_tok",
}


def strip_tracking(url):
    parts = urlsplit(url)
    values = parse_qsl(parts.query, keep_blank_values=True)
    retained = [(name, value) for name, value in values
                if not name.casefold().startswith("utm_") and name.casefold() not in TRACKING_QUERY_FIELDS]
    if len(retained) == len(values):
        return url
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(retained), parts.fragment))


def redacted_redirect_host(url):
    try:
        parts = urlsplit(url)
        if parts.scheme not in PORT_BY_SCHEME or not parts.hostname:
            return ""
        host = parts.hostname.encode("idna").decode("ascii").rstrip(".").lower()
    except ValueError:
        return ""
    safe_label = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,30}[a-z0-9])?")
    if "." not in host or host.rsplit(".", 1)[-1].isnumeric():
        return ""
    return ".".join(label for label in host.split(".") if safe_label.fullmatch(label)
                    and not re.fullmatch(r"[a-f0-9]{16,}", label))


TRANSITION_NETWORKS = tuple(ip_network(network) for network in (
    "64:ff9b::/96", "64:ff9b:1::/48", "2001::/32", "2002::/16",
))


def public_address(value):
    address = ip_address(value)
    mapped = getattr(address, "ipv4_mapped", None)
    if mapped is not None:
        address = mapped
    if (not address.is_global or address.is_multicast or address.is_reserved
        or getattr(address, "is_site_local", False)
        or any(address in network for network in TRANSITION_NETWORKS)):
        raise ValueError(f"Nonpublic IP address: {value}")
    return address


def validate_url(url):
    if any(ord(character) <= 32 or ord(character) == 127 for character in url) or "\\" in url:
        raise ValueError("URL contains control characters or a backslash")
    try:
        parts = urlsplit(url)
        explicit_port = parts.port
    except ValueError:
        raise ValueError("Malformed HTTP destination") from None
    port = PORT_BY_SCHEME.get(parts.scheme)
    if port is None or not parts.hostname or explicit_port not in {None, port}:
        raise ValueError("Only HTTP and HTTPS on their standard ports are supported")
    if reason := referral_restriction(url):
        raise ValueError(f"Non-document URL: {reason}")
    if {key.casefold() for key, _ in parse_qsl(parts.query)} & CREDENTIAL_QUERY_FIELDS:
        raise ValueError("URL query contains possible credentials")
    host = parts.hostname.encode("idna").decode("ascii").rstrip(".").lower()
    if "." not in host or host.endswith((".localhost", ".local", ".internal", ".test", ".invalid", ".onion")):
        raise ValueError("URL is not for a public internet hostname")
    valid_label = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
    if len(host) > 253 or any(not valid_label.fullmatch(label) for label in host.split(".")):
        raise ValueError("URL hostname is not a valid DNS name")
    if host.rsplit(".", 1)[-1].isnumeric():
        raise ValueError("Literal IP addresses are outside the document crawl")
    normalized = strip_tracking(urlunsplit((parts.scheme, host, parts.path or "/", parts.query, "")))
    return host, port, normalized


def dns_pin(host, port, answers):
    addresses = []
    for answer in answers:
        if answer.get("Status") not in {0} or answer.get("TC"):
            raise ValueError("DNS resolution did not return a complete public response")
        for item in answer.get("Answer", []):
            if item.get("type") in {1, 28}:
                addresses.append(public_address(item["data"]))
    if not addresses:
        raise ValueError("DNS returned no public addresses")
    addresses = sorted(set(addresses), key=lambda address: (address.version, address))
    targets = [str(address) if address.version == 4 else f"[{address}]" for address in addresses]
    return f"{host}:{port}:{','.join(targets)}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?")
    parser.add_argument("--check-config", action="store_true")
    parser.add_argument("--answers", nargs=2)
    parser.add_argument("--redacted-host", action="store_true")
    args = parser.parse_args()
    try:
        if args.check_config:
            homes = [Path.home(), Path.home() / ".config", *(Path(os.environ[key]) for key in ("CURL_HOME", "XDG_CONFIG_HOME")
                     if os.environ.get(key))]
            if any((home / filename).is_file() for home in homes for filename in (".curlrc", "curlrc")):
                raise ValueError("User curl configuration prevents isolated transport")
            return
        if args.url is None:
            raise ValueError("URL required")
        if args.redacted_host:
            print(redacted_redirect_host(args.url))
            return
        host, port, url = validate_url(args.url)
        if args.answers:
            print(dns_pin(host, port, [json.loads(answer) for answer in args.answers]))
        else:
            print(json.dumps({"url": url, "host": host, "port": port, "label": quote(host, safe="")}))
    except ValueError as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()

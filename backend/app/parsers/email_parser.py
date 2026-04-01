import json
import re
from email import policy
from email.parser import BytesParser
from urllib.parse import urlparse

from langdetect import detect, LangDetectException


URL_REGEX = r"https?://[^\s<>\"]+|www\.[^\s<>\"]+"
IP_REGEX = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"


def safe_detect_language(text: str) -> str:
    if not text or len(text.strip()) < 10:
        return "unknown"
    try:
        return detect(text)
    except LangDetectException:
        return "unknown"


def extract_domains(urls: list[str]) -> list[str]:
    domains = []
    for url in urls:
        candidate = url if url.startswith(("http://", "https://")) else f"http://{url}"
        try:
            domain = urlparse(candidate).netloc.lower()
            if domain:
                domains.append(domain)
        except Exception:
            continue
    return list(sorted(set(domains)))


def extract_text_and_html(message):
    body_text_parts = []
    body_html_parts = []

    if message.is_multipart():
        for part in message.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition", ""))

            if "attachment" in content_disposition.lower():
                continue

            try:
                payload = part.get_payload(decode=True)
                if payload is None:
                    continue
                charset = part.get_content_charset() or "utf-8"
                decoded = payload.decode(charset, errors="replace")
            except Exception:
                continue

            if content_type == "text/plain":
                body_text_parts.append(decoded)
            elif content_type == "text/html":
                body_html_parts.append(decoded)
    else:
        try:
            payload = message.get_payload(decode=True)
            charset = message.get_content_charset() or "utf-8"
            decoded = payload.decode(charset, errors="replace")
            if message.get_content_type() == "text/html":
                body_html_parts.append(decoded)
            else:
                body_text_parts.append(decoded)
        except Exception:
            pass

    return "\n".join(body_text_parts).strip(), "\n".join(body_html_parts).strip()


def extract_attachment_metadata(message):
    attachments = []

    for part in message.walk():
        content_disposition = str(part.get("Content-Disposition", ""))
        if "attachment" not in content_disposition.lower():
            continue

        filename = part.get_filename()
        content_type = part.get_content_type()
        size = None

        try:
            payload = part.get_payload(decode=True)
            if payload is not None:
                size = len(payload)
        except Exception:
            pass

        attachments.append({
            "filename": filename,
            "content_type": content_type,
            "size": size
        })

    return attachments


def extract_headers(message):
    interesting_headers = {
        "from": message.get("from", ""),
        "to": message.get("to", ""),
        "reply-to": message.get("reply-to", ""),
        "return-path": message.get("return-path", ""),
        "subject": message.get("subject", ""),
        "date": message.get("date", ""),
        "message-id": message.get("message-id", ""),
        "received-spf": message.get("received-spf", ""),
        "authentication-results": message.get("authentication-results", ""),
    }

    received_headers = message.get_all("received", [])
    interesting_headers["received"] = received_headers

    return interesting_headers


def parse_email_file(file_path: str) -> dict:
    with open(file_path, "rb") as f:
        message = BytesParser(policy=policy.default).parse(f)

    subject = message.get("subject", "")
    sender = message.get("from", "")
    recipient = message.get("to", "")

    body_text, body_html = extract_text_and_html(message)

    searchable_content = "\n".join([body_text, body_html])
    urls = re.findall(URL_REGEX, searchable_content)
    ip_addresses = re.findall(IP_REGEX, searchable_content)

    domains = extract_domains(urls)
    headers = extract_headers(message)
    attachments = extract_attachment_metadata(message)
    detected_language = safe_detect_language(body_text or body_html)

    return {
        "subject": subject,
        "sender": sender,
        "recipient": recipient,
        "body_text": body_text,
        "body_html": body_html,
        "urls": urls,
        "domains": domains,
        "ip_addresses": list(sorted(set(ip_addresses))),
        "headers": headers,
        "attachments": attachments,
        "detected_language": detected_language,
    }

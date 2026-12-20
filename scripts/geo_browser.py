#!/usr/bin/env python3
"""Best-effort browser fallback for geolocation pivots.

Modes:
  lens        upload an image to Google Lens and read the results page
  yandex      upload an image to Yandex Images and read the results page
  streetview  open Google Maps Street View at a coordinate and screenshot it

This script is intentionally separate from the MCP server environment because
Playwright is installed in the system Python, not in the server venv. It prints
one JSON object on the last stdout line. It never claims success when the
provider shows a captcha or no coverage.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
import urllib.parse
from pathlib import Path


async def _run(args: argparse.Namespace) -> dict:
    from playwright.async_api import async_playwright

    profile = Path(args.profile).expanduser()
    profile.mkdir(parents=True, exist_ok=True)
    screenshot = Path(args.out).expanduser()
    screenshot.parent.mkdir(parents=True, exist_ok=True)
    result: dict = {
        "ok": False,
        "mode": args.mode,
        "captcha": False,
        "url": "",
        "text": "",
        "screenshot": str(screenshot),
    }
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            str(profile),
            headless=bool(args.headless),
            executable_path="/usr/bin/chromium",
            viewport={"width": 1400, "height": 1000},
            locale="en-US",
            args=[
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-blink-features=AutomationControlled",
            ],
        )
        page = context.pages[0] if context.pages else await context.new_page()
        page.set_default_timeout(45_000)
        try:
            if args.mode == "streetview":
                url = (
                    "https://www.google.com/maps/@?api=1&map_action=pano"
                    f"&viewpoint={args.lat:.7f},{args.lon:.7f}"
                    f"&heading={int(args.heading) % 360}&pitch=0&fov=80"
                )
                await page.goto(url, wait_until="domcontentloaded", timeout=60_000)
                await page.wait_for_timeout(9000)
                result["url"] = page.url
                text = await page.inner_text("body")
                result["text"] = text[:6000]
                lowered = text.lower()
                result["captcha"] = "/sorry/" in page.url or "unusual traffic" in lowered
                has_pano = "!1s" in page.url and "!2e" in page.url
                result["has_pano"] = has_pano
                result["no_imagery"] = not has_pano
                result["ok"] = bool(has_pano and not result["captcha"])
            else:
                engine = "lens" if args.mode == "lens" else "yandex"
                if engine == "lens":
                    # Use the browser context's request client so the upload
                    # cookies and the results page share one session.
                    raw = Path(args.image).expanduser().read_bytes()
                    upload = await context.request.post(
                        "https://www.google.com/searchbyimage/upload",
                        multipart={
                            "encoded_image": {
                                "name": "image.jpg",
                                "mimeType": "image/jpeg",
                                "buffer": raw,
                            },
                            "image_content": "",
                        },
                        max_redirects=0,
                        timeout=60_000,
                    )
                    location = upload.headers.get("location", "")
                    result["upload_status"] = upload.status
                    if location:
                        url = location + ("&hl=en" if "?" in location else "?hl=en")
                        await page.goto(url, wait_until="domcontentloaded", timeout=60_000)
                        await page.wait_for_timeout(15_000)
                        result["url"] = page.url
                        text = await page.inner_text("body")
                        result["text"] = text[:15_000]
                        lowered = text.lower()
                        result["captcha"] = "/sorry/" in page.url or "unusual traffic" in lowered
                        links = []
                        for anchor in await page.query_selector_all("a"):
                            try:
                                label = (await anchor.inner_text()).strip().replace("\n", " ")
                                href = await anchor.get_attribute("href")
                                if href and ("/url?q=" in href or "google.com/url?q=" in href):
                                    query = urllib.parse.parse_qs(urllib.parse.urlparse(href).query)
                                    href = urllib.parse.unquote((query.get("q") or [""])[0])
                                if label and href and href.startswith("http") and "google.com" not in href:
                                    links.append({"title": label[:160], "url": href[:500]})
                            except Exception:  # noqa: BLE001
                                continue
                        result["links"] = links[:30]
                        result["has_visual_results"] = bool(
                            links
                            or any(
                                marker in lowered
                                for marker in (
                                    "visual matches",
                                    "exact matches",
                                    "search results",
                                    "what stands out in the scene",
                                )
                            )
                        )
                        result["ok"] = bool(not result["captcha"] and result["has_visual_results"])
                    else:
                        result["error"] = "Google Lens upload returned no redirect location"
                else:
                    await page.goto("https://yandex.com/images/", wait_until="domcontentloaded", timeout=60_000)
                    await page.wait_for_timeout(2500)
                    inputs = await page.query_selector_all("input[type=file]")
                    if not inputs:
                        result["error"] = "no file input on the provider page"
                    else:
                        await inputs[0].set_input_files(str(Path(args.image).expanduser()))
                        await page.wait_for_timeout(12000)
                        result["url"] = page.url
                        text = await page.inner_text("body")
                        result["text"] = text[:10_000]
                        lowered = text.lower()
                        result["captcha"] = "/sorry/" in page.url or "unusual traffic" in lowered
                        result["has_visual_results"] = "similar" in lowered or "looks like" in lowered
                        result["ok"] = bool(not result["captcha"] and result["has_visual_results"])
            await page.screenshot(path=str(screenshot), full_page=False)
        finally:
            await context.close()
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["lens", "yandex", "streetview"], required=True)
    parser.add_argument("--image", default="")
    parser.add_argument("--lat", type=float, default=0.0)
    parser.add_argument("--lon", type=float, default=0.0)
    parser.add_argument("--heading", type=int, default=0)
    parser.add_argument("--out", default="/tmp/geo-browser.png")
    parser.add_argument(
        "--profile",
        default=str(Path.home() / ".cache" / "ctf-hunter-mcp" / "browser-profile"),
    )
    parser.add_argument("--headless", action="store_true")
    args = parser.parse_args()
    if args.mode in {"lens", "yandex"} and not args.image:
        print(json.dumps({"ok": False, "error": "--image is required for this mode"}))
        return 2
    try:
        result = asyncio.run(_run(args))
    except Exception as exc:  # noqa: BLE001
        result = {"ok": False, "mode": args.mode, "error": f"{type(exc).__name__}: {exc}"}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Build hakuba/index.html and okumino/index.html from template.html + areas.json.

Camera entries in areas.json use a short form that is expanded here:
  "rp": N        -> Nagano Omachi construction office camera N (HTTP-only origin,
                    served through the weserv HTTPS image proxy)
  "mlit": "ID"   -> MLIT Gifu national highway office camera image ID
  "gifu": "NNNN" -> Gifu prefecture road camera douro_050_NNNN (Gujo area)
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
OMACHI_IMG = "http://www.avis.ne.jp/~chouken/oomachi/rp{:03d}b.jpg"
OMACHI_PAGE = "https://www.avis.ne.jp/cgi-usr/chouken_prinfo.cgi?id={}&cntflg=1"
MLIT_GIFU_IMG = "https://www.cbr.mlit.go.jp/gifu/cctv/cameraimage/{}.jpg"
MLIT_GIFU_PAGE = "https://www.cbr.mlit.go.jp/gifu/traffic/livecamera.html#{}"
GIFU_PREF_IMG = "https://douro.pref.gifu.lg.jp/img/camera/douro_050_{}.jpg"
GIFU_PREF_PAGE = "https://douro.pref.gifu.lg.jp/"


def expand_cam(cam):
    cam = dict(cam)
    if "rp" in cam:
        n = cam.pop("rp")
        cam["img"] = OMACHI_IMG.format(n)
        cam["proxy"] = True
        cam.setdefault("sourceUrl", OMACHI_PAGE.format(n))
    elif "mlit" in cam:
        cam["img"] = MLIT_GIFU_IMG.format(cam.pop("mlit"))
        cam.setdefault("sourceUrl", MLIT_GIFU_PAGE.format(cam.pop("anchor", "")))
    elif "gifu" in cam:
        cam["img"] = GIFU_PREF_IMG.format(cam.pop("gifu"))
        cam.setdefault("sourceUrl", GIFU_PREF_PAGE)
    if "img" not in cam or "sourceUrl" not in cam:
        sys.exit(f"camera without image or source: {cam}")
    return cam


def li(label, name, url):
    return (f'        <li>{html.escape(label)}：<a href="{html.escape(url)}" '
            f'target="_blank" rel="noopener">{html.escape(name)}</a></li>')


def build(key, area, template, base_url):
    tabs = []
    for t in area["tabs"]:
        t = dict(t)
        if "groups" in t:
            t["groups"] = [dict(g, cams=[expand_cam(c) for c in g["cams"]]) for g in t["groups"]]
        tabs.append(t)
    config = json.dumps({"tabs": tabs}, ensure_ascii=False, indent=2)
    config = config.replace("</", "<\\/")  # never close the <script> early

    notes = "\n".join(f"        <li>{html.escape(n)}</li>" for n in area.get("footerNotes", []))
    sources = "\n".join(li(*s) for s in area["footerSources"])
    other = ""
    if area.get("otherArea"):
        name, href = area["otherArea"]
        other = (f'      <p class="other-area">ほかのエリア：<a href="{html.escape(href)}">'
                 f'{html.escape(name)}</a></p>')
    canonical = ""
    if base_url:
        canonical = f'<link rel="canonical" href="{html.escape(base_url.rstrip("/") + "/" + key + "/")}" />'

    out = template
    for k, v in {
        "{{PAGE_TITLE}}": html.escape(area["pageTitle"]),
        "{{DESCRIPTION}}": html.escape(area["description"]),
        "{{SITE_NAME}}": html.escape(area["siteName"]),
        "{{LEAD}}": html.escape(area["lead"]),
        "{{CANONICAL}}": canonical,
        "{{FOOTER_NOTES}}": notes,
        "{{FOOTER_SOURCES}}": sources,
        "{{OTHER_AREA}}": other,
        "{{CONFIG_JSON}}": config,
    }.items():
        out = out.replace(k, v)
    if "{{" in out:
        sys.exit(f"{key}: unreplaced placeholder left in output")
    dest = ROOT / key / "index.html"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    print(f"wrote {dest.relative_to(ROOT)}")


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else ""
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    areas = json.loads((ROOT / "areas.json").read_text(encoding="utf-8"))
    for key, area in areas.items():
        build(key, area, template, base_url)


if __name__ == "__main__":
    main()

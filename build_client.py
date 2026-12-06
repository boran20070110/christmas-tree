#!/usr/bin/env python3
"""Build a per-client Christmas Tree gift page.

Usage:
    python3 build_client.py --photos a.jpg b.png --name "小丽" --slug christmas-tree-xiaoli --out /tmp/out.html

- Bakes the client's photos into the page (data URLs) so the recipient sees
  them on load, no upload needed.
- Hides the Upload button so the gift link is view-only (recipient cannot
  re-customize that link).
- Personalizes the page title / header with the recipient's name, so a
  resold link shows the wrong name.
- Publishes to deed.page is done separately (curl with the owner token).
"""
import argparse
import base64
import os
import sys

BASE = "/tmp/christmas-tree/index.html"


def build(photos, name, out_path, captions=None):
    src = open(BASE, encoding="utf-8").read()

    # 1. Bake client photos as data URLs.
    entries = []
    for idx, p in enumerate(photos):
        ext = os.path.splitext(p)[1].lower().lstrip(".")
        mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png",
                "webp": "image/webp", "gif": "image/gif"}.get(ext, "image/jpeg")
        b64 = base64.b64encode(open(p, "rb").read()).decode()
        if captions and idx < len(captions):
            cap = captions[idx]
        else:
            cap = os.path.splitext(os.path.basename(p))[0][:22]
        entries.append(
            "        { src: 'data:%s;base64,%s', caption: '%s' }"
            % (mime, b64, cap)
        )
    client_block = """      // 客户定制照片：每单填入客户照片（data URL）；为空时用默认示例
      const clientPhotos = [
""" + ",\n".join(entries) + """
      ];

      function initDefaultPhotos() {
        if (clientPhotos.length) {
          let loaded = 0;
          clientPhotos.forEach((p) => {
            const img = new Image();
            img.onload = () => {
              const tex = createImagePolaroidTexture(img, p.caption || 'MY MEMORY');
              addPhotoCard(tex);
              loaded++;
              if (loaded === clientPhotos.length) {
                layoutPhotos();
                photoCards.forEach((c) => {
                  c.group.position.copy(c.treePos);
                  c.group.rotation.copy(c.treeRot);
                });
              }
            };
            img.src = p.src;
          });
          return;
        }
        defaultMemories.forEach((mem) => {
          const tex = createProceduralPolaroidTexture(mem);
          addPhotoCard(tex);
        });
        layoutPhotos();
        photoCards.forEach((c) => {
          c.group.position.copy(c.treePos);
          c.group.rotation.copy(c.treeRot);
        });
      }
      initDefaultPhotos();"""

    old = """      function initDefaultPhotos() {
        defaultMemories.forEach((mem) => {
          const tex = createProceduralPolaroidTexture(mem);
          addPhotoCard(tex);
        });
        layoutPhotos();
        photoCards.forEach((c) => {
          c.group.position.copy(c.treePos);
          c.group.rotation.copy(c.treeRot);
        });
      }
      initDefaultPhotos();"""
    assert old in src, "initDefaultPhotos block not found"
    src = src.replace(old, client_block)

    # 2. Hide the Upload button (gift link is view-only).
    hide_css = "\n  <style>#btn-upload{display:none !important;}</style>\n</head>"
    assert "</head>" in src
    src = src.replace("</head>", hide_css, 1)

    # 3. Personalize: page <title> and header brand title.
    gift = "送给%s的圣诞树" % name if name else "圣诞树"
    src = src.replace("<title>Christmas Tree</title>",
                      "<title>%s</title>" % gift, 1)
    src = src.replace('<div class="brand-title">CHRISTMAS TREE</div>',
                      '<div class="brand-title">%s</div>' % gift, 1)

    open(out_path, "w", encoding="utf-8").write(src)
    print("built:", out_path, "bytes:", len(src.encode("utf-8")),
          "photos:", len(entries), "gift:", gift)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--photos", nargs="+", required=True)
    ap.add_argument("--name", default="")
    ap.add_argument("--captions", nargs="*", default=None,
                    help="one caption per photo, in order (e.g. five-character phrases)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    build(a.photos, a.name, a.out, captions=a.captions)

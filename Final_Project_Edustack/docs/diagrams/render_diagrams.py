import os
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont


def parse_style(style_str):
    result = {}
    for part in (style_str or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            result[k.strip()] = v.strip()
    return result


def load_font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def render_drawio_to_jpeg(drawio_path, jpg_path):
    tree = ET.parse(drawio_path)
    root = tree.getroot()
    model = root.find(".//mxGraphModel")
    width = int(model.attrib.get("pageWidth", "1600"))
    height = int(model.attrib.get("pageHeight", "900"))

    img = Image.new("RGB", (width, height), "#ffffff")
    draw = ImageDraw.Draw(img)

    title_font = load_font(22, bold=True)
    body_font = load_font(18, bold=False)
    edge_font = load_font(16, bold=True)

    nodes = {}
    edges = []

    for cell in root.findall(".//mxCell"):
        cid = cell.attrib.get("id")
        if cell.attrib.get("vertex") == "1":
            geo = cell.find("mxGeometry")
            if geo is None:
                continue
            x = int(float(geo.attrib.get("x", 0)))
            y = int(float(geo.attrib.get("y", 0)))
            w = int(float(geo.attrib.get("width", 100)))
            h = int(float(geo.attrib.get("height", 60)))
            style = parse_style(cell.attrib.get("style", ""))
            nodes[cid] = {
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "value": cell.attrib.get("value", ""),
                "fill": style.get("fillColor", "#f8fafc"),
                "stroke": style.get("strokeColor", "#334155"),
                "valign": style.get("verticalAlign", "middle"),
            }
        elif cell.attrib.get("edge") == "1":
            style = parse_style(cell.attrib.get("style", ""))
            edges.append({
                "source": cell.attrib.get("source"),
                "target": cell.attrib.get("target"),
                "value": cell.attrib.get("value", ""),
                "stroke": style.get("strokeColor", "#334155"),
            })

    for cid, n in nodes.items():
        x0, y0, x1, y1 = n["x"], n["y"], n["x"] + n["w"], n["y"] + n["h"]
        draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=n["fill"], outline=n["stroke"], width=3)

        lines = [line.strip() for line in n["value"].split("\n") if line.strip()]
        line_heights = []
        for idx, line in enumerate(lines):
            f = title_font if idx == 0 else body_font
            bbox = draw.textbbox((0, 0), line, font=f)
            line_heights.append((bbox[2] - bbox[0], bbox[3] - bbox[1], f, line))

        total_h = sum(item[1] + 8 for item in line_heights)
        if n["valign"] == "top":
            curr_y = y0 + 16
        else:
            curr_y = y0 + max(12, (n["h"] - total_h) // 2)

        for tw, th, f, line in line_heights:
            tx = x0 + max(12, (n["w"] - tw) // 2)
            draw.text((tx, curr_y), line, fill="#0f172a", font=f)
            curr_y += th + 8

    for e in edges:
        src = nodes.get(e["source"])
        dst = nodes.get(e["target"])
        if not src or not dst:
            continue

        sx = src["x"] + src["w"] // 2
        sy = src["y"] + src["h"] // 2
        dx = dst["x"] + dst["w"] // 2
        dy = dst["y"] + dst["h"] // 2

        if abs(dx - sx) >= abs(dy - sy):
            if dx > sx:
                p1 = (src["x"] + src["w"], sy)
                p2 = (dst["x"], dy)
                arrow = [(p2[0], p2[1]), (p2[0] - 14, p2[1] - 8), (p2[0] - 14, p2[1] + 8)]
            else:
                p1 = (src["x"], sy)
                p2 = (dst["x"] + dst["w"], dy)
                arrow = [(p2[0], p2[1]), (p2[0] + 14, p2[1] - 8), (p2[0] + 14, p2[1] + 8)]
        else:
            if dy > sy:
                p1 = (sx, src["y"] + src["h"])
                p2 = (dx, dst["y"])
                arrow = [(p2[0], p2[1]), (p2[0] - 8, p2[1] - 14), (p2[0] + 8, p2[1] - 14)]
            else:
                p1 = (sx, src["y"])
                p2 = (dx, dst["y"] + dst["h"])
                arrow = [(p2[0], p2[1]), (p2[0] - 8, p2[1] + 14), (p2[0] + 8, p2[1] + 14)]

        draw.line([p1, p2], fill=e["stroke"], width=4)
        draw.polygon(arrow, fill=e["stroke"])

        if e["value"]:
            mx = (p1[0] + p2[0]) // 2
            my = (p1[1] + p2[1]) // 2
            bbox = draw.textbbox((0, 0), e["value"], font=edge_font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            draw.rectangle([mx - tw // 2 - 6, my - th // 2 - 4, mx + tw // 2 + 6, my + th // 2 + 4], fill="#ffffff", outline=e["stroke"], width=1)
            draw.text((mx - tw // 2, my - th // 2), e["value"], fill=e["stroke"], font=edge_font)

    img.save(jpg_path, "JPEG", quality=95)


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    for name in ("system_architecture", "deployment_pipeline", "database_schema"):
        render_drawio_to_jpeg(
            os.path.join(base, f"{name}.drawio"),
            os.path.join(base, f"{name}.jpg"),
        )
        print(f"Rendered {name}.jpg")

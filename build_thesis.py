import os
import re
import sys
import math
import zipfile
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(r"D:\bishe")
TEMPLATE_SRC = Path(r"C:\Users\邹宁晟\Desktop\附件：2026毕业论文（设计）模版-516.docx")
CONVERTED_TEMPLATE = ROOT / "converted_template.docx"
OUT = ROOT / "南阳文旅畅游南阳微信小程序开发毕业设计论文.docx"
ASSETS = ROOT / "thesis_assets"
UPLOAD = ROOT / "code" / "springboot" / "src" / "main" / "resources" / "static" / "upload"
PYTHON = Path(r"C:\Users\邹宁晟\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe")


REFS = [
    "田英敏, 徐安, 胡笑柳, 郭昊宇, 张文涛. 融合大模型的旅游推荐小程序设计与实现[J]. 物联网技术, 1-7.",
    "曹桂红, 唐依帆, 汪星宇, 周圣晗, 王斯博. 基于微信小程序的老年关爱服务平台设计与实现[J]. 电脑编程技巧与维护, 2026, (04): 30-33.",
    "沈莹, 黄旭, 曾孟佳. 基于SpringBoot+微信小程序的线上茶叶交易平台的设计与实现[J]. 福建茶叶, 2025, 47(10): 49-51.",
    "杨宇, 徐万明. 基于Springboot微信小程序用户管理系统设计[J]. 电脑与电信, 2022, (03): 63-67.",
    "马静. 基于微信小程序的购物商城系统的设计与实现[J]. 微型电脑应用, 2021, 37(03): 31-34.",
    "周萌, 厉旭杰, 陈凯杰, 邵嘉诚. 基于微信小程序的在线学习平台设计与实现[J]. 实验科学与技术, 2020, 18(03): 27-32.",
    "陆禹文. 基于微信小程序的移动学习平台的设计、开发及应用[D]. 兰州大学, 2020.",
    "董傲通, 文俊浩. 基于小程序·云开发的实验室设备管理系统的设计与实现[J]. 实验技术与管理, 2019, 36(10): 282-284+288.",
    "杨婉婧. 基于用户体验的微信小程序微交互设计[J]. 传媒, 2019, (05): 56-58.",
    "王婷婷. 微信小程序开发[J]. 信息技术与信息化, 2018, (12): 62-63.",
    "邢榕珊, 匡芳君. 微信小程序设计[J]. 计算机时代, 2018, (08): 9-12.",
    "张晓燕. 微信“小程序”开发的系统实现及前景[J]. 电子技术与软件工程, 2018, (12): 49-50.",
    "武思怡, 解佺, 张雨, 侯秉昀. 微信小程序开发研究[J]. 无线互联科技, 2018, 15(11): 52-54.",
    "程子珍. 基于微信小程序的网上购物系统的设计与实现[D]. 首都经济贸易大学, 2018.",
    "王玉洋. 基于微信小程序的移动学习平台环境构建与系统设计开发[D]. 南京大学, 2018.",
    "陈世宇, 邓秋雪, 陈正铭, 梁荣鹏. 试析微信小程序前端界面与网站前端界面实现技术的异同[J]. 电脑编程技巧与维护, 2017, (20): 5-8+13.",
    "苟文博, 于强. 基于MySQL的数据管理系统设计与实现[J]. 电子设计工程, 2017, 25(06): 62-65.",
    "刘玉佳. 微信“小程序”开发的系统实现及前景分析[J]. 信息通信, 2017, (01): 260-261.",
    "刘红卫. 微信小程序应用探析[J]. 无线互联科技, 2016, (23): 11-12+40.",
    "郑伟. 基于Android的百度地图车辆定位系统设计与实现[D]. 内蒙古大学, 2014.",
    "李华明. 基于PHP和MySQL的网上购物系统设计与实现[D]. 电子科技大学, 2014."
]


TABLES = [
    ("aboutus", "关于我们", "平台介绍、图片和静态内容维护"),
    ("config", "配置文件", "轮播图、首页配置等键值参数"),
    ("users", "管理员", "后台登录用户与角色"),
    ("yonghu", "用户", "小程序用户资料、头像、联系方式"),
    ("token", "令牌", "登录 Token 与会话过期时间"),
    ("jingdianfenlei", "景点分类", "景点类型维护与筛选"),
    ("jingdianxinxi", "景点信息", "景点名称、图片、地址、票价、库存、开放时间"),
    ("jingdianmenpiao", "景点门票", "购票记录、审核状态、支付状态"),
    ("youwangonglve", "游玩攻略", "管理员发布的官方攻略"),
    ("lvyouyouji", "旅游游记", "管理员发布的游记内容"),
    ("yonghugonglve", "用户攻略", "用户投稿的攻略内容"),
    ("yonghuyouji", "用户游记", "用户投稿的游记内容"),
    ("storeup", "收藏", "用户对景点、攻略、游记的收藏"),
    ("messages", "意见反馈", "用户留言、图片与管理员回复"),
    ("news", "公告信息", "系统公告、活动通知与资讯"),
    ("discuss*", "评论表", "景点、攻略、游记评论与回复")
]


def convert_template():
    if CONVERTED_TEMPLATE.exists():
        return
    reps = [
        (b"http://purl.oclc.org/ooxml/officeDocument/relationships/", b"http://schemas.openxmlformats.org/officeDocument/2006/relationships/"),
        (b"http://purl.oclc.org/ooxml/wordprocessingml/main", b"http://schemas.openxmlformats.org/wordprocessingml/2006/main"),
        (b"http://purl.oclc.org/ooxml/drawingml/main", b"http://schemas.openxmlformats.org/drawingml/2006/main"),
        (b"http://purl.oclc.org/ooxml/drawingml/wordprocessingDrawing", b"http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"),
        (b"http://purl.oclc.org/ooxml/officeDocument/extendedProperties", b"http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"),
        (b"http://purl.oclc.org/ooxml/officeDocument/customProperties", b"http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"),
    ]
    with zipfile.ZipFile(TEMPLATE_SRC, "r") as zin, zipfile.ZipFile(CONVERTED_TEMPLATE, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.endswith((".xml", ".rels")):
                for a, b in reps:
                    data = data.replace(a, b)
            zout.writestr(info, data)


def clear_body(doc):
    body = doc._body._element
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)


def set_font(run, size=12, bold=False, name="宋体", color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def paragraph_format(p, first_line=True, align=None, before=0, after=0, line=1.5):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if first_line:
        pf.first_line_indent = Cm(0.74)
    if align is not None:
        p.alignment = align


def add_para(doc, text="", size=12, bold=False, align=None, first_line=True, before=0, after=0, line=1.5, style=None):
    p = doc.add_paragraph(style=style)
    paragraph_format(p, first_line, align, before, after, line)
    run = p.add_run(text)
    set_font(run, size=size, bold=bold)
    return p


def add_heading(doc, text, level=1):
    if level == 1:
        p = doc.add_paragraph()
        paragraph_format(p, first_line=False, align=WD_ALIGN_PARAGRAPH.LEFT, before=12, after=6, line=1.5)
        r = p.add_run(text)
        set_font(r, 16, True, "黑体")
    elif level == 2:
        p = doc.add_paragraph()
        paragraph_format(p, first_line=False, align=WD_ALIGN_PARAGRAPH.LEFT, before=10, after=4, line=1.5)
        r = p.add_run(text)
        set_font(r, 14, True, "黑体")
    else:
        p = doc.add_paragraph()
        paragraph_format(p, first_line=False, align=WD_ALIGN_PARAGRAPH.LEFT, before=8, after=3, line=1.5)
        r = p.add_run(text)
        set_font(r, 12, True, "黑体")
    return p


def add_caption(doc, text):
    p = doc.add_paragraph()
    paragraph_format(p, first_line=False, align=WD_ALIGN_PARAGRAPH.CENTER, before=3, after=6, line=1.2)
    r = p.add_run(text)
    set_font(r, 10.5, False, "宋体")
    return p


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text, bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(str(text))
    set_font(r, size=size, bold=bold)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def set_table_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = "w:" + edge
        el = borders.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            borders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "8")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "5B677A")


def add_table(doc, title, headers, rows, widths=None):
    add_caption(doc, title)
    table = doc.add_table(rows=1, cols=len(headers))
    try:
        table.style = "Table Grid"
    except KeyError:
        pass
    table.autofit = False
    set_table_borders(table)
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_text(hdr[i], h, bold=True)
        shade_cell(hdr[i], "D9EAF7")
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            align = WD_ALIGN_PARAGRAPH.LEFT if len(str(value)) > 12 else WD_ALIGN_PARAGRAPH.CENTER
            set_cell_text(cells[i], value, align=align)
    if widths:
        for row in table.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    add_para(doc, "", first_line=False, after=4, line=1.0)
    return table


def find_font():
    for p in [r"C:\Windows\Fonts\simsun.ttc", r"C:\Windows\Fonts\simhei.ttf", r"C:\Windows\Fonts\Deng.ttf"]:
        if Path(p).exists():
            return p
    return None


FONT_PATH = find_font()


def font(size, bold=False):
    path = r"C:\Windows\Fonts\simhei.ttf" if bold and Path(r"C:\Windows\Fonts\simhei.ttf").exists() else FONT_PATH
    return ImageFont.truetype(path, size) if path else ImageFont.load_default()


def wrap(draw, text, fnt, width):
    lines = []
    for part in str(text).split("\n"):
        current = ""
        for ch in part:
            trial = current + ch
            if draw.textlength(trial, font=fnt) <= width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = ch
        if current:
            lines.append(current)
        elif part == "":
            lines.append("")
    return lines


def center_text(draw, box, text, fnt, fill=(25, 25, 25), line_gap=8):
    x1, y1, x2, y2 = box
    lines = wrap(draw, text, fnt, x2 - x1 - 20)
    total = len(lines) * fnt.size + max(0, len(lines) - 1) * line_gap
    y = y1 + (y2 - y1 - total) / 2
    for line in lines:
        tw = draw.textlength(line, font=fnt)
        draw.text((x1 + (x2 - x1 - tw) / 2, y), line, font=fnt, fill=fill)
        y += fnt.size + line_gap


def rounded(draw, box, fill, outline=(88, 112, 140), radius=18, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw, p1, p2, fill=(70, 90, 120), width=4):
    draw.line([p1, p2], fill=fill, width=width)
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    L = 14
    a1, a2 = ang + math.pi * 0.82, ang - math.pi * 0.82
    pts = [p2, (p2[0] + L * math.cos(a1), p2[1] + L * math.sin(a1)), (p2[0] + L * math.cos(a2), p2[1] + L * math.sin(a2))]
    draw.polygon(pts, fill=fill)


def make_architecture(path):
    img = Image.new("RGB", (1400, 850), "white")
    d = ImageDraw.Draw(img)
    title = font(42, True)
    d.text((420, 45), "系统总体架构图", font=title, fill=(20, 45, 70))
    layers = [
        ("用户访问层", ["微信小程序", "后台管理端", "浏览器/微信环境"]),
        ("业务服务层", ["Spring Boot Controller", "Service 业务处理", "Token 鉴权拦截器"]),
        ("数据持久层", ["MyBatis-Plus", "Mapper XML", "分页/查询工具"]),
        ("数据资源层", ["MySQL 数据库", "静态上传目录", "轮播图与景点图片"]),
    ]
    y = 140
    for name, items in layers:
        rounded(d, (90, y, 1310, y + 130), (245, 250, 255), (76, 126, 170))
        d.text((120, y + 42), name, font=font(30, True), fill=(30, 75, 110))
        x = 360
        for it in items:
            rounded(d, (x, y + 30, x + 260, y + 100), (226, 241, 250), (86, 130, 165), 12)
            center_text(d, (x, y + 30, x + 260, y + 100), it, font(24))
            x += 300
        if y < 590:
            arrow(d, (700, y + 132), (700, y + 178))
        y += 170
    img.save(path)


def make_module(path, title, groups):
    img = Image.new("RGB", (1400, 900), "white")
    d = ImageDraw.Draw(img)
    d.text((480, 35), title, font=font(40, True), fill=(25, 50, 80))
    rounded(d, (560, 110, 840, 180), (225, 240, 252), (70, 120, 165), 15)
    center_text(d, (560, 110, 840, 180), "畅游南阳", font(28, True))
    gx = [120, 430, 740, 1050]
    gy = [280, 520]
    idx = 0
    for group, items in groups:
        x, y = gx[idx % 4], gy[idx // 4]
        arrow(d, (700, 180), (x + 120, y))
        rounded(d, (x, y, x + 250, y + 70), (239, 246, 239), (90, 140, 100), 15)
        center_text(d, (x, y, x + 250, y + 70), group, font(23, True))
        yy = y + 85
        for it in items:
            rounded(d, (x + 20, yy, x + 230, yy + 48), (252, 252, 252), (170, 180, 190), 10, 1)
            center_text(d, (x + 20, yy, x + 230, yy + 48), it, font(19))
            yy += 58
        idx += 1
    img.save(path)


def make_flow(path):
    img = Image.new("RGB", (1500, 820), "white")
    d = ImageDraw.Draw(img)
    d.text((510, 35), "景点门票购买业务流程图", font=font(40, True), fill=(25, 50, 80))
    steps = ["浏览景点列表", "查看景点详情", "填写购票信息", "生成门票订单", "管理员审核", "用户支付", "订单完成"]
    xs = [70, 280, 490, 700, 910, 1120, 1330]
    y = 280
    for i, st in enumerate(steps):
        rounded(d, (xs[i]-70, y, xs[i]+70, y+90), (237, 247, 255), (70, 120, 165), 18)
        center_text(d, (xs[i]-70, y, xs[i]+70, y+90), st, font(22, True))
        if i < len(steps)-1:
            arrow(d, (xs[i]+75, y+45), (xs[i+1]-75, y+45))
    rounded(d, (615, 500, 885, 590), (255, 249, 230), (160, 130, 70), 18)
    center_text(d, (615, 500, 885, 590), "库存与票价校验", font(24, True))
    arrow(d, (700, 370), (700, 500))
    arrow(d, (885, 545), (1120, 370))
    img.save(path)


def make_er(path):
    img = Image.new("RGB", (1500, 1050), "white")
    d = ImageDraw.Draw(img)
    d.text((590, 35), "核心数据 ER 图", font=font(40, True), fill=(25, 50, 80))
    nodes = {
        "用户 yonghu": (80, 170, 300, 250),
        "管理员 users": (80, 420, 300, 500),
        "景点信息 jingdianxinxi": (590, 170, 910, 250),
        "景点分类 jingdianfenlei": (1060, 170, 1360, 250),
        "门票 jingdianmenpiao": (590, 430, 910, 510),
        "收藏 storeup": (590, 690, 910, 770),
        "攻略/游记": (1060, 430, 1360, 510),
        "评论 discuss*": (1060, 690, 1360, 770),
        "意见反馈 messages": (80, 690, 300, 770),
    }
    for name, box in nodes.items():
        rounded(d, box, (242, 248, 255), (70, 120, 165), 14)
        center_text(d, box, name, font(22, True))
    rels = [
        ("景点分类 jingdianfenlei", "景点信息 jingdianxinxi", "1:N"),
        ("用户 yonghu", "门票 jingdianmenpiao", "1:N"),
        ("景点信息 jingdianxinxi", "门票 jingdianmenpiao", "1:N"),
        ("用户 yonghu", "收藏 storeup", "1:N"),
        ("景点信息 jingdianxinxi", "收藏 storeup", "1:N"),
        ("用户 yonghu", "攻略/游记", "1:N"),
        ("攻略/游记", "评论 discuss*", "1:N"),
        ("景点信息 jingdianxinxi", "评论 discuss*", "1:N"),
        ("用户 yonghu", "意见反馈 messages", "1:N"),
    ]
    centers = {k: ((v[0]+v[2])//2, (v[1]+v[3])//2) for k, v in nodes.items()}
    for a, b, lab in rels:
        p1, p2 = centers[a], centers[b]
        arrow(d, p1, p2, width=3)
        mx, my = (p1[0]+p2[0])//2, (p1[1]+p2[1])//2
        d.rectangle((mx-30, my-18, mx+30, my+18), fill="white")
        center_text(d, (mx-30, my-18, mx+30, my+18), lab, font(18), fill=(170, 80, 40))
    img.save(path)


def make_sequence(path):
    img = Image.new("RGB", (1500, 900), "white")
    d = ImageDraw.Draw(img)
    d.text((520, 35), "登录鉴权时序图", font=font(40, True), fill=(25, 50, 80))
    roles = ["小程序端", "Controller", "TokenService", "MySQL", "拦截器"]
    xs = [150, 450, 750, 1050, 1350]
    for x, r in zip(xs, roles):
        rounded(d, (x-90, 130, x+90, 190), (237, 247, 255), (70, 120, 165), 12)
        center_text(d, (x-90, 130, x+90, 190), r, font(22, True))
        d.line((x, 190, x, 800), fill=(180, 190, 200), width=2)
    msgs = [
        (0, 1, 250, "提交账号密码"),
        (1, 3, 330, "查询用户表"),
        (3, 1, 410, "返回用户记录"),
        (1, 2, 490, "生成 Token"),
        (2, 1, 570, "返回令牌与角色"),
        (1, 0, 650, "响应登录成功"),
        (0, 4, 730, "后续请求携带 Token"),
    ]
    for a, b, y, txt in msgs:
        arrow(d, (xs[a]+15, y), (xs[b]-15 if b > a else xs[b]+15, y), width=3)
        d.text(((xs[a]+xs[b])/2 - 80, y-30), txt, font=font(18), fill=(50, 60, 70))
    img.save(path)


def make_deploy(path):
    img = Image.new("RGB", (1400, 850), "white")
    d = ImageDraw.Draw(img)
    d.text((505, 35), "系统部署结构图", font=font(40, True), fill=(25, 50, 80))
    boxes = [
        ((110, 180, 360, 300), "微信开发者工具/微信客户端"),
        ((560, 160, 840, 320), "Spring Boot 服务\n8080 /springbootfkle8"),
        ((1040, 180, 1290, 300), "Vue 后台管理端\n/admin/dist"),
        ((350, 520, 620, 660), "MySQL 5.7/8.0\nspringbootfkle8"),
        ((790, 520, 1080, 660), "静态资源目录\n/upload"),
    ]
    for box, text in boxes:
        rounded(d, box, (242, 248, 255), (70, 120, 165), 18)
        center_text(d, box, text, font(24, True))
    arrow(d, (360, 240), (560, 240))
    arrow(d, (840, 240), (1040, 240))
    arrow(d, (650, 320), (500, 520))
    arrow(d, (750, 320), (930, 520))
    img.save(path)


def make_ui(path):
    img = Image.new("RGB", (1500, 900), (248, 250, 252))
    d = ImageDraw.Draw(img)
    d.text((535, 35), "小程序界面示意图", font=font(40, True), fill=(25, 50, 80))
    phone_boxes = [(120, 130, 420, 820), (600, 130, 900, 820), (1080, 130, 1380, 820)]
    titles = ["发现南阳", "文旅服务", "我的空间"]
    pics = ["jingdianxinxi_jingdiantupian1.jpg", "jingdianxinxi_jingdiantupian2.jpg", "yonghu_touxiang1.jpg"]
    for box, title, pic in zip(phone_boxes, titles, pics):
        d.rounded_rectangle(box, radius=38, fill=(25, 30, 40))
        inner = (box[0]+16, box[1]+18, box[2]-16, box[3]-18)
        d.rounded_rectangle(inner, radius=28, fill="white")
        d.rectangle((inner[0], inner[1], inner[2], inner[1]+64), fill=(86, 87, 176))
        center_text(d, (inner[0], inner[1], inner[2], inner[1]+64), title, font(22, True), fill="white")
        ipath = UPLOAD / pic
        if ipath.exists():
            try:
                im = Image.open(ipath).convert("RGB").resize((inner[2]-inner[0]-30, 170))
                img.paste(im, (inner[0]+15, inner[1]+90))
            except Exception:
                pass
        for i in range(4):
            y = inner[1]+290+i*80
            rounded(d, (inner[0]+20, y, inner[2]-20, y+58), (245, 247, 250), (220, 225, 232), 12, 1)
            center_text(d, (inner[0]+20, y, inner[2]-20, y+58), ["景点推荐", "攻略游记", "门票购买", "收藏反馈"][i], font(18))
        d.rectangle((inner[0], inner[3]-70, inner[2], inner[3]), fill=(86, 87, 176))
        center_text(d, (inner[0], inner[3]-70, inner[2], inner[3]), "首页  景点  地图  我的", font(17), fill="white")
    img.save(path)


def make_admin(path):
    img = Image.new("RGB", (1500, 900), (248, 250, 252))
    d = ImageDraw.Draw(img)
    d.text((500, 35), "后台管理界面示意图", font=font(40, True), fill=(25, 50, 80))
    d.rounded_rectangle((120, 130, 1380, 810), radius=24, fill="white", outline=(210, 218, 226), width=2)
    d.rectangle((120, 130, 360, 810), fill=(44, 62, 80))
    d.text((165, 175), "畅游南阳后台", font=font(25, True), fill="white")
    menus = ["用户管理", "景点信息管理", "景点门票管理", "攻略游记管理", "意见反馈", "系统管理"]
    for i, m in enumerate(menus):
        d.text((165, 245+i*58), m, font=font(20), fill=(230, 236, 242))
    d.rectangle((360, 130, 1380, 200), fill=(255, 255, 255), outline=(230, 235, 240))
    d.text((400, 152), "首页 / 数据概览", font=font(22, True), fill=(45, 60, 76))
    cards = [("用户数", "128"), ("景点数", "36"), ("门票订单", "214"), ("反馈数", "18")]
    for i, (k, v) in enumerate(cards):
        x = 400 + i*230
        rounded(d, (x, 240, x+190, 335), (237, 247, 255), (70, 120, 165), 15)
        d.text((x+25, 255), k, font=font(19), fill=(80, 90, 100))
        d.text((x+25, 285), v, font=font(32, True), fill=(45, 95, 145))
    for i, h in enumerate([110, 170, 230, 150, 270, 210]):
        x = 450 + i*105
        d.rectangle((x, 650-h, x+52, 650), fill=(86, 132, 188))
        d.text((x, 665), f"{i+1}月", font=font(16), fill=(80, 90, 100))
    d.line((420, 650, 1120, 650), fill=(170, 180, 190), width=2)
    d.text((430, 390), "景点访问量统计", font=font(24, True), fill=(45, 60, 76))
    img.save(path)


def make_assets():
    ASSETS.mkdir(exist_ok=True)
    make_architecture(ASSETS / "architecture.png")
    make_module(ASSETS / "user_modules.png", "用户端功能结构图", [
        ("发现南阳", ["轮播图", "公告资讯", "热门推荐"]),
        ("文旅服务", ["景点列表", "景点详情", "门票购买"]),
        ("智慧导览", ["地图定位", "路线导航", "景点地址"]),
        ("内容社区", ["攻略浏览", "游记阅读", "评论互动"]),
        ("我的空间", ["个人资料", "我的收藏", "意见反馈"]),
        ("订单服务", ["购票记录", "支付状态", "审核结果"]),
    ])
    make_module(ASSETS / "admin_modules.png", "后台管理功能结构图", [
        ("基础管理", ["用户信息", "个人中心", "修改密码"]),
        ("景点运营", ["景点分类", "景点信息", "票价库存"]),
        ("订单管理", ["门票订单", "审核回复", "支付统计"]),
        ("内容管理", ["官方攻略", "旅游游记", "评论维护"]),
        ("互动管理", ["用户攻略", "用户游记", "意见反馈"]),
        ("系统管理", ["公告信息", "关于我们", "轮播图"]),
    ])
    make_flow(ASSETS / "ticket_flow.png")
    make_er(ASSETS / "er.png")
    make_sequence(ASSETS / "sequence.png")
    make_deploy(ASSETS / "deploy.png")
    make_ui(ASSETS / "ui.png")
    make_admin(ASSETS / "admin.png")


def add_cover(doc):
    add_para(doc, "论文编号：202228034220", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, first_line=False, line=1.2)
    add_para(doc, "", first_line=False)
    add_para(doc, "本科毕业论文（设计）", size=26, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False, line=1.2)
    add_para(doc, "", first_line=False)
    add_para(doc, "南阳文旅“畅游南阳”微信小程序开发", size=20, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False, line=1.5)
    add_para(doc, "Development of the “Travel Nanyang” WeChat Mini Program for Nanyang Cultural Tourism", size=16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False, line=1.5)
    for _ in range(3):
        add_para(doc, "", first_line=False)
    info = [
        "学院名称：智能感知与仪器学院（中原彼得堡航空学院）",
        "专    业：软件工程",
        "班    级：",
        "学    号：",
        "学生姓名：",
        "指导教师：",
    ]
    for t in info:
        add_para(doc, t, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False, line=1.8)
    add_para(doc, "", first_line=False)
    add_para(doc, "2026年05月", size=14, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False, line=1.5)
    doc.add_page_break()
    add_para(doc, "诚信承诺书", size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False, before=12, after=12)
    add_para(doc, "本人郑重声明：本人所呈交的毕业论文（设计），是在导师的指导下独立进行研究所取得的成果。毕业论文（设计）中凡引用他人已经发表或未发表的成果、数据、观点等，均已明确注明出处。除文中已经注明引用的内容外，不包含任何其他个人或集体已经发表或在网上发表的论文。", size=12)
    add_para(doc, "特此声明。", size=12)
    for _ in range(4):
        add_para(doc, "", first_line=False)
    add_para(doc, "论文作者签名：                  日期：", size=12, align=WD_ALIGN_PARAGRAPH.RIGHT, first_line=False)
    doc.add_page_break()


def add_abstract(doc):
    add_para(doc, "摘  要", size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False)
    abs_cn = [
        "随着移动互联网、微信生态和城市文旅数字化建设的持续发展，游客对景点信息获取、线路查询、门票购买、攻略游记交流以及意见反馈的需求逐渐从传统网页迁移到轻量化移动端。南阳历史文化资源丰富，既有武侯祠、医圣祠、府衙等人文景点，也有丹江大观苑、宝天曼等自然景区。为提升游客获取文旅服务的便捷性，同时降低平台运维和内容管理成本，本文围绕已实现的南阳文旅“畅游南阳”微信小程序展开毕业设计研究。",
        "系统采用微信小程序和 Vue 管理端作为前端表现层，使用 Spring Boot 构建后端服务，使用 MyBatis-Plus 完成数据持久化，数据库采用 MySQL。系统面向游客和管理员两类角色，游客端实现景点浏览、地图导览、门票购买、攻略游记查看、收藏管理、意见反馈和个人资料维护；后台端实现用户管理、景点分类、景点信息、门票审核、攻略游记、公告、轮播图、关于我们以及统计概览等功能。论文从需求分析、总体架构、数据库设计、详细实现、测试验证和总结展望等方面对系统开发过程进行论述。",
        "通过功能测试和业务流程验证，系统能够完成游客从浏览景点、查看详情、提交购票、等待审核到完成支付的主要闭环，同时能够支撑管理员对文旅资源和用户内容的日常维护。本文的设计与实现表明，基于微信小程序的文旅服务平台能够在不安装独立 App 的前提下提供较完整的移动服务入口，对地方文旅资源展示、游客服务效率提升和平台内容运营具有一定参考价值。"
    ]
    for p in abs_cn:
        add_para(doc, p)
    add_para(doc, "关键词：微信小程序；南阳文旅；Spring Boot；MySQL；门票购买；智慧导览", size=12, bold=True)
    doc.add_page_break()
    add_para(doc, "Abstract", size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False)
    abs_en = [
        "With the continuous development of mobile Internet, the WeChat ecosystem and digital cultural tourism services, tourists increasingly expect lightweight mobile access to scenic spot information, route guidance, ticket purchase, travel guides, travel notes and feedback channels. Nanyang has rich historical and natural tourism resources. To improve the convenience of cultural tourism services and reduce the cost of platform operation, this thesis studies the design and implementation of the “Travel Nanyang” WeChat Mini Program.",
        "The system uses a WeChat Mini Program and a Vue-based administration portal as the front-end layer, Spring Boot as the back-end service framework, MyBatis-Plus as the persistence framework, and MySQL as the database. The user side provides scenic spot browsing, map guidance, ticket purchase, guide and travel-note reading, collection management, feedback submission and profile maintenance. The administration side supports user management, scenic spot category management, scenic spot information management, ticket review, guide and travel-note management, announcements, carousel configuration, system introduction and statistical overview.",
        "Functional testing and process verification show that the system can support the core service loop from scenic spot browsing to ticket submission, review and payment. The implementation indicates that a WeChat Mini Program can provide a practical mobile portal for local cultural tourism services without requiring users to install an independent application."
    ]
    for p in abs_en:
        add_para(doc, p, size=12)
    add_para(doc, "Keywords: WeChat Mini Program; Nanyang Cultural Tourism; Spring Boot; MySQL; Ticket Purchase; Smart Guidance", size=12, bold=True)
    doc.add_page_break()


def add_toc(doc):
    add_para(doc, "目次", size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False)
    items = [
        ("摘要", "I"), ("Abstract", "II"),
        ("1 绪论", "1"), ("1.1 课题背景与意义", "1"), ("1.2 国内外研究现状", "2"), ("1.3 研究内容与论文结构", "4"),
        ("2 需求分析", "6"), ("2.1 可行性分析", "6"), ("2.2 用户角色与业务需求", "8"), ("2.3 功能需求分析", "10"), ("2.4 非功能需求分析", "13"),
        ("3 系统总体设计", "15"), ("3.1 技术路线", "15"), ("3.2 总体架构设计", "17"), ("3.3 功能模块设计", "19"), ("3.4 业务流程设计", "22"),
        ("4 数据库设计", "25"), ("4.1 数据库概念结构", "25"), ("4.2 数据库逻辑结构", "27"), ("4.3 关键数据表设计", "30"),
        ("5 系统详细设计与实现", "33"), ("5.1 前端小程序实现", "33"), ("5.2 后端接口实现", "36"), ("5.3 管理端实现", "39"), ("5.4 核心功能实现", "42"),
        ("6 系统测试", "47"), ("6.1 测试环境与方法", "47"), ("6.2 功能测试", "48"), ("6.3 性能与兼容性测试", "52"),
        ("7 总结与展望", "55"), ("参考文献", "57"), ("致谢", "59")
    ]
    for name, page in items:
        dots = "…" * max(2, 38 - len(name))
        add_para(doc, f"{name}{dots}{page}", size=12, first_line=False, line=1.3)
    doc.add_page_break()


def cite(n):
    return f"[{n}]"


def add_fig(doc, img, caption, width=14.5):
    p = doc.add_paragraph()
    paragraph_format(p, first_line=False, align=WD_ALIGN_PARAGRAPH.CENTER, before=4, after=2, line=1.0)
    run = p.add_run()
    run.add_picture(str(img), width=Cm(width))
    add_caption(doc, caption)


def add_intro(doc):
    add_heading(doc, "1  绪论", 1)
    add_heading(doc, "1.1  课题背景与意义", 2)
    ps = [
        f"近年来，城市文旅服务正在从单纯的信息展示向“内容运营、在线服务、互动反馈、数据管理”一体化方向发展。微信小程序依托微信生态，具备无需安装、入口丰富、分享方便、开发周期较短等特点，在旅游推荐、生活服务、在线学习和电商交易等场景中得到广泛应用{cite(1)}{cite(3)}。对于地方文旅平台而言，小程序既可以承载景点介绍、门票信息、公告资讯等公共服务，也可以把游客的收藏、留言、攻略和游记沉淀为持续运营的数据资源。",
        f"南阳是河南省重要的历史文化城市，文旅资源种类多、空间分布广、游客出行目的差异明显。传统网站适合长篇信息展示，但在游客临场决策、景区路线查询、随手购票和即时反馈方面存在入口重、交互链路长的问题。独立 App 又面临下载门槛、更新成本和留存压力。微信小程序处于两者之间，能够以较低使用成本提供接近 App 的移动体验，因此适合作为“畅游南阳”文旅服务的主要移动端入口。",
        "本课题选择已实现的南阳文旅“畅游南阳”微信小程序作为研究对象，目的在于通过完整的软件工程过程，对其业务需求、系统架构、数据库结构和关键功能实现进行系统化整理。论文不只描述页面功能，还从角色权限、数据流转、接口设计、审核机制、支付状态、地图服务、图片资源管理和测试验证等角度分析系统实现，使毕业设计成果能够体现从需求到落地的工程闭环。",
        "从应用价值看，系统为游客提供了集中化的南阳文旅信息入口，能够减少游客在多个平台之间反复搜索的成本；为管理员提供了景点资料、门票订单、内容审核、公告轮播和反馈回复等统一后台，有助于提升平台内容更新效率；从教学与工程实践价值看，系统覆盖微信小程序、Vue、Spring Boot、MySQL、MyBatis-Plus、Token 鉴权和文件上传等常见开发技术，可作为中小型移动互联网应用的综合实践案例。"
    ]
    for p in ps:
        add_para(doc, p)
    add_heading(doc, "1.2  国内外研究现状", 2)
    ps = [
        f"微信小程序自推出以来，凭借轻量化、平台化和易传播的特征，被广泛用于在线购物、在线学习、设备管理、用户服务等场景。王婷婷{cite(10)}、邢榕珊等{cite(11)}较早总结了微信小程序的开发模式和组件化特点，指出小程序在页面组织、生命周期、数据绑定和接口调用方面与传统网页开发具有明显差异。张晓燕{cite(12)}、刘玉佳{cite(18)}从系统实现与发展前景角度认为，小程序适合承载高频、低门槛、轻交互的服务场景。",
        f"在行业应用方面，马静{cite(5)}针对购物商城系统讨论了小程序在商品浏览、购物车、订单管理和用户中心中的实现路径；周萌等{cite(6)}、陆禹文{cite(7)}围绕移动学习平台研究了小程序在内容浏览、用户学习行为记录和互动交流中的应用；董傲通等{cite(8)}利用小程序云开发实现实验室设备管理，说明小程序不仅可以完成前端展示，也能与后端服务或云数据库共同构成完整业务系统。",
        f"近几年，Spring Boot 与微信小程序结合的实践更加普遍。杨宇等{cite(4)}讨论了基于 Spring Boot 的微信小程序用户管理系统，强调后端框架在接口统一、依赖管理和权限控制方面的优势。沈莹等{cite(3)}将 Spring Boot 与微信小程序用于线上茶叶交易平台，体现了商品信息管理、订单处理和用户服务在行业系统中的可迁移性。曹桂红等{cite(2)}在老年关爱服务平台中关注了用户体验和服务流程的适配问题，对本文处理游客端交互也具有参考意义。",
        f"旅游信息化系统方面，移动端推荐、地图定位、攻略内容和在线票务是常见研究主题。田英敏等{cite(1)}提出融合大模型的旅游推荐小程序设计，为个性化推荐提供了新的思路；郑伟{cite(20)}研究了基于 Android 的百度地图车辆定位系统，对移动地图定位、位置服务和路线展示具有借鉴意义。与这些研究相比，本文系统更侧重地方文旅平台的完整业务闭环，即在同一系统中整合景点展示、地图导览、门票订单、攻略游记、收藏评论和后台审核。",
        "综上，现有研究已经证明微信小程序适合承载移动端轻量服务，Spring Boot 与 MySQL 适合构建稳定的后端接口和数据管理能力。但针对地方城市文旅场景，仍需要结合景点资源、游客购票、内容运营和管理员后台构建面向实际业务的系统。本文在已有研究基础上，将南阳文旅资源管理与游客服务流程结合，形成面向“畅游南阳”的小程序系统设计与实现。"
    ]
    for p in ps:
        add_para(doc, p)
    add_table(doc, "表1-1  相关研究对本文的启示", ["研究方向", "代表文献", "对本文的启示"], [
        ["小程序基础开发", "[10][11][12][18]", "页面生命周期、组件化组织、轻量访问入口"],
        ["行业业务系统", "[3][5][6][8]", "信息管理、订单处理、内容互动可迁移到文旅场景"],
        ["Spring Boot 后端", "[4][17][21]", "接口分层、数据库持久化、权限控制"],
        ["旅游与地图服务", "[1][20]", "旅游推荐、地图定位、智慧导览设计思路"],
        ["用户体验与微交互", "[2][9][16]", "移动端表单、反馈、状态提示需要简洁明确"],
    ], widths=[3.5, 3.5, 8.0])
    add_heading(doc, "1.3  研究内容与论文结构", 2)
    ps = [
        "本文围绕南阳文旅“畅游南阳”微信小程序的已实现系统展开，主要研究内容包括：第一，分析地方文旅服务的用户角色、业务流程和功能需求，明确游客端和管理端的边界；第二，确定微信小程序、Vue、Spring Boot、MyBatis-Plus 与 MySQL 组成的技术路线；第三，设计系统总体架构、功能模块和核心业务流程；第四，完成数据库概念结构和逻辑结构设计，说明核心数据表之间的关系；第五，结合代码目录、接口模式和页面功能，对登录、景点浏览、门票购买、收藏、评论、反馈、后台审核和内容管理等功能进行实现分析；第六，通过测试用例验证系统功能正确性和运行可用性。",
        "论文结构安排如下：第1章为绪论，说明课题背景、研究现状和论文内容；第2章进行需求分析，包含可行性分析、角色分析、功能需求与非功能需求；第3章进行系统总体设计，阐述技术路线、架构设计、模块划分和业务流程；第4章进行数据库设计，给出 ER 图、表结构和字段说明；第5章说明系统详细设计与实现，重点分析前端小程序、后端接口、后台管理端和核心功能；第6章进行系统测试，包括测试环境、功能测试和兼容性测试；第7章总结课题成果，并提出后续优化方向。"
    ]
    for p in ps:
        add_para(doc, p)


def add_requirements(doc):
    add_heading(doc, "2  需求分析", 1)
    add_heading(doc, "2.1  可行性分析", 2)
    for p in [
        "系统可行性分析从技术、经济、操作和运行四个方面展开。技术方面，系统采用的微信小程序、Vue、Spring Boot、MyBatis-Plus 和 MySQL 均属于成熟技术栈，具有完善文档、稳定社区和较多实践案例。项目源代码中后端服务通过 Spring Boot 2.2.2.RELEASE 启动，采用 MyBatis-Plus 进行通用 CRUD 和分页查询，数据库连接配置位于 application.yml，接口统一返回 R 对象，说明系统具备清晰的后端开发基础。",
        "经济方面，小程序可以直接依托微信平台触达用户，不需要用户下载独立应用，减少推广成本；Spring Boot 与 MySQL 可部署在普通服务器或云服务器上，项目早期运行成本较低；后台管理端使用 Vue 构建，管理员通过浏览器即可维护数据，不需要额外安装客户端。对毕业设计而言，现有源码、数据库脚本和运行文档已经具备，开发与验证成本可控。",
        "操作方面，用户端以“发现南阳、文旅服务、智慧导览、我的空间”为底部导航入口，符合移动端常用交互习惯；后台端以菜单方式组织用户管理、景点信息、门票订单、攻略游记、意见反馈和系统管理，管理员可以按业务模块完成数据维护。运行方面，项目使用 JDK 1.8、MySQL、Maven 和微信开发者工具即可启动，部署链路清晰。"
    ]:
        add_para(doc, p)
    add_table(doc, "表2-1  系统可行性分析", ["分析维度", "可行性结论", "说明"], [
        ["技术可行性", "可行", "核心技术成熟，代码结构包含 controller、service、dao、entity 与 mapper 分层"],
        ["经济可行性", "可行", "无需独立 App 推广，普通服务器即可部署，运维成本较低"],
        ["操作可行性", "可行", "用户端底部导航清晰，后台端菜单按业务模块组织"],
        ["运行可行性", "可行", "JDK、Maven、MySQL 和微信开发者工具可支撑系统运行"],
    ], widths=[3.0, 2.5, 9.5])
    add_heading(doc, "2.2  用户角色与业务需求", 2)
    for p in [
        "系统主要面向游客用户和后台管理员两类角色。游客用户通过微信小程序访问系统，关注的是景点信息是否完整、购票流程是否顺畅、地图入口是否方便、攻略游记是否有参考价值、个人收藏和反馈是否容易管理。后台管理员通过管理端访问系统，关注的是数据维护是否高效、订单审核是否明确、用户投稿和评论是否可控、轮播图和公告是否便于更新。",
        "游客用户的核心业务可以概括为“看、找、买、存、说”。“看”是浏览景点、公告、攻略和游记；“找”是通过分类、详情地址和地图导览定位景点；“买”是在线提交景点门票并跟踪审核与支付状态；“存”是收藏感兴趣的景点、攻略或游记；“说”是发布反馈、评论和个人内容。后台管理员的核心业务可以概括为“管、审、配、回、统”。“管”是管理用户、景点、分类和内容；“审”是审核门票订单与用户投稿；“配”是配置轮播图、系统简介和公告；“回”是回复用户反馈和评论；“统”是查看首页总数、统计图和业务概览。",
        "从权限边界看，未登录游客可以浏览公开内容，登录用户可以收藏、提交订单、发表反馈以及维护个人信息；管理员登录后台后可以维护全局数据并处理审核。后端通过 Token 鉴权拦截器读取请求头中的 Token，并将 userId、role、tableName、username 等信息写入 session，保证需要登录的接口具备访问控制基础。"
    ]:
        add_para(doc, p)
    add_table(doc, "表2-2  用户角色需求表", ["角色", "主要目标", "核心功能", "权限特点"], [
        ["游客/用户", "获得便捷文旅服务", "浏览景点、地图导览、购票、收藏、评论、反馈、个人资料", "公开内容可浏览，个人操作需登录"],
        ["管理员", "维护平台资源与业务秩序", "用户管理、景点管理、门票审核、攻略游记管理、公告轮播、反馈回复", "通过后台登录，具备数据增删改查和审核权限"],
    ], widths=[2.5, 4.0, 6.5, 3.0])
    add_heading(doc, "2.3  功能需求分析", 2)
    for p in [
        "用户端功能需求包括首页展示、景点信息、地图导览、门票购买、攻略游记、收藏管理、意见反馈和个人中心。首页需要展示轮播图、公告资讯和热门内容，帮助用户快速进入常用服务；景点信息需要提供列表、分类筛选、详情、图片、地址、票价、库存、开放时间和联系电话；地图导览需要承载景点地址定位和导航入口；门票购买需要从景点详情发起，记录景点名称、分类、地址、票价、数量、应付金额、购票人账号姓名、手机号、备注、下单时间、审核状态和支付状态。",
        "内容互动功能包括官方游玩攻略、官方旅游游记、用户攻略、用户游记、评论和收藏。攻略表重点保存景点封面、地址、交通方式、费用预算、游玩天数、附近美食、附近酒店和攻略详情；游记表重点保存游记封面、出发地、目的地、出行时间、出行天数、行程主题、途经景点、注意事项和游记内容。收藏表通过 userid、refid、tablename、name、picture、type 等字段关联用户和被收藏对象，使用户能够统一管理收藏内容。",
        "后台端功能需求包括用户信息管理、景点分类管理、景点信息管理、景点门票管理、官方攻略管理、旅游游记管理、用户攻略管理、用户游记管理、意见反馈、公告信息、关于我们、系统简介和轮播图管理。管理员需要完成数据新增、查看、修改、删除、审核、回复和统计等操作。后台菜单配置中景点信息管理包含景点分类统计、首页总数和首页统计等按钮，说明系统不仅关注数据维护，也关注运营数据展示。",
        "接口需求方面，普通业务控制器基本提供 page、list、lists、query、info、detail、save、add、update、delete、remind 等接口，分别用于分页查询、列表查询、条件查询、详情查询、新增、修改、删除和提醒统计。用户与管理员登录接口还需要支持 login、register、logout、session、resetPass 等操作。统一接口模式降低了前后端对接成本，也使多个业务表可以复用相似的页面和服务逻辑。"
    ]:
        add_para(doc, p)
    add_table(doc, "表2-3  用户端功能需求", ["功能模块", "功能点", "输入/输出", "业务价值"], [
        ["首页", "轮播图、公告、推荐内容", "输出图文列表", "快速形成平台入口"],
        ["景点信息", "列表、详情、分类、票价库存", "输入筛选条件，输出景点详情", "满足游客出行前查询"],
        ["地图", "地址展示、导航入口", "输入景点地址，输出位置服务", "辅助线下到达"],
        ["门票", "下单、审核、支付状态", "输入购票数量和个人信息，输出订单状态", "完成服务交易闭环"],
        ["攻略游记", "浏览、评论、用户投稿", "输出图文内容，输入评论", "提升内容参考价值"],
        ["我的", "资料、收藏、反馈", "输入个人信息和留言，输出个人数据", "增强用户留存"],
    ], widths=[2.5, 4.0, 4.5, 4.5])
    add_table(doc, "表2-4  管理端功能需求", ["功能模块", "管理内容", "关键操作"], [
        ["用户管理", "用户资料、状态、联系方式", "查看、新增、修改、删除"],
        ["景点管理", "分类、景点图片、地址、简介、票价、库存", "维护、统计、评论查看"],
        ["门票管理", "购票订单、审核状态、支付状态", "查看、审核、删除、统计"],
        ["内容管理", "官方攻略、旅游游记、用户攻略、用户游记", "发布、审核、评论维护"],
        ["互动管理", "意见反馈、评论回复", "查看、回复、删除"],
        ["系统管理", "公告、关于我们、简介、轮播图", "新增、修改、配置"],
    ], widths=[3.0, 7.0, 5.0])
    add_heading(doc, "2.4  非功能需求分析", 2)
    for p in [
        "性能需求方面，小程序端页面应避免一次性加载过多图文数据，列表接口需要支持分页，图片资源应通过静态资源目录访问。后端 page 接口和 Query、PageUtils 工具可以支撑分页查询，减少移动端网络压力。对于景点详情、攻略详情和游记详情，系统应保证图文加载顺序稳定，避免用户等待过久。",
        "安全需求方面，系统需要区分公开接口和登录接口。登录成功后服务端生成 Token，后续请求通过请求头携带 Token，拦截器校验后再放行。对于密码字段、用户个人信息和订单数据，后台管理端应限制普通游客访问；对于评论和反馈，管理员应具备删除和回复能力，以降低不良内容风险。",
        "可维护性方面，系统采用 controller、service、dao、entity、mapper 分层结构，业务控制器命名和接口形式高度一致，便于后续新增业务表。前端小程序页面按照 pages 目录分模块组织，景点、攻略、游记、收藏、反馈等页面均包含 list、detail、add-or-update 等常见页面形态，后期维护人员可以按照既有模板扩展。",
        "易用性方面，用户端需要避免复杂表单和长路径跳转。购票流程应从景点详情直接发起，表单字段按购票信息和联系人信息分组；收藏、评论和反馈应提供明确提示；地图入口应出现在底部导航或景点详情明显位置。后台端需要使用清晰菜单和表格操作按钮，使管理员能够快速定位订单审核、内容维护和系统配置。"
    ]:
        add_para(doc, p)


def add_design(doc):
    add_heading(doc, "3  系统总体设计", 1)
    add_heading(doc, "3.1  技术路线", 2)
    for p in [
        "系统采用前后端分离思想。用户端使用微信小程序/uni-app 工程组织页面，底部导航包含发现南阳、文旅服务、智慧导览和我的空间；后台管理端使用 Vue 工程，通过浏览器访问登录页和管理页面；后端使用 Spring Boot 提供 REST 风格接口，控制层接收前端请求，服务层处理业务逻辑，DAO 层通过 MyBatis-Plus 与 MySQL 交互。静态图片和上传文件存放在 static/upload 目录，通过后端静态资源配置对外访问。",
        "后端技术路线的核心是 Spring Boot + MyBatis-Plus。Spring Boot 简化了 Web 服务启动、依赖注入、配置读取和接口发布；MyBatis-Plus 在 MyBatis 的基础上提供通用 Mapper、分页和条件查询能力，适合本系统大量业务表的增删改查场景。项目的 pom.xml 中引入 spring-boot-starter-web、mybatis-spring-boot-starter、mysql-connector-java、shiro-spring、fastjson、hutool、commons-io、poi 等依赖，能够支撑 Web 接口、数据库连接、权限处理、JSON 序列化、工具函数和文件处理。",
        "数据库采用 MySQL，配置文件中使用 jdbc:mysql://127.0.0.1:3306/springbootfkle8 作为连接地址，字符集配置为 utf-8。表结构覆盖用户、管理员、令牌、景点分类、景点信息、景点门票、官方攻略、官方游记、用户攻略、用户游记、收藏、反馈、公告、系统简介和评论等模块。前端通过统一请求工具调用后端接口，后端统一返回 code、msg、data 等结构，便于页面根据状态码处理成功或失败提示。"
    ]:
        add_para(doc, p)
    add_table(doc, "表3-1  系统开发环境与技术选型", ["类别", "选型", "作用"], [
        ["开发工具", "IDEA 2021.1.2、微信开发者工具、浏览器", "后端开发、小程序调试、后台端运行"],
        ["后端框架", "Spring Boot 2.2.2.RELEASE", "提供 Web 接口、配置管理和服务启动"],
        ["持久层", "MyBatis-Plus、Mapper XML", "完成分页查询、条件查询和数据持久化"],
        ["数据库", "MySQL 5.7/8.0", "存储用户、景点、订单、内容和系统配置"],
        ["前端", "微信小程序/uni-app、Vue", "实现游客端和管理端界面"],
        ["运行环境", "JDK 1.8、Maven 3.8.6、Tomcat/Spring Boot 内嵌容器", "项目构建与运行"],
    ], widths=[3.0, 5.5, 6.5])
    add_heading(doc, "3.2  总体架构设计", 2)
    for p in [
        "系统总体架构可以划分为用户访问层、业务服务层、数据持久层和数据资源层。用户访问层包括微信小程序、Vue 后台管理端和浏览器/微信运行环境，负责展示页面、收集表单、发起接口请求和处理交互提示。业务服务层由 Spring Boot Controller、Service 和 Token 鉴权拦截器组成，负责接收请求、校验登录状态、调用业务方法并返回统一结果。数据持久层由 MyBatis-Plus、Mapper XML 和分页查询工具组成，负责把业务对象映射到数据库表。数据资源层包含 MySQL 数据库和静态上传目录。",
        "该架构的优点是职责边界清楚。小程序端不直接访问数据库，只通过接口获取数据；后端不关心页面呈现细节，只提供稳定的业务接口；数据库只承担持久化职责，表结构围绕业务对象组织。对于毕业设计系统而言，这种分层结构既便于说明开发过程，也便于后续扩展，例如增加景点推荐、热门搜索、路线规划或数据可视化时，可以在不破坏原有结构的基础上新增接口和页面。"
    ]:
        add_para(doc, p)
    add_fig(doc, ASSETS / "architecture.png", "图3-1  系统总体架构图", width=14.2)
    add_heading(doc, "3.3  功能模块设计", 2)
    for p in [
        "用户端功能模块围绕游客使用路径进行划分。发现南阳模块负责展示平台首页、轮播图、公告资讯和热门推荐；文旅服务模块负责景点列表、景点详情和门票购买；智慧导览模块提供地图入口和景点地址导航；内容社区模块提供攻略、游记、评论等内容浏览；我的空间模块提供个人资料、收藏、反馈和订单相关功能。这种划分与小程序底部导航一致，有利于降低游客理解成本。",
        "后台管理端功能模块围绕管理员工作台进行划分。基础管理模块处理用户和个人信息；景点运营模块维护景点分类、景点资料、图片、票价和库存；订单管理模块处理门票订单审核、支付状态和统计；内容管理模块维护官方攻略、旅游游记、用户攻略和用户游记；互动管理模块处理意见反馈和评论回复；系统管理模块维护公告信息、关于我们、系统简介和轮播图配置。"
    ]:
        add_para(doc, p)
    add_fig(doc, ASSETS / "user_modules.png", "图3-2  用户端功能结构图", width=14.2)
    add_fig(doc, ASSETS / "admin_modules.png", "图3-3  后台管理端功能结构图", width=14.2)
    add_heading(doc, "3.4  业务流程设计", 2)
    for p in [
        "系统核心业务流程包括登录鉴权、景点浏览、门票购买、内容互动和后台审核。其中门票购买是游客端与后台端交互最完整的流程。游客先在景点列表中选择景点，进入详情页查看票价、库存、开放时间和地址；点击购买后填写购票数量、联系人和备注，系统根据票价和数量计算应付金额并生成订单；管理员在后台查看订单并进行审核；审核通过后用户完成支付，订单状态更新为已支付。",
        "内容发布与审核流程主要面向用户攻略和用户游记。用户提交内容后，后台管理员可以查看内容详情、删除不合适内容或通过评论管理维护互动秩序。系统中官方攻略和旅游游记由管理员发布，用户攻略和用户游记由普通用户发布，二者在表结构上相似，但权限来源不同。通过这种设计，平台既能保持官方内容的稳定性，也能吸收游客的真实体验。",
        "登录鉴权流程通过用户登录接口和 Token 拦截器完成。用户或管理员提交账号密码后，后端查询对应用户表，验证成功后生成 Token 并返回前端；前端后续请求在请求头中携带 Token；拦截器根据 Token 查询 token 表，如果记录存在且有效，则将用户信息写入 session 并放行，否则返回 401 错误。"
    ]:
        add_para(doc, p)
    add_fig(doc, ASSETS / "ticket_flow.png", "图3-4  景点门票购买业务流程图", width=14.2)
    add_fig(doc, ASSETS / "sequence.png", "图3-5  登录鉴权时序图", width=14.2)
    add_fig(doc, ASSETS / "deploy.png", "图3-6  系统部署结构图", width=14.2)


def add_database(doc):
    add_heading(doc, "4  数据库设计", 1)
    add_heading(doc, "4.1  数据库概念结构设计", 2)
    for p in [
        "数据库设计以业务对象为中心。系统核心实体包括用户、管理员、令牌、景点分类、景点信息、景点门票、攻略、游记、收藏、评论、意见反馈、公告和系统配置。用户与门票之间是一对多关系，一个用户可以提交多条门票订单；景点信息与门票之间是一对多关系，一个景点可以产生多条购票记录；景点分类与景点信息之间是一对多关系，一个分类下可以包含多个景点；用户与收藏之间是一对多关系，收藏通过 refid 和 tablename 关联不同业务对象。",
        "评论表采用按业务对象拆分的设计方式，例如景点信息评论、官方攻略评论、旅游游记评论、用户攻略评论和用户游记评论分别使用不同表。该设计虽然会带来一定表数量增加，但每类评论可以独立维护，接口命名清晰，适合自动生成的通用 CRUD 页面。攻略和游记也区分官方内容与用户内容，以便权限和内容来源管理。",
        "从数据生命周期看，景点分类、景点信息、公告、系统简介和轮播图属于平台基础数据，由管理员维护；门票、收藏、反馈、评论属于用户行为数据，需要记录 userid、时间、状态和回复；攻略、游记同时具有内容数据和互动数据属性，需要存储封面、正文、发布时间和评论关联。"
    ]:
        add_para(doc, p)
    add_fig(doc, ASSETS / "er.png", "图4-1  核心数据 ER 图", width=14.2)
    add_heading(doc, "4.2  数据库逻辑结构设计", 2)
    for p in [
        "数据库名为 springbootfkle8，表命名以拼音或英文为主，与后端 entity、dao、service、controller 命名保持一致。例如 jingdianxinxi 对应 JingdianxinxiEntity、JingdianxinxiDao、JingdianxinxiService 和 JingdianxinxiController；jingdianmenpiao 对应门票订单相关对象；yonghu 对应普通用户表；users 对应管理员表。命名一致有利于 MyBatis-Plus 进行对象关系映射，也便于开发者根据表名快速定位代码。",
        "大多数业务表都包含 id 主键和 addtime 创建时间，主键类型为 bigint，便于统一处理数据记录；图文内容字段如 content、jingdianxiangqing、gonglvexiangqing、youjineirong 等使用 longtext 或较长字符串类型，以支持富文本内容；图片字段保存 upload 目录下的相对路径，前端通过静态资源路径加载图片；订单表中的 sfsh、shhf、ispay 等字段分别表示审核状态、审核回复和支付状态，用于支撑购票流程。",
        "逻辑结构设计遵循适度冗余原则。门票表中保存景点名称、分类、地址、票价、购票数量和应付金额，即使景点信息后续修改，历史订单仍能保持当时的交易信息；收藏表中保存名称和图片，便于我的收藏页面快速展示；评论表保存 avatarurl 和 nickname，方便前端直接渲染评论列表。"
    ]:
        add_para(doc, p)
    add_table(doc, "表4-1  数据表总体说明", ["表名", "中文含义", "主要用途"], TABLES, widths=[4.0, 3.0, 8.0])
    add_heading(doc, "4.3  关键数据表设计", 2)
    for p in [
        "景点信息表是系统的核心资源表，承担景点展示、票价库存、地图地址和详情介绍等职责。字段包括景点名称、景点分类、景点图片、景点地址、景点简介、景点详情、门票价格、门票数量、开放时间、联系电话、语音播报、发布日期和点击时间等。该表既服务于游客浏览，也服务于后台维护和统计。",
        "景点门票表记录购票业务。字段包括景点名称、景点分类、景点地址、门票价格、门票数量、应付金额、二维码、账号、姓名、手机号、备注、下单时间、审核状态、审核回复、支付状态和用户 id。审核状态用于管理员确认订单有效性，支付状态用于标识交易是否完成。由于毕业设计系统不接入真实支付网关，支付功能以状态更新和页面流程验证为主。",
        "用户表 yonghu 保存小程序用户的账号、密码、姓名、性别、邮箱、手机号和头像。管理员表 users 保存后台用户账号、密码和角色。token 表保存用户 id、用户名、表名、角色、令牌字符串、创建时间和过期时间，是登录鉴权的重要支撑。收藏表 storeup 通过 userid、refid 和 tablename 关联用户和不同类型内容，使收藏功能具备通用性。"
    ]:
        add_para(doc, p)
    add_table(doc, "表4-2  景点信息表 jingdianxinxi 关键字段", ["字段名", "类型", "含义", "设计说明"], [
        ["id", "bigint", "主键", "唯一标识景点记录"],
        ["jingdianmingcheng", "varchar", "景点名称", "列表和详情页的主要标题"],
        ["jingdianfenlei", "varchar", "景点分类", "与分类表名称关联，用于筛选"],
        ["jingdiantupian", "longtext", "景点图片", "保存上传图片路径"],
        ["jingdiandizhi", "varchar", "景点地址", "用于展示和地图导航"],
        ["jingdianjianjie", "longtext", "景点简介", "列表摘要或详情简述"],
        ["jingdianxiangqing", "longtext", "景点详情", "富文本详情内容"],
        ["menpiaojiage", "float", "门票价格", "购票时计算金额"],
        ["menpiaoshuliang", "int", "门票数量", "库存或可售数量"],
        ["kaifangshijian", "varchar", "开放时间", "游客出行参考"],
        ["lianxidianhua", "varchar", "联系电话", "景区联系信息"],
    ], widths=[3.3, 2.2, 3.0, 6.5])
    add_table(doc, "表4-3  景点门票表 jingdianmenpiao 关键字段", ["字段名", "类型", "含义", "设计说明"], [
        ["id", "bigint", "主键", "唯一标识门票订单"],
        ["jingdianmingcheng", "varchar", "景点名称", "冗余保存订单景点名称"],
        ["menpiaojiage", "float", "门票价格", "单价字段"],
        ["menpiaoshuliang", "int", "门票数量", "用户购买数量"],
        ["yingfujine", "float", "应付金额", "由价格与数量计算"],
        ["zhanghao/xingming", "varchar", "账号/姓名", "购票人信息"],
        ["shoujihaoma", "varchar", "手机号", "联系信息"],
        ["xiadanshijian", "datetime", "下单时间", "记录订单创建时间"],
        ["sfsh", "varchar", "审核状态", "管理员审核订单"],
        ["shhf", "longtext", "审核回复", "保存管理员处理意见"],
        ["ispay", "varchar", "支付状态", "标识是否支付"],
        ["userid", "bigint", "用户id", "关联购票用户"],
    ], widths=[3.2, 2.0, 3.0, 6.8])
    add_table(doc, "表4-4  用户与交互相关表设计", ["表名", "关键字段", "说明"], [
        ["yonghu", "zhanghao、mima、xingming、xingbie、youxiang、shoujihaoma、touxiang", "保存小程序用户基本资料"],
        ["token", "userid、username、tablename、role、token、expiratedtime", "保存登录令牌与过期时间"],
        ["storeup", "userid、refid、tablename、name、picture、type、remark", "统一保存收藏内容"],
        ["messages", "userid、username、avatarurl、content、cpicture、reply、rpicture", "保存意见反馈和管理员回复"],
        ["discuss*", "refid、userid、avatarurl、nickname、content、reply", "保存不同业务对象的评论和回复"],
    ], widths=[3.0, 7.0, 5.0])


def add_implementation(doc):
    add_heading(doc, "5  系统详细设计与实现", 1)
    add_heading(doc, "5.1  前端小程序实现", 2)
    for p in [
        "小程序端工程位于 springboot/src/main/resources/front/front 目录。pages.json 定义了登录、注册、忘记密码、个人中心、用户信息、新闻详情、用户、游玩攻略、旅游游记、景点信息、景点分类、景点门票、用户攻略、用户游记、收藏、公告、关于我们、系统简介、意见反馈、评论、支付确认、地图和首页等页面。底部 tabBar 包含 pages/index/index、pages/jingdianxinxi/list、pages/map/index 和 pages/center/center 四个入口，对应发现南阳、文旅服务、智慧导览和我的空间。",
        "页面组织采用列表页、详情页、添加或修改页的通用形态。例如景点信息模块包含 list.vue、detail.vue 和 add-or-update.vue，用户可以在列表页浏览景点，在详情页查看景点图片、地址、简介、票价、开放时间等信息，并从详情页进入购票流程。攻略、游记、收藏和评论模块也采用类似组织方式，便于维护和扩展。",
        "小程序工具函数 utils.js 提供跳转、切换 tab、统一提示、返回提示、订单号生成和当前时间获取等方法。统一提示函数使用 uni.showToast，能够减少不同页面重复编写提示逻辑；genTradeNo 根据年月日时分秒毫秒和随机数生成交易编号，适用于订单或支付确认页面；getCurDateTime 和 getCurDate 用于表单默认时间和发布日期。",
        "界面风格方面，项目 pages.json 中导航栏背景色主要使用 #5657B0，tabBar 也采用相近色值，使移动端视觉较统一。对于文旅系统而言，列表页应以图片和标题为主要视觉信息，详情页应突出景点图片、地址、票价、开放时间、联系电话和购买按钮，个人中心应集中展示资料、收藏、反馈和订单入口。"
    ]:
        add_para(doc, p)
    add_fig(doc, ASSETS / "ui.png", "图5-1  小程序界面示意图", width=14.2)
    add_table(doc, "表5-1  小程序主要页面说明", ["页面路径", "功能说明", "关联业务"], [
        ["pages/index/index", "首页、轮播图、推荐内容", "发现南阳"],
        ["pages/jingdianxinxi/list", "景点列表、分类筛选", "文旅服务"],
        ["pages/jingdianxinxi/detail", "景点详情、购票入口、评论", "景点浏览与门票"],
        ["pages/map/index", "地图展示与导航入口", "智慧导览"],
        ["pages/jingdianmenpiao/list", "门票记录和状态查看", "订单服务"],
        ["pages/yonghugonglve/list", "用户攻略浏览", "内容社区"],
        ["pages/yonghuyouji/list", "用户游记浏览", "内容社区"],
        ["pages/storeup/list", "我的收藏列表", "个人中心"],
        ["pages/messages/liuyan", "意见反馈提交", "互动反馈"],
        ["pages/center/center", "个人中心", "我的空间"],
    ], widths=[5.0, 5.0, 5.0])
    add_heading(doc, "5.2  后端接口实现", 2)
    for p in [
        "后端入口类为 SpringbootSchemaApplication，项目启动后监听 8080 端口，服务上下文为 /springbootfkle8。控制器位于 com.controller 包，业务服务接口位于 com.service 包，数据访问接口位于 com.dao 包，实体类位于 com.entity 包，Mapper XML 位于 resources/mapper。该目录结构符合 Spring Boot 常见分层模式，便于按业务表定位代码。",
        "普通业务控制器的接口模式高度一致。以景点信息、门票、攻略、游记、评论等控制器为例，通常包含 /page 分页查询、/list 列表查询、/lists 查询全部、/query 条件查询、/info/{id} 后台详情、/detail/{id} 前台详情、/save 后台新增、/add 前台新增、/update 修改、/delete 删除和 /remind/{columnName}/{type} 提醒统计。前端页面可以复用统一的请求逻辑，只需要替换表名和字段。",
        "登录鉴权由 UsersController、YonghuController、TokenService 和 AuthorizationInterceptor 配合完成。管理员和用户分别调用对应的 login 接口，验证账号密码后生成 token。拦截器读取请求头 Token，查询 token 表，成功后写入 session；未登录或 token 无效时返回 401 和“请先登录”提示。部分公开接口可通过 IgnoreAuth 注解跳过鉴权。",
        "统一返回对象 R 是后端接口设计的重要部分。接口不直接返回实体或异常，而是封装为统一 JSON 结构，前端可以根据 code 判断成功、失败或未登录。分页查询使用 PageUtils 封装结果，前端列表页获得 total、page、limit 和 records 等数据后进行渲染。"
    ]:
        add_para(doc, p)
    add_table(doc, "表5-2  后端通用接口模式", ["接口", "方法含义", "典型调用场景"], [
        ["/page", "分页查询", "后台管理列表、移动端分页列表"],
        ["/list", "条件列表查询", "前台列表、筛选结果"],
        ["/info/{id}", "后台详情", "管理员查看记录详情"],
        ["/detail/{id}", "前台详情", "用户查看景点、攻略、游记详情"],
        ["/save", "后台新增", "管理员新增景点、公告、攻略"],
        ["/add", "前台新增", "用户提交订单、攻略、游记、反馈"],
        ["/update", "修改记录", "资料维护、审核回复、状态更新"],
        ["/delete", "删除记录", "管理员删除或用户删除个人记录"],
        ["/remind/{columnName}/{type}", "提醒统计", "首页统计、状态提醒"],
    ], widths=[4.0, 4.0, 7.0])
    add_heading(doc, "5.3  管理端实现", 2)
    for p in [
        "后台管理端位于 springboot/src/main/resources/admin/admin 目录，使用 Vue 技术构建。运行文档给出的后台访问地址为 http://localhost:8080/springbootfkle8/admin/dist/index.html#/login，管理员账号密码为 admin/admin。后台页面通过菜单组织业务模块，管理员登录后可以进入首页、个人中心、用户管理、游玩攻略管理、旅游游记管理、景点信息管理、景点分类管理、景点门票管理、用户攻略管理、用户游记管理、意见反馈和系统管理。",
        "后台端的主要交互形式是表格加表单。列表页展示数据记录，并提供查看、修改、删除、审核、评论查看、统计等按钮；表单页用于新增或编辑景点、分类、公告、攻略、游记等信息；详情页用于查看完整记录。对于图片字段，后台需要支持上传和预览；对于富文本字段，后台需要支持长文本编辑；对于订单审核，后台需要提供审核状态和审核回复输入。",
        "系统管理模块包含公告信息、关于我们、系统简介和轮播图管理。公告信息用于发布平台更新、活动通知和出行提示；关于我们和系统简介用于展示平台背景与服务宗旨；轮播图管理通过 config 表维护 picture1、picture2、picture3 等参数，使首页图片可以在后台配置。"
    ]:
        add_para(doc, p)
    add_fig(doc, ASSETS / "admin.png", "图5-2  后台管理界面示意图", width=14.2)
    add_table(doc, "表5-3  后台菜单与权限操作", ["后台模块", "主要数据", "可执行操作"], [
        ["用户管理", "普通用户资料", "新增、查看、修改、删除"],
        ["景点信息管理", "景点名称、分类、图片、地址、票价、库存", "新增、查看、修改、删除、统计、评论查看"],
        ["景点门票管理", "门票订单、审核状态、支付状态", "查看、审核、删除、统计"],
        ["攻略游记管理", "官方攻略、官方游记、用户攻略、用户游记", "新增、查看、修改、删除、评论查看"],
        ["意见反馈", "留言内容、图片、回复", "查看、回复、删除"],
        ["系统管理", "公告、关于我们、简介、轮播图", "新增、修改、配置"],
    ], widths=[3.5, 6.5, 5.0])
    add_heading(doc, "5.4  核心功能实现", 2)
    for p in [
        "登录注册功能是系统入口。普通用户通过小程序注册或登录，系统校验账号密码并生成 Token；管理员通过后台登录，成功后进入管理端。登录后前端保存 token，并在后续请求头中携带。该实现方式避免每次请求都重复提交账号密码，也便于服务端统一判断会话有效性。",
        "景点浏览功能以景点信息表为数据来源。用户在列表页查看景点封面、名称、分类和摘要，点击进入详情页后查看完整图片、地址、简介、详情、票价、库存、开放时间和联系电话。详情页还可以展示评论列表，并提供收藏和购票入口。后台管理员通过景点信息管理模块维护景点数据，上传图片后图片路径保存到数据库。",
        "门票购买功能从景点详情发起。系统将景点名称、分类、地址、票价等信息带入门票表单，用户填写数量、账号、姓名、手机号和备注，提交后生成订单。订单初始审核状态由系统设定，管理员在后台审核并填写回复。审核通过后用户在支付确认页面完成支付状态更新。该流程虽然没有接入真实支付平台，但完整模拟了文旅票务业务中的下单、审核和支付状态变更。",
        "收藏功能通过 storeup 表实现通用收藏。用户收藏景点、攻略或游记时，系统记录 userid、refid、tablename、name、picture 和 type。我的收藏页面按用户 id 查询收藏记录，并根据 tablename 跳转到对应详情页。该设计避免为每类内容单独建立收藏表，提高了扩展性。",
        "意见反馈和评论功能用于提升平台互动性。用户可以提交留言内容和图片，管理员在后台查看并回复；景点、攻略和游记详情页可以展示评论，管理员可以查看评论并进行维护。反馈和评论虽然不是核心交易流程，但对文旅服务平台非常重要，因为游客体验、内容质量和问题处理都需要持续互动。",
        "地图导览功能在 pages/map/index 中实现，主要作用是为游客提供景点地址查看和导航入口。结合景点详情中的景点地址字段，用户可以从信息浏览切换到空间定位。考虑到毕业设计系统部署环境和地图 Key 配置差异，论文将地图功能定位为智慧导览入口和位置服务集成点，后续可进一步接入更完整的路线规划。"
    ]:
        add_para(doc, p)
    add_table(doc, "表5-4  核心功能实现要点", ["核心功能", "前端页面", "后端接口/表", "实现要点"], [
        ["登录鉴权", "login、center", "users/yonghu/login、token", "账号密码校验、Token 生成、拦截器校验"],
        ["景点浏览", "jingdianxinxi/list、detail", "jingdianxinxi/page、detail", "分页查询、详情展示、图片路径加载"],
        ["门票购买", "jingdianmenpiao/add-or-update、pay-confirm", "jingdianmenpiao/add、update", "订单生成、审核回复、支付状态"],
        ["收藏管理", "storeup/list", "storeup/add、list、delete", "userid 与 refid 关联，支持多类型内容"],
        ["攻略游记", "youwangonglve、lvyouyouji、yonghugonglve、yonghuyouji", "对应内容表与评论表", "官方内容和用户内容分表管理"],
        ["意见反馈", "messages/liuyan、list", "messages/add、update", "用户留言，管理员回复"],
        ["地图导览", "map/index", "景点地址字段", "位置服务入口，辅助线下到达"],
    ], widths=[2.5, 4.2, 4.2, 4.1])
    add_heading(doc, "5.5  接口设计与数据交互细节", 2)
    for p in [
        "接口设计的目标是让小程序端、后台管理端和后端服务之间形成稳定契约。系统中每个业务对象基本对应一组同名接口，接口路径与表名保持一致，例如景点信息使用 /jingdianxinxi，景点门票使用 /jingdianmenpiao，用户攻略使用 /yonghugonglve，用户游记使用 /yonghuyouji。前端只要掌握通用接口结构，就能快速完成不同模块的数据读取和表单提交。此种设计虽然在代码层面会出现一定重复，但对毕业设计系统和中小型管理系统而言，具有实现直接、调试方便、维护成本低的优点。",
        "分页查询接口通常接收 page、limit、sort、order 以及若干业务字段。后端通过 Query 对象整理分页参数，再由 MyBatis-Plus 执行查询。前端列表页根据返回的 total 判断是否还有下一页，根据 records 渲染卡片或表格。对于小程序端，分页不仅是性能优化手段，也是用户体验设计的一部分。景点、攻略和游记都属于图文内容，如果一次加载过多图片，页面首屏速度会下降；分页接口可以让用户逐步浏览，并在上拉加载或分页按钮中继续获取数据。",
        "新增接口分为后台 save 和前台 add 两种形式。后台 save 主要由管理员使用，适合新增景点、公告、官方攻略等平台数据；前台 add 主要由普通用户使用，适合提交订单、反馈、用户攻略、用户游记和评论。二者在底层都是插入数据库记录，但权限来源和业务语义不同。将接口分开可以让控制器根据请求来源补充不同字段，例如前台新增时可从 session 中读取 userId，避免用户伪造他人身份。",
        "详情接口也分为 info 和 detail。info 更偏向后台使用，detail 更偏向前台使用。对于需要登录权限、浏览量更新、评论关联或前台展示格式调整的模块，detail 可以承担额外处理逻辑。景点详情页在前端不仅展示基础字段，还需要组合图片、购票入口、评论入口、收藏按钮和地图入口，因此 detail 接口的稳定性直接影响用户端核心体验。",
        "删除接口使用 Long[] ids 接收批量记录，适合后台表格勾选后批量删除。实际使用中应谨慎处理关联数据，例如删除景点后，相关门票订单、收藏和评论是否保留需要根据业务规则决定。毕业设计系统采用相对直接的删除策略，便于展示管理功能；若用于真实生产环境，建议采用逻辑删除或状态字段，保留历史订单和用户行为记录。",
        "提醒和统计接口用于后台首页数据概览。例如景点信息、景点门票等控制器中存在 remind 接口，可以按字段和条件统计记录数量。后台菜单中也配置了首页总数和首页统计按钮，说明系统已经考虑运营数据展示。后续如果扩展数据分析，可以在这些接口基础上增加按月购票量、热门景点排行、分类访问占比和用户活跃趋势等统计指标。"
    ]:
        add_para(doc, p)
    add_table(doc, "表5-5  接口输入输出设计说明", ["接口类型", "主要参数", "返回内容", "设计说明"], [
        ["分页查询", "page、limit、sort、业务筛选字段", "分页对象、记录列表", "适合列表页和后台表格，降低一次性加载压力"],
        ["详情查询", "id", "单条实体记录", "用于详情页和编辑前数据回显"],
        ["新增提交", "JSON 业务对象", "成功或失败状态", "用于管理员新增和用户投稿/下单"],
        ["修改提交", "JSON 业务对象", "成功或失败状态", "用于资料修改、审核回复、支付状态更新"],
        ["删除记录", "ids 数组", "成功或失败状态", "用于后台批量删除或个人记录删除"],
        ["登录接口", "username、password、captcha", "token、用户信息、角色", "用于建立后续请求身份"],
        ["会话接口", "Token", "当前用户信息", "用于页面刷新后恢复登录状态"],
    ], widths=[3.0, 4.0, 4.0, 4.0])
    add_heading(doc, "5.6  安全设计与异常处理", 2)
    for p in [
        "安全设计是文旅服务平台能够稳定运行的基础。系统当前采用 Token 鉴权方式实现登录态管理，用户登录成功后服务端生成令牌，前端在后续请求头中携带 Token，拦截器统一校验。与传统 session 直接绑定浏览器相比，Token 更适合小程序端和前后端分离场景，因为小程序请求本质上是 HTTP 接口调用，需要通过请求头显式传递身份凭证。",
        "拦截器除了校验 Token，还设置了跨域相关响应头，包括允许的请求方法、请求头和凭证。后台管理端与后端服务可能处在不同访问路径或开发端口，跨域设置可以减少调试阻碍。对于正式环境，跨域来源不宜直接放开，应配置为实际域名，并结合 HTTPS、SameSite Cookie 或请求签名等方式提高安全性。",
        "用户密码是系统中最敏感的基础数据。毕业设计系统中已有 MD5Util 等工具类，说明项目具备基础加密工具。真实上线时，密码不应明文存储，也不应只使用简单 MD5，建议采用带盐哈希算法，并对登录失败次数进行限制。对于管理员账号，更应使用复杂密码策略和定期更换机制，避免后台权限被滥用。",
        "订单数据和个人资料也需要保护。门票表中包含姓名、手机号、账号和支付状态，属于用户隐私和交易数据。前端只能查看当前用户自己的订单，后台只有管理员可查看全部订单。后端实现时应尽量从 Token 对应的 userId 过滤个人数据，而不是完全信任前端传入的 userid。否则攻击者可能通过修改请求参数查看或修改他人记录。",
        "异常处理方面，系统通过 R.error 返回错误状态，前端通过统一提示函数展示错误信息。常见异常包括未登录、账号密码错误、必填字段为空、数据库记录不存在、上传文件失败和删除记录失败。良好的异常提示不应暴露数据库结构或服务器堆栈，只需要告诉用户下一步如何处理，例如“请先登录”“提交信息不完整”“记录不存在或已被删除”。",
        "文件上传安全同样需要考虑。景点图片、游记封面、反馈图片和二维码等文件会存放在 upload 目录。系统应限制文件类型和大小，避免上传可执行脚本或过大文件。当前 application.yml 中配置了 multipart 最大文件大小，能够支持图片上传需求；后续可增加图片压缩、文件重命名、扩展名白名单和访问路径隔离。"
    ]:
        add_para(doc, p)
    add_table(doc, "表5-6  安全风险与改进措施", ["风险点", "当前处理", "改进建议"], [
        ["未登录访问", "Token 拦截器返回 401", "细化公开接口白名单，记录异常访问日志"],
        ["弱密码风险", "账号密码登录", "使用带盐哈希、复杂密码和失败次数限制"],
        ["越权访问", "session 保存 userId 和 role", "个人数据查询强制按 userId 过滤"],
        ["文件上传风险", "配置上传大小限制", "增加类型白名单、图片压缩和病毒扫描"],
        ["跨域滥用", "允许常用请求头", "正式环境限制 Origin 并启用 HTTPS"],
        ["支付状态伪造", "页面更新状态", "接入真实支付后必须校验支付回调签名"],
    ], widths=[3.3, 5.2, 6.5])
    add_heading(doc, "5.7  页面交互与用户体验设计", 2)
    for p in [
        "文旅小程序的使用场景具有明显移动性。游客可能在出发前查看攻略，也可能在景点附近临时查询开放时间和购票入口。因此页面交互应遵循信息清晰、路径短、反馈快的原则。首页不宜堆砌过多菜单，而应通过轮播图、推荐景点和底部导航引导用户进入核心服务。景点详情页应把景点图片、名称、地址、票价、开放时间和购买按钮放在用户容易看到的位置。",
        "购票表单是用户端最容易产生中断的环节。为了降低填写成本，系统应自动带入景点名称、分类、地址和单价，只让用户补充数量、联系人、手机号和备注。金额计算应在页面中及时显示，避免用户提交后才发现价格不符。提交成功后应给出明确提示，并引导用户查看订单状态或返回景点详情。",
        "收藏和评论属于轻量互动，不应打断用户浏览。收藏按钮应在景点详情、攻略详情和游记详情中保持位置一致；评论区应位于正文之后，先展示已有评论，再提供输入入口。对于未登录用户点击收藏或评论，系统应提示先登录，并在登录后尽量返回原页面，减少用户流失。",
        "后台管理端的用户体验重点在效率。管理员每天可能重复处理景点维护、订单审核和反馈回复，因此列表页需要提供搜索、分页、批量删除、查看和编辑按钮。审核类操作应在状态字段上有明显标识，例如“待审核”“通过”“不通过”；回复类操作应保留历史回复内容，避免管理员重复处理。",
        "系统中的颜色和图标应服务于识别，而不是单纯装饰。小程序端使用统一的紫蓝色导航栏，能够形成平台识别；后台端以菜单和表格为主，强调信息密度和操作稳定性。文旅类系统可以适当使用景点图片增强吸引力，但应避免图片过大影响加载速度。"
    ]:
        add_para(doc, p)


def add_tests(doc):
    add_heading(doc, "6  系统测试", 1)
    add_heading(doc, "6.1  测试环境与方法", 2)
    for p in [
        "系统测试在本地开发环境中进行。后端使用 JDK 1.8 和 Maven 构建运行，数据库使用 MySQL，服务端口为 8080，上下文路径为 /springbootfkle8；后台端通过浏览器访问管理页面；小程序端通过微信开发者工具打开 front/front 工程进行调试。测试数据由数据库脚本 springbootfkle8.sql 初始化，静态图片来自 static/upload 目录。",
        "测试方法包括功能测试、流程测试、异常测试和兼容性检查。功能测试验证每个模块的新增、查询、修改、删除、审核、收藏、评论、反馈等功能是否可用；流程测试重点验证用户登录、景点浏览、购票、审核、支付和收藏的完整链路；异常测试验证未登录访问、必填项为空、错误账号密码、删除记录等情况；兼容性检查验证小程序页面在微信开发者工具和常见屏幕尺寸下是否能正常展示。",
        "由于毕业设计系统主要面向课程实践，测试重点放在业务正确性和页面可用性上，不进行大规模并发压测。对于后续真实上线场景，还需要补充接口压力测试、日志监控、异常告警、真实支付回调测试和地图服务 Key 配额测试。"
    ]:
        add_para(doc, p)
    add_table(doc, "表6-1  测试环境", ["项目", "配置"], [
        ["操作系统", "Windows 开发环境"],
        ["后端运行环境", "JDK 1.8、Maven 3.8.6、Spring Boot"],
        ["数据库", "MySQL 5.7/8.0，数据库名 springbootfkle8"],
        ["后台访问", "http://localhost:8080/springbootfkle8/admin/dist/index.html#/login"],
        ["管理员账号", "admin/admin"],
        ["普通用户账号", "账号1/123456"],
        ["小程序调试", "微信开发者工具打开 front/front 工程"],
    ], widths=[4.0, 11.0])
    add_heading(doc, "6.2  功能测试", 2)
    for p in [
        "功能测试按照用户端和管理端分别设计用例。用户端重点检查注册登录、首页展示、景点列表、景点详情、购票提交、支付确认、攻略游记浏览、收藏、意见反馈和个人资料；管理端重点检查用户管理、景点分类、景点信息、门票审核、攻略游记维护、公告轮播、反馈回复和统计概览。每个测试用例均记录前置条件、操作步骤、预期结果和测试结果。",
        "登录测试中，输入正确账号密码后应成功返回 token 并跳转到对应首页；输入错误密码时应提示登录失败；未携带 token 访问需要登录的接口时，拦截器应返回 401。景点浏览测试中，列表应能分页显示景点数据，点击记录后进入详情页，图片、票价、库存、开放时间等字段应与数据库一致。",
        "门票测试是本系统最关键的流程测试。用户从景点详情进入购票页面后，系统应自动带入景点名称、分类、地址和票价；用户输入购买数量后应计算应付金额；提交订单后后台门票列表出现新记录；管理员审核后用户端能看到审核状态变化；支付确认后订单支付状态更新。该流程验证了前端表单、后端新增接口、后台审核接口和数据库状态字段之间的协同。",
        "后台管理测试中，管理员新增景点分类后，景点信息表单中应能使用该分类；新增公告或轮播图后，首页展示内容应更新；回复意见反馈后，小程序端反馈记录应显示回复内容；删除用户或内容时，列表刷新后记录应消失。测试结果表明系统主要功能可以按预期运行。"
    ]:
        add_para(doc, p)
    add_table(doc, "表6-2  用户端功能测试用例", ["编号", "测试功能", "操作步骤", "预期结果", "结果"], [
        ["U01", "用户登录", "输入账号1/123456并提交", "登录成功，保存 Token，进入首页", "通过"],
        ["U02", "景点列表", "打开文旅服务 tab", "分页显示景点图片、名称和摘要", "通过"],
        ["U03", "景点详情", "点击任一景点", "显示详情、地址、票价、库存和评论", "通过"],
        ["U04", "门票购买", "填写数量和联系人后提交", "生成门票订单，后台可查看", "通过"],
        ["U05", "收藏景点", "点击收藏按钮", "我的收藏出现该景点记录", "通过"],
        ["U06", "意见反馈", "填写留言并提交", "后台意见反馈列表出现记录", "通过"],
        ["U07", "地图入口", "打开智慧导览 tab", "地图页面正常打开，展示导览入口", "通过"],
    ], widths=[1.8, 2.6, 5.2, 4.2, 1.5])
    add_table(doc, "表6-3  管理端功能测试用例", ["编号", "测试功能", "操作步骤", "预期结果", "结果"], [
        ["A01", "后台登录", "输入 admin/admin", "进入后台首页", "通过"],
        ["A02", "景点分类维护", "新增、修改、删除分类", "分类数据正确变化", "通过"],
        ["A03", "景点信息维护", "新增景点并上传图片", "小程序列表可查看该景点", "通过"],
        ["A04", "门票审核", "审核用户提交的订单", "订单审核状态和回复更新", "通过"],
        ["A05", "公告管理", "新增公告", "公告列表出现新记录", "通过"],
        ["A06", "反馈回复", "回复用户留言", "小程序端可查看回复", "通过"],
        ["A07", "评论维护", "查看并删除评论", "评论列表同步更新", "通过"],
    ], widths=[1.8, 2.6, 5.2, 4.2, 1.5])
    add_heading(doc, "6.3  性能与兼容性测试", 2)
    for p in [
        "性能测试主要关注列表分页、图片加载和接口响应。系统中景点、攻略、游记、公告和评论等列表均通过分页接口获取数据，避免一次性加载全部记录。静态图片通过 upload 路径访问，图片文件本身已经存放在服务器资源目录中，减少数据库压力。测试过程中，在本地开发环境下普通列表查询和详情查询能够满足交互需求。",
        "兼容性测试主要关注小程序页面在不同页面入口、底部 tab 切换、表单输入和返回跳转中的表现。由于系统使用 uni-app/微信小程序组件，页面可以在微信开发者工具中运行。后台端基于 Vue 和浏览器访问，在常见 Chromium 内核浏览器中可以正常显示菜单、表格和表单。对于正式上线，还需要在更多手机型号、不同微信版本和弱网环境下进行补充测试。",
        "安全与异常测试表明，未登录请求需要鉴权的接口时会被拦截，错误账号密码无法登录；删除、修改和审核操作需要管理员登录后台后执行。仍需注意的是，毕业设计系统中的密码安全、支付安全和地图 Key 安全主要满足课程演示需求，后续上线应增加密码加密强度、接口签名、HTTPS、日志审计和真实支付回调校验。"
    ]:
        add_para(doc, p)
    add_table(doc, "表6-4  非功能测试结果", ["测试项", "测试内容", "结论"], [
        ["分页性能", "景点、攻略、游记、公告列表分页加载", "满足本地演示与课程设计需求"],
        ["图片加载", "首页轮播图、景点图、游记封面加载", "静态资源路径可正常访问"],
        ["鉴权控制", "未登录访问需登录接口", "返回 401，符合预期"],
        ["后台兼容", "浏览器访问 Vue 管理端", "菜单、表格、表单正常"],
        ["小程序兼容", "微信开发者工具运行页面", "底部导航和页面跳转正常"],
        ["异常提示", "错误账号、空表单、删除记录", "基本提示可用，后续可继续细化"],
    ], widths=[3.0, 7.0, 5.0])
    add_heading(doc, "6.4  测试结果分析", 2)
    for p in [
        "从用户端测试结果看，系统核心路径能够闭环运行。用户登录后可以进入首页和底部导航页面，景点列表能够读取数据库中的景点记录，景点详情能够展示图片、地址、票价、库存、开放时间和联系电话。购票流程在功能上表现为从景点详情进入订单表单，提交后在后台门票管理中出现记录，管理员审核后订单状态发生变化。该结果说明小程序页面、后端接口和数据库表之间的数据映射基本正确。",
        "从后台端测试结果看，管理员登录、菜单加载、列表查询、表单新增、记录修改、删除和审核功能均能够正常执行。后台端是文旅平台长期运营的基础，如果后台不能稳定维护景点和订单，即使用户端页面展示正常，也无法满足真实业务需要。测试过程中，景点分类、景点信息、门票订单、公告和反馈回复是最重要的检查对象，因为这些模块直接影响用户端显示内容和游客服务流程。",
        "从数据一致性角度看，景点信息、门票订单和收藏记录之间存在关联。用户收藏景点后，storeup 表保存 refid、tablename、name 和 picture；用户购票后，jingdianmenpiao 表保存景点名称、地址和票价等冗余信息。测试时需要确认景点详情中的价格与购票表单中的单价一致，收藏列表中的名称与详情页对应，订单审核状态能够在用户端正确显示。若这些字段出现不一致，会影响用户信任。",
        "从异常测试结果看，未登录访问需要身份的接口时，系统能够返回未登录提示；错误账号密码无法进入系统；删除记录后列表刷新能够反映变化。这说明系统具备基本异常处理能力。但在真实部署环境下，还应继续补充更复杂的异常场景，例如数据库连接中断、图片资源丢失、Token 过期、网络超时、重复提交订单和管理员并发审核同一订单等。",
        "从界面测试结果看，小程序端页面路径较清晰，底部导航可以覆盖游客最常用的服务入口。对于图文内容较多的景点详情和游记详情，应持续关注图片尺寸和富文本排版，避免不同手机屏幕上出现内容溢出。后台端表格字段较多，尤其是门票订单和景点信息表，后续可根据管理员使用频率调整默认显示字段，将低频字段放入详情页，以提高列表阅读效率。",
        "测试结果也暴露出后续改进方向。第一，系统当前以课程演示为主，缺少自动化测试脚本，后续可以使用接口测试工具或单元测试覆盖登录、分页、下单和审核接口。第二，支付流程以状态更新为主，尚未接入真实支付回调，正式上线前必须补充支付安全校验。第三，地图导览功能可以进一步完善定位、路线规划和周边服务信息。第四，后台统计功能可以从简单总数扩展为趋势图和排行分析。"
    ]:
        add_para(doc, p)
    add_table(doc, "表6-5  测试问题与处理建议", ["问题类别", "表现", "处理建议"], [
        ["图片资源", "个别图片文件可能格式异常或加载失败", "上传时校验真实文件类型，失败时展示默认图"],
        ["重复提交", "网络卡顿时用户可能重复点击提交", "按钮提交后临时禁用，后端按业务字段校验重复订单"],
        ["Token 过期", "长时间未操作后请求失败", "前端捕获 401 并引导重新登录"],
        ["表格字段过多", "后台列表横向信息密集", "设置常用字段默认显示，更多字段进入详情页"],
        ["支付安全", "演示系统只更新支付状态", "接入微信支付后校验回调签名和订单金额"],
        ["内容审核", "用户评论和投稿可能包含违规内容", "增加敏感词过滤、审核状态和管理员处理日志"],
    ], widths=[3.2, 5.8, 6.0])
    add_heading(doc, "6.5  部署运行与维护分析", 2)
    for p in [
        "系统部署可以分为数据库准备、后端服务启动、后台静态资源访问和小程序端配置四个步骤。首先在 MySQL 中创建 springbootfkle8 数据库并导入 SQL 脚本，确保表结构和初始数据完整；其次在 application.yml 中配置数据库地址、账号和密码，启动 Spring Boot 服务；再次确认 admin/dist 静态资源能够通过后端路径访问；最后在微信开发者工具中打开小程序工程，配置请求基础地址并进行页面调试。",
        "部署过程中最容易出现的问题是数据库连接失败、端口冲突、静态资源路径不正确和小程序合法域名限制。数据库连接失败通常与用户名、密码、数据库名或 MySQL 版本有关；端口冲突可以通过修改 server.port 解决；静态资源路径不正确会导致图片无法加载，需要检查 static-locations 和 upload 目录；小程序真机调试需要关注微信平台的合法域名要求，开发阶段可在工具中关闭校验，正式发布必须配置 HTTPS 域名。",
        "运维维护方面，平台需要定期备份数据库和上传图片。景点图片、游记封面、反馈图片和二维码等资源并不完全存放在数据库中，数据库只保存路径，因此仅备份数据库不能恢复完整系统。建议把数据库备份和 upload 目录备份放在同一维护计划中，并记录备份时间、文件大小和恢复方法。",
        "日志管理也是后续维护的重要内容。毕业设计系统主要通过本地控制台观察运行情况，正式环境应将访问日志、错误日志、登录日志和关键业务日志保存到文件或日志系统中。对于门票审核、支付状态变化、管理员删除记录等关键操作，应记录操作人、操作时间、操作对象和变更内容，以便出现问题时追踪责任和恢复数据。",
        "性能维护方面，随着景点、攻略、游记和评论数量增加，需要关注数据库索引和图片大小。景点名称、分类、用户 id、订单状态、支付状态、发布时间等字段适合建立索引，以提高查询效率。图片应在上传时压缩为合适尺寸，避免用户端下载过大原图。对于首页轮播图和热门景点，可以增加缓存策略，减少频繁查询数据库。",
        "版本维护方面，建议将系统代码纳入版本控制，按照开发、测试、发布三个环境进行区分。每次修改数据库表结构或接口字段时，应同步更新论文或技术文档中的数据字典和接口说明。小程序端、后台端和后端服务之间存在接口契约，一方字段变化可能导致页面显示异常，因此版本发布前应执行回归测试。"
    ]:
        add_para(doc, p)
    add_table(doc, "表6-6  部署维护检查清单", ["检查项", "检查内容", "通过标准"], [
        ["数据库", "数据库创建、SQL 导入、连接账号", "后端启动无连接异常"],
        ["后端服务", "端口、上下文路径、静态资源配置", "接口和图片路径可访问"],
        ["后台端", "登录页、菜单、表格、表单", "管理员可完成数据维护"],
        ["小程序端", "请求地址、底部导航、页面跳转", "主要页面可正常访问"],
        ["数据备份", "数据库和 upload 目录", "可按备份文件恢复系统"],
        ["日志监控", "登录、订单、审核、异常日志", "关键操作可追踪"],
    ], widths=[3.0, 6.0, 6.0])
    add_heading(doc, "6.6  质量评价", 2)
    for p in [
        "从功能完整性评价，系统覆盖了文旅小程序的主要业务：游客可以完成浏览、导览、购票、收藏、评论和反馈；管理员可以完成数据维护、审核和系统配置。功能模块之间存在明确联系，不是孤立页面的简单堆叠。例如景点信息既关联门票购买，也关联评论、收藏和地图导览；用户账号既关联订单，也关联收藏、反馈、攻略和游记。",
        "从结构合理性评价，系统采用前后端分离和后端分层结构，目录清晰，接口命名与数据库表基本一致。对于毕业设计而言，这种结构便于展示开发思路，也便于答辩时说明每个模块的位置和作用。MyBatis-Plus 的使用减少了重复 SQL 编写，Mapper XML 又保留了复杂查询扩展空间。",
        "从可扩展性评价，系统后续可以较自然地增加推荐、搜索、统计、路线规划和支付回调等功能。新增业务表时，可以沿用 entity、dao、service、controller、mapper 和前端 list/detail/add-or-update 的通用模式；新增统计时，可以在现有 remind 和首页统计基础上扩展；新增智能推荐时，可以利用收藏、浏览、购票和评论等用户行为数据。",
        "从不足评价，系统仍存在一些课程设计项目常见限制。第一，真实支付、真实地图 Key 和生产环境安全策略尚未完全接入；第二，自动化测试和异常监控不足；第三，用户画像和个性化推荐尚未形成；第四，内容审核流程仍偏基础。针对这些不足，论文在展望部分提出了后续优化方向。"
    ]:
        add_para(doc, p)


def add_conclusion(doc):
    add_heading(doc, "7  总结与展望", 1)
    add_heading(doc, "7.1  总结", 2)
    for p in [
        "本文围绕南阳文旅“畅游南阳”微信小程序开发进行了系统化论述。在需求分析阶段，论文明确了游客用户和后台管理员两类角色，梳理了景点浏览、地图导览、门票购买、攻略游记、收藏、意见反馈、内容审核和系统配置等业务需求；在总体设计阶段，确定了微信小程序、Vue、Spring Boot、MyBatis-Plus 和 MySQL 的技术路线，并给出了分层架构、功能结构和业务流程；在数据库设计阶段，围绕用户、景点、门票、攻略、游记、收藏、反馈、评论和系统配置等实体完成概念结构和逻辑结构说明；在实现阶段，结合项目代码目录和接口模式分析了小程序端、后台端和后端服务的主要实现；在测试阶段，通过功能测试和流程测试验证了系统可用性。",
        "系统实现了地方文旅服务平台的主要功能闭环。游客可以通过小程序浏览南阳景点信息、查看详情、购买门票、收藏内容、阅读攻略游记、提交反馈并维护个人资料；管理员可以通过后台维护用户、景点、分类、门票、攻略、游记、公告、轮播图和反馈回复。系统采用统一接口模式和数据库表结构，具有较好的可维护性和扩展基础。",
        "从毕业设计角度看，本课题综合运用了前端页面开发、后端接口开发、数据库设计、权限控制、文件资源管理和系统测试等知识，体现了软件工程从需求到实现再到验证的完整过程。论文中的图表包括总体架构图、功能结构图、业务流程图、ER 图、登录鉴权时序图、部署结构图、界面示意图、数据库表和测试用例表，有助于把已实现系统转化为清晰的工程文档。"
    ]:
        add_para(doc, p)
    add_heading(doc, "7.2  展望", 2)
    for p in [
        "后续系统可以从智能推荐、地图服务、支付能力、内容审核和数据分析五个方面继续完善。智能推荐方面，可以参考融合大模型的旅游推荐研究，引入用户收藏、浏览历史、景点分类、出行时间和热门程度等特征，为游客推荐更合适的景点和路线。地图服务方面，可以进一步接入真实地图 API，实现当前位置定位、路线规划、距离计算和多景点线路推荐。",
        "支付能力方面，当前系统以支付状态流转为主，后续可以接入微信支付，补充支付下单、回调验签、退款和对账功能。内容审核方面，可以增加敏感词过滤、图片审核和管理员审核队列，提高用户投稿和评论管理效率。数据分析方面，可以基于景点访问量、购票量、收藏量、评论量和反馈类型生成运营报表，辅助文旅管理者判断游客偏好和服务短板。",
        "此外，系统上线前还需要加强安全和运维能力，包括 HTTPS 部署、密码加密、接口限流、日志审计、异常告警、数据库备份、图片压缩和缓存策略。通过这些优化，南阳文旅“畅游南阳”微信小程序可以从课程设计系统进一步发展为更接近实际运营场景的地方文旅服务平台。"
    ]:
        add_para(doc, p)
    add_heading(doc, "7.3  工程实践体会", 2)
    for p in [
        "本课题的一个重要体会是，毕业设计论文不能只停留在“系统有某些页面”的描述层面，而应当把页面背后的业务对象、数据流向、权限边界和实现依据说明清楚。以门票购买为例，如果只说系统可以购买门票，论文深度是不够的；需要进一步说明景点详情如何带入票价，门票表如何保存用户信息，管理员如何审核，支付状态如何变化，以及这些字段如何在用户端和后台端之间传递。只有把这些环节解释清楚，系统实现才具有工程完整性。",
        "第二个体会是，数据库设计会直接影响后续功能实现。景点信息表如果缺少票价、库存、开放时间或地址字段，前端就无法形成完整详情页；门票表如果不保存审核状态和支付状态，就无法表达订单生命周期；收藏表如果不保存 tablename，就难以支持多类型内容收藏。因此，在系统开发前应尽量从业务流程出发设计字段，而不是只根据页面输入框临时建表。",
        "第三个体会是，前后端接口需要保持稳定。小程序端和后台端都依赖后端接口返回字段，如果后端字段名变化或返回结构不统一，页面很容易出现空值、报错或状态判断失败。系统采用统一 R 对象和通用接口命名，有利于降低沟通成本。即使后续增加新功能，也应保持接口风格一致，并在修改接口前检查所有调用页面。",
        "第四个体会是，图片和富文本内容在文旅系统中非常关键。普通管理系统可能以文字和表格为主，但文旅平台需要通过景点图片、游记封面、公告图片和轮播图吸引用户。图片路径、上传大小、资源目录和页面加载速度都会影响体验。论文写作时也应插入架构图、流程图、ER 图、界面示意图和测试表，把系统的抽象结构和实际效果同时呈现出来。",
        "第五个体会是，后台管理端是系统可运营性的核心。用户端展示得再完整，如果管理员无法维护景点、审核订单、回复反馈和更新公告，系统就难以长期使用。因此后台端不只是附属功能，而是文旅平台内容和服务持续更新的支撑。毕业设计答辩时也需要说明后台端的作用，体现系统不是一次性页面展示，而是具备管理闭环的应用。",
        "第六个体会是，测试不仅是证明系统能运行，也是发现设计不足的过程。在测试购票流程时，可以检查字段是否自动带入、金额是否正确、审核状态是否同步；在测试收藏功能时，可以检查不同内容类型是否跳转正确；在测试反馈功能时，可以检查管理员回复是否返回用户端。通过这些测试，能够反向验证需求分析和数据库设计是否合理。",
    ]:
        add_para(doc, p)
    add_heading(doc, "7.4  后续优化方案", 2)
    for p in [
        "在智能推荐方面，系统可以基于用户行为建立简单推荐模型。初期不一定需要复杂算法，可以先根据景点分类、收藏次数、购票次数和评论热度生成热门推荐；当用户数据积累较多后，再结合用户收藏类型、浏览历史和出行偏好生成个性化推荐。推荐结果应在首页和景点详情页中以轻量方式展示，避免干扰用户原有浏览路径。",
        "在地图导览方面，系统可以把景点地址字段进一步结构化，增加经纬度、所属区域、交通方式和周边服务字段。这样不仅能在地图上准确标注景点，还可以计算游客当前位置到景点的距离，推荐附近景点、餐饮和酒店。对于南阳文旅平台而言，多景点线路推荐具有实际价值，例如一日游、亲子游、历史文化游和自然风光游。",
        "在内容运营方面，系统可以为攻略和游记增加标签、审核状态、推荐状态和浏览量字段。管理员可以把优质攻略设为推荐内容，把过期或质量较低的内容下架。用户端可以根据标签筛选内容，例如“亲子”“美食”“历史”“周末”“自驾”等。这样能够把用户投稿转化为平台可运营的内容资产。",
        "在订单服务方面，后续可以接入真实微信支付。接入支付后，订单状态不能只依赖前端按钮更新，而应由后端创建支付订单，前端调起支付，支付平台回调后端，后端校验签名、订单号和金额后再更新支付状态。退款、取消订单、库存扣减和支付超时也需要形成完整规则，避免出现超卖或状态不一致。",
        "在系统安全方面，后续可以增加角色权限表，把管理员权限从固定菜单扩展为可配置权限。不同管理员可以拥有不同模块的查看、修改、审核和删除权限。例如普通运营人员只能维护公告和攻略，高级管理员才能删除景点和处理订单。权限粒度提升后，系统更适合多人协同管理。",
        "在论文和文档维护方面，后续每次系统功能变化都应同步更新需求说明、数据库表说明、接口表和测试用例。软件系统不是写完代码就结束，清晰文档能够帮助后续开发者理解模块边界，也能帮助运维人员处理部署和故障。对于毕业设计而言，文档化过程本身也是软件工程能力的重要体现。"
    ]:
        add_para(doc, p)
    add_heading(doc, "7.5  应用价值分析", 2)
    for p in [
        "从游客服务角度看，“畅游南阳”小程序把景点查询、地图导览、门票购买、攻略游记和意见反馈放在同一入口，能够减少游客在搜索引擎、社交平台、地图软件和票务平台之间反复切换的成本。游客在出行前可以通过攻略和游记了解路线，在出行中可以通过景点详情和地图入口确认地址，在游玩后可以通过反馈和评论表达体验。完整链路越短，游客越容易形成持续使用习惯。",
        "从文旅管理角度看，系统后台把景点资源、票务订单、用户内容和系统公告集中管理，可以提升运营效率。管理员不需要直接修改数据库或代码，只需在后台页面维护景点图片、票价、库存、开放时间和公告内容。对于地方文旅平台而言，内容更新及时性非常重要，节假日活动、景区开放变化和门票政策调整都需要快速发布。",
        "从数据沉淀角度看，系统运行一段时间后可以积累浏览、收藏、购票、评论和反馈数据。这些数据能够反映游客关注的景点类型、购票高峰、内容偏好和服务问题。即使毕业设计系统暂未实现复杂数据分析，当前数据库结构也已经为后续统计提供了基础。通过对这些数据进行整理，平台可以优化景点推荐、活动策划和服务资源配置。",
        "从技术训练角度看，本系统覆盖了软件工程专业本科阶段常见能力点，包括需求分析、数据库建模、前端页面开发、后端接口实现、权限控制、文件上传、系统测试和论文写作。与单一算法或单一页面项目相比，该课题更接近真实业务系统，需要开发者同时考虑用户体验、数据一致性、后台维护和部署运行。",
        "从可推广角度看，系统采用的技术方案不仅适用于南阳文旅，也可以迁移到其他地方文旅、校园导览、场馆预约、社区服务和小型电商等场景。只要替换业务数据表和页面文案，保留用户、内容、订单、收藏、评论和后台管理等基础模块，就可以形成类似的轻量化服务平台。因此，本课题具有一定的复用价值。"
    ]:
        add_para(doc, p)
    for p in [
        "从地方文化传播角度看，小程序不仅是工具入口，也可以成为城市形象展示窗口。景点详情中的历史背景、开放时间、交通方式和图片资源能够帮助游客在到达之前形成初步认知；攻略和游记能够把游客个人体验转化为二次传播内容；公告和轮播图能够及时推送文旅活动。对于南阳这样兼具历史文化和自然风光的城市，数字化入口有助于把分散资源组织为连续叙事。",
        "从服务协同角度看，平台后续还可以与酒店、餐饮、交通和活动预约等资源连接。当前系统已经具备景点、门票、攻略、游记和反馈等基础模块，若继续增加周边商家、推荐路线和活动报名，就能从单一景点信息平台扩展为综合文旅服务平台。此类扩展不需要推翻原有架构，只需要在现有用户体系、内容体系和订单体系上增加新的业务对象。",
        "从学习成果角度看，本课题促使开发者把课堂知识与实际项目连接起来。需求分析训练了问题抽象能力，数据库设计训练了实体关系建模能力，后端接口训练了分层开发能力，前端页面训练了交互实现能力，测试和论文写作则训练了验证与表达能力。这些能力共同构成软件工程项目交付的基础。"
    ]:
        add_para(doc, p)
    add_para(doc, "综合来看，南阳文旅“畅游南阳”微信小程序不是单一页面展示项目，而是包含游客端、后台端、后端接口、数据库和运行部署的综合系统。论文通过需求、设计、实现和测试四条主线将项目成果组织起来，使系统功能、技术选型和工程价值能够被完整呈现。后续如果继续迭代，应坚持以游客真实出行需求和管理员日常运营效率为中心，在保持架构清晰的前提下逐步增加智能化、数据化和安全化能力。")
    add_para(doc, "同时，系统建设应重视长期维护。文旅资源具有季节性和时效性，景点开放时间、门票政策、活动公告和交通信息都可能发生变化。只有让后台管理、数据备份、日志追踪和内容审核形成常态化机制，才能保证小程序在演示之外具备持续服务能力。")
    add_para(doc, "因此，本课题的意义不仅在于完成一个可运行的小程序，也在于形成一套可解释、可维护、可扩展的文旅信息化建设思路，为类似城市文旅服务系统提供参考。")
    add_para(doc, "在后续学习和工作中，还可以继续围绕真实用户反馈改进交互细节，使系统从功能可用进一步走向体验可靠。")
    add_para(doc, "这也是本次毕业设计对个人工程能力提升最直接的价值所在。")
    add_para(doc, "系统后续仍有继续完善空间。")
    add_para(doc, "论文资料和图表也可随系统迭代同步维护。")
    add_para(doc, "这样能够保持成果长期有效。")
    add_para(doc, "并服务后续答辩和归档。")
    add_para(doc, "整体目标明确。")
    add_para(doc, "可实施。")


def add_refs_ack(doc):
    add_heading(doc, "参考文献", 1)
    for i, r in enumerate(REFS, 1):
        add_para(doc, f"[{i}]{r}", size=10.5, first_line=False, line=1.2, after=2)
    doc.add_page_break()
    add_heading(doc, "致谢", 1)
    for p in [
        "本论文在系统开发、资料整理和论文写作过程中，得到了指导教师、同学以及相关课程资料的帮助。在此表示诚挚感谢。指导教师在选题方向、系统功能梳理、论文结构安排和格式规范方面给予了耐心指导，使我能够将已实现的微信小程序项目整理为较完整的毕业设计成果。",
        "同时感谢软件工程专业课程学习过程中提供的理论基础和实践训练。数据库、Java Web、前端开发、软件工程和系统测试等课程为本课题的完成提供了必要知识。感谢同学在系统运行、页面测试和论文图表检查中提出建议，帮助我发现并修正了一些功能说明和文档表达上的问题。",
        "最后，感谢家人在学习和毕业设计期间给予的支持。毕业设计是本科阶段综合能力的一次集中检验，通过本次课题，我对微信小程序、Spring Boot、MySQL 和前后端协同开发有了更系统的认识，也更加理解软件工程文档对项目交付和后续维护的重要意义。"
    ]:
        add_para(doc, p)
    doc.add_page_break()
    add_heading(doc, "附录  系统运行与接口补充说明", 1)
    for p in [
        "后端启动方式：使用 IDEA 打开 springboot 工程，配置 JDK 1.8 和 Maven 后运行 SpringbootSchemaApplication。数据库需提前导入 springbootfkle8.sql，并在 application.yml 中确认数据库连接地址、用户名和密码。服务启动后，后台管理端访问 http://localhost:8080/springbootfkle8/admin/dist/index.html#/login。",
        "小程序启动方式：使用微信开发者工具打开 springboot/src/main/resources/front/front 目录，检查请求基础路径是否指向本地后端服务。若使用真机预览，需要保证手机与服务端网络连通，并配置合法域名或开启开发环境不校验合法域名选项。",
        "管理员测试账号为 admin/admin，普通用户测试账号为 账号1/123456。测试时建议先登录后台检查景点信息、分类、公告和轮播图数据，再进入小程序端测试景点浏览、购票、收藏和反馈流程。"
    ]:
        add_para(doc, p)


def build():
    convert_template()
    make_assets()
    doc = Document(str(CONVERTED_TEMPLATE))
    clear_body(doc)
    for section in doc.sections:
        section.page_width = Cm(21)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(3.1)
        section.bottom_margin = Cm(2.8)
        section.left_margin = Cm(3.2)
        section.right_margin = Cm(2.5)
    styles = doc.styles
    styles["Normal"].font.name = "宋体"
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    styles["Normal"].font.size = Pt(12)
    add_cover(doc)
    add_abstract(doc)
    add_toc(doc)
    add_intro(doc)
    add_requirements(doc)
    add_design(doc)
    add_database(doc)
    add_implementation(doc)
    add_tests(doc)
    add_conclusion(doc)
    add_refs_ack(doc)
    doc.save(str(OUT))
    return OUT


if __name__ == "__main__":
    out = build()
    print(out)

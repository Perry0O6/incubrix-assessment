"""Build Batch 3 YouTube Shorts production package (IB021-IB030) and batch_3_youtube_shorts.zip."""

from __future__ import annotations

import csv
import html
import io
import json
import shutil
import subprocess
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

WORK_ROOT = Path("/working_dir/c_50772c011ab3cd0f")
B3_ROOT = WORK_ROOT / "batch_3_youtube_shorts"
TMP_ROOT = Path("/tmp/incubrix_b3_build")
OUT_ZIP = WORK_ROOT / "artifacts/file_generation/ttl=63d/output/batch_3_youtube_shorts.zip"

BG_CANVAS = "#0F172A"
CARD_BG = "#1E293B"
INK_PRIMARY = "#F8FAFC"
INK_SECONDARY = "#CBD5E1"
INK_MUTED = "#94A3B8"
ACCENT_BLUE = "#3B82F6"
ACCENT_TEAL = "#14B8A6"
BORDER_SUBTLE = "#334155"
WHITE = "#FFFFFF"

CSV_COLUMNS = [
    "asset_id",
    "platform",
    "content_pillar",
    "format",
    "hook",
    "caption",
    "hashtags",
    "cta",
    "utm_link",
    "duration_seconds",
    "status",
    "verification_notes",
    "export_path",
    "source_path",
]


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    paths = [
        "/usr/share/fonts/opentype/inter/PlusJakartaSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/opentype/inter/PlusJakartaSans-Regular.ttf",
        "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
        if bold
        else "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
    ]
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size=size)
    return ImageFont.load_default()


def _wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_w: int) -> list[str]:
    words = text.split()
    if not words:
        return []
    out: list[str] = []
    cur = words[0]
    for w in words[1:]:
        trial = f"{cur} {w}"
        b = draw.textbbox((0, 0), trial, font=font)
        if (b[2] - b[0]) <= max_w:
            cur = trial
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    return out


def _format_srt(sec: float) -> str:
    ms = int(round(sec * 1000))
    h = ms // 3_600_000
    ms %= 3_600_000
    m = ms // 60_000
    ms %= 60_000
    s = ms // 1000
    rem = ms % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{rem:03d}"


def _write_svg_scene(path: Path, vid: str, scene_idx: int, time_range: str, pillar: str, headline: str, body: str, cta: str | None = None) -> None:
    w, h = 1080, 1920
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        f'  <rect width="{w}" height="{h}" fill="{BG_CANVAS}"/>',
        f'  <rect x="84" y="120" width="12" height="28" rx="4" fill="{ACCENT_BLUE}"/>',
        f'  <text x="110" y="142" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="22" font-weight="700" fill="{ACCENT_BLUE}">{html.escape(pillar.upper())}</text>',
        f'  <text x="{w - 84}" y="142" text-anchor="end" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="22" font-weight="600" fill="{INK_MUTED}">{html.escape(time_range)}</text>',
        f'  <text x="84" y="250" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="50" font-weight="700" fill="{INK_PRIMARY}">{html.escape(headline[:42])}</text>',
        f'  <rect x="84" y="340" width="{w - 168}" height="820" rx="28" fill="{CARD_BG}" stroke="{BORDER_SUBTLE}" stroke-width="2"/>',
        f'  <rect x="84" y="340" width="12" height="820" rx="6" fill="{ACCENT_TEAL if scene_idx % 2 == 0 else ACCENT_BLUE}"/>',
        f'  <text x="132" y="420" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="30" font-weight="500" fill="{INK_SECONDARY}">{html.escape(body[:56])}</text>',
    ]
    if cta:
        py = 1240
        parts.extend([
            f'  <rect x="84" y="{py}" width="{w - 168}" height="82" rx="18" fill="{ACCENT_BLUE}"/>',
            f'  <text x="{w // 2}" y="{py + 52}" text-anchor="middle" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="30" font-weight="700" fill="{WHITE}">{html.escape(cta)}</text>',
        ])
    fy = h - 220
    parts.extend([
        f'  <line x1="84" y1="{fy}" x2="{w - 84}" y2="{fy}" stroke="{BORDER_SUBTLE}" stroke-width="2"/>',
        f'  <circle cx="94" cy="{fy + 38}" r="8" fill="{ACCENT_BLUE}"/>',
        f'  <text x="114" y="{fy + 46}" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="26" font-weight="700" fill="{INK_PRIMARY}">IncuBrix</text>',
        f'  <text x="{w - 84}" y="{fy + 45}" text-anchor="end" font-family="Plus Jakarta Sans, Inter, sans-serif" font-size="22" font-weight="500" fill="{INK_MUTED}">{html.escape(vid)} - SHORTS DRAFT</text>',
        "</svg>",
    ])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def _render_preview_png(path: Path, vid: str, scene_idx: int, time_range: str, pillar: str, headline: str, body: str, points: list[str], cta: str | None = None) -> None:
    w, h = 1080, 1920
    img = Image.new("RGB", (w, h), BG_CANVAS)
    draw = ImageDraw.Draw(img)

    f_eye = _font(22, bold=True)
    f_time = _font(22, bold=True)
    f_head = _font(48, bold=True)
    f_body = _font(28, bold=False)
    f_pt = _font(27, bold=True)
    f_num = _font(22, bold=True)
    f_cta = _font(30, bold=True)
    f_brand = _font(26, bold=True)
    f_foot = _font(22, bold=False)

    # YouTube Shorts safe margins: top 120px, bottom 240px clear of UI overlays
    draw.rounded_rectangle([84, 120, 96, 148], radius=4, fill=ACCENT_BLUE)
    draw.text((110, 120), pillar.upper(), font=f_eye, fill=ACCENT_BLUE)
    tb = draw.textbbox((0, 0), time_range, font=f_time)
    draw.text((w - 84 - (tb[2] - tb[0]), 120), time_range, font=f_time, fill=INK_MUTED)

    hy = 196
    for hl in _wrap(draw, headline, f_head, w - 168)[:2]:
        draw.text((84, hy), hl, font=f_head, fill=INK_PRIMARY)
        hy += 58

    card_top = max(330, hy + 20)
    card_bot = 1170
    draw.rounded_rectangle([84, card_top, w - 84, card_bot], radius=26, fill=CARD_BG, outline=BORDER_SUBTLE, width=2)
    draw.rounded_rectangle([84, card_top, 96, card_bot], radius=6, fill=ACCENT_TEAL if scene_idx % 2 == 0 else ACCENT_BLUE)

    by = card_top + 38
    for bl in _wrap(draw, body, f_body, w - 256)[:2]:
        draw.text((128, by), bl, font=f_body, fill=INK_SECONDARY)
        by += 40

    by += 22
    for idx, pt in enumerate(points[:3], start=1):
        draw.rounded_rectangle([128, by, w - 128, by + 110], radius=16, fill=BG_CANVAS, outline=BORDER_SUBTLE, width=2)
        draw.ellipse([152, by + 32, 198, by + 78], fill=ACCENT_BLUE if idx % 2 == 1 else ACCENT_TEAL)
        nb = draw.textbbox((0, 0), f"0{idx}", font=f_num)
        draw.text((175 - (nb[2] - nb[0]) // 2, by + 42), f"0{idx}", font=f_num, fill=WHITE)
        for pl in _wrap(draw, pt, f_pt, w - 360)[:2]:
            draw.text((220, by + 38), pl, font=f_pt, fill=INK_PRIMARY)
        by += 132

    if cta:
        cy1 = 1230
        cy2 = 1316
        draw.rounded_rectangle([84, cy1, w - 84, cy2], radius=18, fill=ACCENT_BLUE)
        cb = draw.textbbox((0, 0), cta, font=f_cta)
        draw.text(((w - (cb[2] - cb[0])) // 2, cy1 + 22), cta, font=f_cta, fill=WHITE)

    fy = h - 220
    draw.line([(84, fy), (w - 84, fy)], fill=BORDER_SUBTLE, width=2)
    draw.ellipse([87, fy + 30, 103, fy + 46], fill=ACCENT_BLUE)
    draw.text((114, fy + 24), "IncuBrix", font=f_brand, fill=INK_PRIMARY)
    foot_txt = f"{vid} - SHORTS DRAFT"
    fb = draw.textbbox((0, 0), foot_txt, font=f_foot)
    draw.text((w - 84 - (fb[2] - fb[0]), fy + 27), foot_txt, font=f_foot, fill=INK_MUTED)

    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, format="PNG")


def _encode_short_mp4(vid: str, pillar: str, scenes: list[dict], preview_dir: Path, out_mp4: Path, tmp_dir: Path) -> None:
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True, exist_ok=True)
    preview_dir.mkdir(parents=True, exist_ok=True)

    total_dur = sum(s["dur"] for s in scenes)
    concat_lines: list[str] = []
    for idx, sc in enumerate(scenes, start=1):
        prev_png = preview_dir / f"scene_{idx:02d}.png"
        _render_preview_png(
            path=prev_png,
            vid=vid,
            scene_idx=idx,
            time_range=sc["time"],
            pillar=pillar,
            headline=sc["headline"],
            body=sc["body"],
            points=sc["points"],
            cta=sc.get("cta"),
        )
        concat_lines.append(f"file '{prev_png.resolve()}'")
        concat_lines.append(f"duration {sc['dur']}")
    concat_lines.append(f"file '{(preview_dir / f'scene_{len(scenes):02d}.png').resolve()}'")

    concat_path = tmp_dir / "concat.txt"
    concat_path.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(concat_path),
        "-f",
        "lavfi",
        "-i",
        f"anullsrc=r=44100:cl=stereo:d={total_dur}",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-r",
        "30",
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        "-t",
        str(total_dur),
        "-shortest",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def main() -> None:
    if B3_ROOT.exists():
        shutil.rmtree(B3_ROOT)
    for sub in ["content", "videos", "editable_sources", "exports"]:
        (B3_ROOT / sub).mkdir(parents=True, exist_ok=True)

    shorts = [
        {
            "id": "IB021",
            "pillar": "Creator Education",
            "format": "YouTube Short",
            "hook": "Why long YouTube videos need a topic map before you cut Shorts",
            "caption": "Why long YouTube videos need a topic map before you cut Shorts—so every clip stands on its own instead of feeling like an accidental leftover. [VERIFY BEFORE PUBLICATION] #YouTubeShorts #CreatorEducation #VideoEditing #ContentWorkflow #CreatorTips",
            "hashtags": "#YouTubeShorts #CreatorEducation #VideoEditing #ContentWorkflow #CreatorTips",
            "cta": "Subscribe for more Shorts",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Confirm workflow steps against observed product behavior; no fabricated metrics.",
            "scenes": [
                {"time": "00:00-00:08", "dur": 8, "headline": "Map topics before cutting Shorts", "body": "Random clip cuts lose context fast.", "points": ["Spot standalone ideas first", "Keep context clear on mobile", "Avoid abrupt mid-thought cuts"], "vo": "Why do long YouTube videos need a topic map before you cut Shorts?"},
                {"time": "00:08-00:18", "dur": 10, "headline": "Group moments by viewer intent", "body": "Each Short solves one clear idea.", "points": ["Define one takeaway per clip", "Pair with a direct opening line", "Check pacing under 60 seconds"], "vo": "Group moments by viewer intent so each Short delivers one clear takeaway in under a minute."},
                {"time": "00:18-00:26", "dur": 8, "headline": "Verify accuracy before posting", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["No invented stats or hype", "Check rights & disclosures", "Subscribe for more Shorts"], "vo": "Verify claims and rights before publishing, and subscribe for more practical Shorts tips.", "cta": "Subscribe for more Shorts"},
            ],
        },
        {
            "id": "IB022",
            "pillar": "Product Demonstrations",
            "format": "YouTube Short",
            "hook": "How a single source input turns into structured multi-format drafts",
            "caption": "How a single source input turns into structured multi-format drafts when steps are organized clearly. [REQUIRES REAL INCUBRIX SCREEN RECORDING] [VERIFY BEFORE PUBLICATION] #ProductDemo #YouTubeShorts #ContentEngine #CreatorTools #Workflow",
            "hashtags": "#ProductDemo #YouTubeShorts #ContentEngine #CreatorTools #Workflow",
            "cta": "Try the workflow",
            "ver_notes": "[REQUIRES REAL INCUBRIX SCREEN RECORDING] for any actual product UI capture; [VERIFY BEFORE PUBLICATION] for workflow claims.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "One input -> structured drafts", "body": "[REQUIRES REAL INCUBRIX SCREEN RECORDING]", "points": ["Start from one source file", "Extract usable topic sections", "Keep source links traceable"], "vo": "How does a single source input become structured drafts without starting from a blank page every time?"},
                {"time": "00:10-00:20", "dur": 10, "headline": "Tailor hooks and tracking links", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Match format to platform rules", "Add hook, caption & CTA", "Attach unique UTM tracking"], "vo": "Each draft gets a tailored hook, clear call to action, and unique tracking link."},
                {"time": "00:20-00:30", "dur": 10, "headline": "Review before marking ready", "body": "Quality checks protect trust.", "points": ["Flag unverified claims early", "Confirm rights & labels", "Try the workflow"], "vo": "Run quality checks before publishing, and try the workflow on your next project.", "cta": "Try the workflow"},
            ],
        },
        {
            "id": "IB023",
            "pillar": "Content Strategy & Growth",
            "format": "YouTube Short",
            "hook": "The difference between a Short hook and a long-form YouTube title",
            "caption": "The difference between a Short hook and a long-form YouTube title comes down to immediate feed momentum vs. search/browse clarity. [VERIFY BEFORE PUBLICATION] #ContentStrategy #YouTubeShorts #HookWriting #CreatorGrowth #ShortForm",
            "hashtags": "#ContentStrategy #YouTubeShorts #HookWriting #CreatorGrowth #ShortForm",
            "cta": "Save this for your next Short",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Educational framing only; no performance statistics claimed.",
            "scenes": [
                {"time": "00:00-00:09", "dur": 9, "headline": "Short hooks vs. video titles", "body": "Different jobs in the YouTube feed.", "points": ["Shorts hook within 1-3 seconds", "Long titles frame full episodes", "Avoid copy-pasting one line"], "vo": "The difference between a Short hook and a long-form YouTube title starts with how viewers scan."},
                {"time": "00:09-00:19", "dur": 10, "headline": "Lead with the immediate payoff", "body": "Keep opening words crisp.", "points": ["Name the tension right away", "Cut long background setup", "Stay honest to the clip"], "vo": "In a Short, lead with the immediate payoff or tension so viewers stay past the first three seconds."},
                {"time": "00:19-00:28", "dur": 9, "headline": "Save for your next script pass", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Test clear opening framing", "Keep claims grounded", "Save this for your next Short"], "vo": "Save this for your next Short script and keep your opening clear and honest.", "cta": "Save this for your next Short"},
            ],
        },
        {
            "id": "IB024",
            "pillar": "Workflow Transformation",
            "format": "YouTube Short",
            "hook": "Why small creator teams burn out when every post has no checklist",
            "caption": "Why small creator teams burn out when every post has no checklist—and how simple gates prevent last-minute rework. [VERIFY BEFORE PUBLICATION] #WorkflowTransformation #CreatorBurnout #ContentTeam #Productivity #YouTubeShorts",
            "hashtags": "#WorkflowTransformation #CreatorBurnout #ContentTeam #Productivity #YouTubeShorts",
            "cta": "Share with your editor",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Practical workflow observation; zero invented time-saving claims.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "Missing checklists cause rework", "body": "Catching errors late costs energy.", "points": ["Forgotten links or CTAs", "Unchecked rights or labels", "Repeated back-and-forth edits"], "vo": "Why do small creator teams burn out when every post relies on memory instead of a checklist?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Put clear checks before export", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Verify required fields first", "Check claim & rights status", "Keep export format consistent"], "vo": "A simple pre-export check catches missing links, rights gaps, and unverified claims early."},
                {"time": "00:22-00:32", "dur": 10, "headline": "Align with your editing partner", "body": "Shared standards save stress.", "points": ["Clear handoff notes", "No silent failures", "Share with your editor"], "vo": "Share this with your editor so everyone checks the same essentials before shipping.", "cta": "Share with your editor"},
            ],
        },
        {
            "id": "IB025",
            "pillar": "Social Proof & Community",
            "format": "YouTube Short",
            "hook": "What happens when you stop pretending every AI draft is finished?",
            "caption": "What happens when you stop pretending every AI draft is finished? You treat drafts as starting points and keep human judgment front and center. [VERIFY BEFORE PUBLICATION] #CreatorCommunity #EditorialJudgment #AIWorkflow #YouTubeShorts #HonestContent",
            "hashtags": "#CreatorCommunity #EditorialJudgment #AIWorkflow #YouTubeShorts #HonestContent",
            "cta": "Comment your rule below",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Editorial principle; no fake testimonials or customer outcomes.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "Drafts are starting points", "body": "Never treat a raw draft as final.", "points": ["Drafts speed up first structure", "Humans own accuracy & tone", "No shortcuts on truth"], "vo": "What happens when you stop pretending every draft is finished the moment it is generated?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Audit facts and voice together", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Check every product claim", "Confirm rights & disclosures", "Keep audience trust intact"], "vo": "You review accuracy, voice, and rights carefully so viewers get honest, useful content."},
                {"time": "00:22-00:32", "dur": 10, "headline": "What is your non-negotiable rule?", "body": "Join the creator conversation.", "points": ["Share what you check first", "Keep standards practical", "Comment your rule below"], "vo": "What is your non-negotiable check before publishing? Comment your rule below.", "cta": "Comment your rule below"},
            ],
        },
        {
            "id": "IB026",
            "pillar": "Creator Education",
            "format": "YouTube Short",
            "hook": "How to keep vertical Shorts readable on small phone screens",
            "caption": "How to keep vertical Shorts readable on small phone screens—margins, contrast, and concise lines make a real difference on mobile. [VERIFY BEFORE PUBLICATION] #MobileFirst #VideoDesign #YouTubeShorts #CreatorEducation #Subtitles",
            "hashtags": "#MobileFirst #VideoDesign #YouTubeShorts #CreatorEducation #Subtitles",
            "cta": "Bookmark this layout tip",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Layout and mobile readability guidance; no fabricated metrics.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "Design Shorts for small screens", "body": "Most viewers watch on phones.", "points": ["Keep generous outer margins", "Avoid cramped text walls", "Use high contrast colors"], "vo": "How do you keep vertical Shorts readable when most viewers watch on small phone screens?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Leave room for Shorts UI", "body": "Safe zones prevent clipping.", "points": ["Keep key text centered & clear", "Short caption lines read faster", "Check readability on mobile"], "vo": "Leave clean safe margins so key text and captions stay legible without crowding the frame."},
                {"time": "00:22-00:32", "dur": 10, "headline": "Keep visual layouts consistent", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Consistent type & palette", "Clear visual hierarchy", "Bookmark this layout tip"], "vo": "Bookmark this layout tip for your next vertical Short export.", "cta": "Bookmark this layout tip"},
            ],
        },
        {
            "id": "IB027",
            "pillar": "Product Demonstrations",
            "format": "YouTube Short",
            "hook": "Why deduplication matters when refreshing content from new inputs",
            "caption": "Why deduplication matters when refreshing content from new inputs—so repeat runs do not clutter your calendar with duplicates. [REQUIRES REAL INCUBRIX SCREEN RECORDING] [VERIFY BEFORE PUBLICATION] #ContentEngine #WorkflowAutomation #YouTubeShorts #IncuBrix #CreatorOps",
            "hashtags": "#ContentEngine #WorkflowAutomation #YouTubeShorts #IncuBrix #CreatorOps",
            "cta": "Explore IncuBrix",
            "ver_notes": "[REQUIRES REAL INCUBRIX SCREEN RECORDING] for live UI; [VERIFY BEFORE PUBLICATION] for workflow claims.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "Avoid duplicate calendar clutter", "body": "[REQUIRES REAL INCUBRIX SCREEN RECORDING]", "points": ["Repeated runs shouldn't double-post", "Preserve existing records safely", "Track what was already seen"], "vo": "Why does deduplication matter when you refresh content from new inputs?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Add new items without losing history", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Keep prior items intact", "Append genuinely new drafts", "Verify exports cleanly"], "vo": "A safe refresh adds genuinely new items while keeping your existing records intact."},
                {"time": "00:22-00:32", "dur": 10, "headline": "Clean data keeps teams moving", "body": "Fewer duplicates, less cleanup.", "points": ["Clearer calendar tracking", "Honest status reporting", "Explore IncuBrix"], "vo": "Fewer duplicates means less cleanup—explore IncuBrix to see the workflow.", "cta": "Explore IncuBrix"},
            ],
        },
        {
            "id": "IB028",
            "pillar": "Content Strategy & Growth",
            "format": "YouTube Short",
            "hook": "Pairing every Short with a clear next step instead of a dead end",
            "caption": "Pairing every Short with a clear next step instead of a dead end helps turn casual viewers into engaged subscribers or readers. [VERIFY BEFORE PUBLICATION] #YouTubeGrowth #ContentStrategy #CreatorTips #CallToAction #ShortFormVideo",
            "hashtags": "#YouTubeGrowth #ContentStrategy #CreatorTips #CallToAction #ShortFormVideo",
            "cta": "Try this on your next Short",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Strategy guidance only; no fabricated conversion claims.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "End with one clear next step", "body": "Don't leave viewers at a dead end.", "points": ["Match CTA to the video topic", "Keep the ask simple & natural", "Use tracked links when relevant"], "vo": "Why pair every Short with a clear next step instead of ending at a dead end?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Connect value to a natural action", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Deliver helpful value first", "Avoid pushy sales language", "Keep attribution organized"], "vo": "When a Short teaches something practical, a natural next step feels helpful rather than pushy."},
                {"time": "00:22-00:32", "dur": 10, "headline": "Test one focused CTA at a time", "body": "Clarity beats clutter.", "points": ["One primary action per clip", "Check link accuracy", "Try this on your next Short"], "vo": "Try this on your next Short and keep your closing action focused.", "cta": "Try this on your next Short"},
            ],
        },
        {
            "id": "IB029",
            "pillar": "Workflow Transformation",
            "format": "YouTube Short",
            "hook": "What safe rollback looks like when an export or write fails mid-run",
            "caption": "What safe rollback looks like when an export or write fails mid-run—protecting existing files and state from partial corruption. [VERIFY BEFORE PUBLICATION] #SoftwareReliability #ContentOps #YouTubeShorts #Engineering #WorkflowSafety",
            "hashtags": "#SoftwareReliability #ContentOps #YouTubeShorts #Engineering #WorkflowSafety",
            "cta": "Follow for workflow breakdowns",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Technical workflow principle; no unverified performance claims.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "Prevent partial write corruption", "body": "Mid-run failures happen in real life.", "points": ["Stage outputs before replacing", "Protect existing files & state", "Avoid silent error swallowing"], "vo": "What happens when a file write or export fails halfway through a run?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Roll back cleanly and report clearly", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Restore prior state & CSV", "Remove incomplete new files", "Report any incomplete rollback"], "vo": "Safe rollback restores prior state and removes incomplete files without hiding errors."},
                {"time": "00:22-00:32", "dur": 10, "headline": "Reliable runs build confidence", "body": "Rerun cleanly after recovery.", "points": ["Consistent filesystem state", "Clear error logs", "Follow for workflow breakdowns"], "vo": "Follow for workflow breakdowns focused on practical reliability.", "cta": "Follow for workflow breakdowns"},
            ],
        },
        {
            "id": "IB030",
            "pillar": "Social Proof & Community",
            "format": "YouTube Short",
            "hook": "Honest reporting beats inflated numbers every single time",
            "caption": "Honest reporting beats inflated numbers every single time—documenting real evidence, limitations, and next steps builds lasting trust. [VERIFY BEFORE PUBLICATION] #CreatorIntegrity #ContentStrategy #YouTubeShorts #IncuBrix #Trust",
            "hashtags": "#CreatorIntegrity #ContentStrategy #YouTubeShorts #IncuBrix #Trust",
            "cta": "Learn more about IncuBrix",
            "ver_notes": "[VERIFY BEFORE PUBLICATION]: Integrity principle; zero fabricated stats, testimonials, or results.",
            "scenes": [
                {"time": "00:00-00:10", "dur": 10, "headline": "Honest reporting builds trust", "body": "Never guess or inflate results.", "points": ["Report real data or state gaps", "Never invent metrics or quotes", "Separate facts from ideas"], "vo": "Why does honest reporting beat inflated numbers every single time?"},
                {"time": "00:10-00:22", "dur": 12, "headline": "Tie claims to clear evidence", "body": "[VERIFY BEFORE PUBLICATION]", "points": ["Link claims to real proof", "Flag items needing verification", "Keep Drafts honest until ready"], "vo": "When every claim ties to real evidence and open items stay clearly marked, trust holds up."},
                {"time": "00:22-00:32", "dur": 10, "headline": "Clarity is a long-term advantage", "body": "Grounded workflows scale cleanly.", "points": ["Transparent limitations", "Practical creator focus", "Learn more about IncuBrix"], "vo": "Learn more about IncuBrix and how we approach grounded content workflows.", "cta": "Learn more about IncuBrix"},
            ],
        },
    ]

    csv_rows: list[dict[str, str]] = []

    for item in shorts:
        vid = item["id"]
        vdir = B3_ROOT / "videos" / vid
        src_dir = vdir / "visual_assets" / "source"
        prev_dir = vdir / "visual_assets" / "preview"
        fin_dir = vdir / "visual_assets" / "final"
        for d in [src_dir, prev_dir, fin_dir]:
            d.mkdir(parents=True, exist_ok=True)

        total_dur = sum(s["dur"] for s in item["scenes"])
        full_vo = " ".join(s["vo"] for s in item["scenes"])
        utm = f"https://incubrix.com/?utm_source=youtube_shorts&utm_medium=social&utm_campaign=incubrix_assessment_2027&utm_content={vid}"

        # Individual content Markdown
        c_md = [
            f"# {vid} — {item['hook']}",
            "",
            f"- **Asset ID**: {vid}",
            f"- **Platform**: YouTube Shorts",
            f"- **Content Pillar**: {item['pillar']}",
            f"- **Format**: {item['format']}",
            f"- **Hook**: {item['hook']}",
            f"- **CTA**: {item['cta']}",
            f"- **UTM URL**: {utm}",
            f"- **Duration**: {total_dur} seconds (<= 60s)",
            f"- **Status**: Draft",
            f"- **Product Verification Notes**: {item['ver_notes']}",
            "",
            "## Full Script",
            full_vo,
            "",
            "## Scene-by-Scene Breakdown",
        ]
        sb_buf = io.StringIO()
        sb_w = csv.writer(sb_buf)
        sb_w.writerow(["Time", "Scene", "Headline", "Visual Points", "Voiceover", "CTA"])

        vo_lines = [f"# {vid} Voiceover Script", f"Duration: {total_dur}s", ""]
        srt_lines: list[str] = []
        tr_lines: list[str] = []
        cursor = 0.0
        cue = 1

        for idx, sc in enumerate(item["scenes"], start=1):
            c_md.append(f"- **Scene {idx} ({sc['time']}, {sc['dur']}s)**: {sc['headline']} — {sc['body']} | VO: \"{sc['vo']}\"")
            sb_w.writerow([sc["time"], f"Scene {idx}", sc["headline"], "; ".join(sc["points"]), sc["vo"], sc.get("cta", "")])
            vo_lines.append(f"[{sc['time']}] Scene {idx}: {sc['vo']}")

            dur = float(sc["dur"])
            st = _format_srt(cursor)
            en = _format_srt(cursor + dur)
            srt_lines.append(f"{cue}\n{st} --> {en}\n{sc['vo']}\n")
            tr_lines.append(f"[{st[:8]} - {en[:8]}] {sc['vo']}")
            cursor += dur
            cue += 1

            svg_p = src_dir / f"scene_{idx:02d}.svg"
            _write_svg_scene(svg_p, vid, idx, sc["time"], item["pillar"], sc["headline"], sc["body"], sc.get("cta"))
            shutil.copy2(svg_p, B3_ROOT / "editable_sources" / f"{vid}_scene_{idx:02d}.svg")

        c_md.extend(["", f"## Caption\n{item['caption']}", f"\n## Hashtags\n{item['hashtags']}"])
        full_md_text = "\n".join(c_md) + "\n"
        (B3_ROOT / "content" / f"{vid}.md").write_text(full_md_text, encoding="utf-8")
        (vdir / "script.md").write_text(full_md_text, encoding="utf-8")
        (vdir / "storyboard.csv").write_text(sb_buf.getvalue(), encoding="utf-8")
        (vdir / "voiceover.txt").write_text("\n".join(vo_lines) + "\n", encoding="utf-8")
        (vdir / "captions.srt").write_text("\n".join(srt_lines) + "\n", encoding="utf-8")
        (vdir / "transcript.txt").write_text("\n".join(tr_lines) + "\n", encoding="utf-8")

        spec_obj = {
            "asset_id": vid,
            "platform": "YouTube Shorts",
            "resolution": "1080x1920",
            "aspect_ratio": "9:16",
            "duration_seconds": total_dur,
            "max_duration_seconds": 60,
            "status": "Draft",
            "verification_notes": item["ver_notes"],
            "scenes": item["scenes"],
        }
        spec_path = vdir / "project_spec.json"
        spec_path.write_text(json.dumps(spec_obj, indent=2) + "\n", encoding="utf-8")
        shutil.copy2(spec_path, B3_ROOT / "editable_sources" / f"{vid}_project_spec.json")

        mp4_path = fin_dir / f"{vid}.mp4"
        _encode_short_mp4(vid, item["pillar"], item["scenes"], prev_dir, mp4_path, TMP_ROOT / vid)
        shutil.copy2(mp4_path, B3_ROOT / "exports" / f"{vid}.mp4")

        csv_rows.append({
            "asset_id": vid,
            "platform": "YouTube Shorts",
            "content_pillar": item["pillar"],
            "format": item["format"],
            "hook": item["hook"],
            "caption": item["caption"],
            "hashtags": item["hashtags"],
            "cta": item["cta"],
            "utm_link": utm,
            "duration_seconds": str(total_dur),
            "status": "Draft",
            "verification_notes": item["ver_notes"],
            "export_path": f"exports/{vid}.mp4",
            "source_path": f"videos/{vid}/project_spec.json",
        })

    # Copy generator script into editable_sources
    shutil.copy2(WORK_ROOT / "scripts/build_batch3_youtube_shorts.py", B3_ROOT / "editable_sources/build_batch3_youtube_shorts.py")

    # Write batch_3_content.csv
    csv_out = io.StringIO()
    cw = csv.DictWriter(csv_out, fieldnames=CSV_COLUMNS)
    cw.writeheader()
    for r in csv_rows:
        cw.writerow(r)
    (B3_ROOT / "batch_3_content.csv").write_text(csv_out.getvalue(), encoding="utf-8")

    # Write design_system.md
    (B3_ROOT / "design_system.md").write_text(
        "# Batch 3 YouTube Shorts — Design System (Draft)\n\n"
        "- **Typography**: `Plus Jakarta Sans` / `Inter` / `sans-serif`; 48px-50px bold headlines, 27px-30px cards/bullets, 22px pillar/time metadata.\n"
        "- **Color Palette**: Dark slate canvas (`#0F172A`), elevated slate card (`#1E293B`), subtle border (`#334155`), primary ink (`#F8FAFC`), secondary ink (`#CBD5E1`), muted slate (`#94A3B8`), IncuBrix blue (`#3B82F6`), and teal (`#14B8A6`).\n"
        "- **Video Layout**: Vertical `9:16` (`1080 × 1920`) with top pillar/timer header, central visual card stack, optional CTA banner, and bottom `IncuBrix` wordmark.\n"
        "- **Subtitle Style**: Short, legible `.srt` cues and `transcript.txt` lines timed cleanly to scene durations.\n"
        "- **Hook Treatment**: Opening scene (0-3s spoken/visual entry) states the topic and payoff directly without hype.\n"
        "- **Transition Rules**: Clean cuts and card-state progressions between scenes; zero production instructions rendered on screen.\n"
        "- **CTA Treatment**: High-contrast `#3B82F6` pill banner with crisp white text in the final scene.\n"
        "- **Safe Areas**: `84px` horizontal margins, `120px` top margin, and `240px` bottom clearance for YouTube Shorts UI overlays.\n"
        "- **Brand Usage**: Typographic wordmark `IncuBrix` (no invented official logo); zero fabricated screenshots, metrics, or testimonials.\n"
        "- **Accessibility Considerations**: High-contrast text, full captions/transcripts, and clear structure even on mute.\n",
        encoding="utf-8",
    )

    # Write README.md
    (B3_ROOT / "README.md").write_text(
        "# Batch 3 YouTube Shorts Production Package (`IB021`–`IB030`)\n\n"
        "## Batch Contents\n"
        "10 YouTube Shorts assets (`IB021`–`IB030`) in `Draft` status: `batch_3_content.csv`, `design_system.md`, `content/IB021.md`–`IB030.md`, `videos/IB021`–`IB030/`, `editable_sources/`, and `exports/IB021.mp4`–`IB030.mp4`.\n\n"
        "## Asset Mapping\n"
        "- `IB021` (26s), `IB023` (28s), `IB026` (32s) — Creator Education\n"
        "- `IB022` (30s), `IB027` (32s) — Product Demonstrations\n"
        "- `IB024` (32s), `IB029` (32s) — Workflow Transformation\n"
        "- `IB025` (32s), `IB030` (32s) — Social Proof & Community\n"
        "- `IB028` (32s) — Content Strategy & Growth\n\n"
        "## How to Edit Each Video & Regenerate Exports\n"
        "Edit `videos/IB02X/project_spec.json` or `videos/IB02X/visual_assets/source/scene_*.svg` and re-run `python3 scripts/build_batch3_youtube_shorts.py` (or edit in your NLE).\n\n"
        "## Real IncuBrix Product Recordings & Limitations\n"
        "Any live IncuBrix UI capture requires `[REQUIRES REAL INCUBRIX SCREEN RECORDING]`, workflow/feature statements carry `[VERIFY BEFORE PUBLICATION]`, current MP4 audio tracks use silent AAC audio pending recorded/cleared voiceover mixing, and all assets remain `Draft`.\n",
        encoding="utf-8",
    )

    OUT_ZIP.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(B3_ROOT.rglob("*")):
            if p.is_file():
                zf.write(p, arcname=str(Path("batch_3_youtube_shorts") / p.relative_to(B3_ROOT)))

    print("Built and packaged batch_3_youtube_shorts.zip successfully!")


if __name__ == "__main__":
    main()

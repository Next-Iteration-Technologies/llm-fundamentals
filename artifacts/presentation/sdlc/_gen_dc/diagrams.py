# -*- coding: utf-8 -*-
"""Workflow diagrams for the SDLC deck. Each returns an <svg> string."""

import math
from core import svg, box, path, txt, step, chain

W, H = 760, 520          # right-column diagrams
WW, WH = 1392, 470       # full-width diagrams


# --------------------------------------------------------------- generic ---
def flow(items, w=WW, h=170, bw=None, y=40, cls_last="end", caption=None):
    """Full-width horizontal flow."""
    n = len(items)
    gap = 30
    bw = bw or (w - (n - 1) * gap) / float(n)
    b = []
    for i, (t, s) in enumerate(items):
        x = i * (bw + gap)
        g = box(x, y, bw, 72, t, s, cls="end" if i == n - 1 and cls_last else "")
        if i:
            g = path("M%g,%g H%g" % (x - gap + 2, y + 36, x - 8)) + g
        b.append(step(g))
    return svg("".join(b), w, h, caption or " ".join(t for t, _ in items))


# ------------------------------------------------------------- section 1 ---
def sdlc_phases_circle():
    items = [("Requirements", "What & for whom"), ("Analysis", "Feasibility & risk"),
             ("Design", "Architecture"), ("Implementation", "Code"),
             ("Testing", "Verification"), ("Deployment", "Release"),
             ("Maintenance", "Operate & improve")]
    n = len(items)
    cx, cy, r, ra = 380, 272, 196, 258
    b = [txt(cx, cy - 22, "7 PHASES", "kick", "middle"),
         txt(cx, cy + 10, "Every model", "inkt", "middle"),
         txt(cx, cy + 34, "orders them", "inkt", "middle"),
         txt(cx, cy + 58, "differently", "inkt", "middle")]
    bw, bh = 168, 54
    stepang = 2 * math.pi / n
    for i, (t, s) in enumerate(items):
        a = -math.pi / 2 + i * stepang
        # clockwise arc in the gap after this node
        a1, a2 = a + math.radians(13), a + stepang - math.radians(13)
        p1 = (cx + ra * math.cos(a1), cy + ra * math.sin(a1))
        p2 = (cx + ra * math.cos(a2), cy + ra * math.sin(a2))
        arc = ('<path class="conn" fill="none" d="M%g,%g A%g,%g 0 0 1 %g,%g" marker-end="url(#ah)"/>'
               % (p1[0], p1[1], ra, ra, p2[0], p2[1]))
        b.append(step(box(cx + r * math.cos(a) - bw / 2.0, cy + r * math.sin(a) - bh / 2.0,
                          bw, bh, t, s, small=True, cls="end" if i == n - 1 else "") + arc))
    return svg("".join(b), W, 560, "The seven SDLC phases arranged in a clockwise cycle")


def artifact_chain():
    items = [("Idea", "one line"), ("Vision", "outcomes"), ("Epic", "capability"),
             ("Story", "sprint value"), ("Plan", "design"), ("Code", "commit"),
             ("Tests", "evidence"), ("Done", "accepted")]
    return flow(items, caption="Each phase produces the artifact the next one consumes")


def roles_flow():
    rows = [("Product Owner", "Vision, priorities, acceptance", "Idea \u2192 Epic"),
            ("Business Analyst", "Requirements, stories", "Epic \u2192 Story"),
            ("Architect", "Solution design, NFRs", "Story \u2192 Plan"),
            ("Developer", "Plan, code, unit tests", "Plan \u2192 Code"),
            ("QA / Tester", "Test strategy, verification", "Code \u2192 Test"),
            ("Release / Ops", "Deployment, operations", "Test \u2192 Done")]
    b = []
    for i, (r, owns, phase) in enumerate(rows):
        y = 10 + i * 82
        b.append(step(box(0, y, 300, 62, r, owns, cls="fill", align="left")
                      + path("M306,%g H%g" % (y + 31, 384))
                      + box(392, y, 240, 62, phase, "", cls="end" if i == 5 else "")))
    return svg("".join(b), 660, 510, "Roles and the handover they own")


# ------------------------------------------------------------- section 2 ---
def waterfall():
    ph = [("01", "Requirements", "BRD \u00b7 4 weeks"), ("02", "Analysis", "Feasibility & risks"),
          ("03", "Design", "Architecture & specs"), ("04", "Implementation", "Whole product \u00b7 12 weeks"),
          ("05", "Testing", "SIT & UAT \u00b7 6 weeks"), ("06", "Deployment", "Big-bang \u00b7 2 weeks"),
          ("07", "Maintenance", "Fixes & incidents")]
    b = []
    for i, (n, t, s) in enumerate(ph):
        x, y = 20 + i * 85, 20 + i * 74
        g = box(x, y, 230, 50, t, s, num=n, align="left", cls="end" if i == 6 else "")
        if i:
            px, py = x - 85 + 180, y - 24
            g = (path("M%g,%g V%g" % (px, py, y - 2))
                 + '<circle class="gatedot" cx="%g" cy="%g" r="4"/>' % (px, py + 11) + g)
        b.append(step(g))
    b.append(step(path("M360,352 H60 V74", "conn r dash", "ahr")
                  + txt(76, 384, "Misunderstanding found at UAT", "warnt")
                  + txt(76, 406, "back to Requirements \u2013 the most expensive moment")
                  + '<circle class="gatedot" cx="36" cy="500" r="4"/>'
                  + txt(48, 505, "sign-off gate")))
    return svg("".join(b), W, 520, "Waterfall: seven phases cascading with sign-off gates and a late feedback loop")


def sprint_loop():
    cx, cy, r = 380, 270, 175
    b = ['<circle class="ring" cx="%g" cy="%g" r="%g"/>' % (cx, cy, r)]
    for ang in (36, 108, 180, 252, -36):
        a = math.radians(ang - 90)
        b.append('<path class="arrowhead" d="M-7,-6 L7,0 L-7,6 Z" transform="translate(%g,%g) rotate(%g)"/>'
                 % (cx + r * math.cos(a), cy + r * math.sin(a), ang))
    b += [txt(cx, 238, "SPRINT", "kick", "middle"), txt(cx, 284, "2 weeks", "bigt", "middle"),
          txt(cx, 312, "Daily stand-up inside", "mut", "middle")]
    b.append(step(box(129, 188, 170, 56, "Product backlog", "Ordered by value")))
    b.append(step(box(295, 67, 170, 56, "Sprint planning", "Pick stories, set goal")))
    b.append(step(box(461, 188, 170, 56, "Build", "Plan \u00b7 Code \u00b7 Review \u00b7 Test")))
    b.append(step(box(398, 384, 170, 56, "Sprint review", "Demo to the owner", cls="end")
                  + path("M568,420 C610,420 610,488 640,488", "conn g", "ahg")
                  + '<g class="pill"><rect x="642" y="468" width="118" height="40" rx="20"/>'
                  + '<text x="701" y="493" text-anchor="middle">Increment</text></g>'))
    b.append(step(box(192, 384, 170, 56, "Retrospective", "Improve the process")))
    return svg("".join(b), W, 520, "Scrum sprint loop delivering an increment every two weeks")


def timeline_compare():
    """Waterfall vs Agile delivery timeline."""
    b = []
    x0, wk = 120, 38.0   # px per 1 week-unit of 1
    total = 30
    scale = (WW - x0 - 60) / float(total)

    def ruler(y):
        o = ['<path class="axis" d="M%g,%g H%g"/>' % (x0, y, x0 + total * scale)]
        for w in range(0, total + 1, 5):
            o.append('<path class="axis" d="M%g,%g V%g"/>' % (x0 + w * scale, y - 5, y + 5))
            o.append(txt(x0 + w * scale, y + 24, "w%d" % w, "mut sm", "middle"))
        return "".join(o)

    # waterfall lane
    segs = [("Requirements", 0, 4, "bar"), ("Design", 4, 10, "bar"),
            ("Implementation", 10, 22, "bar"), ("Testing", 22, 28, "bar r"),
            ("Deploy", 28, 30, "bar g")]
    b.append(step(txt(0, 66, "WATERFALL", "kick") + txt(0, 90, "one delivery", "mut")))
    for t, a, c, cls in segs:
        b.append(step('<rect class="%s" x="%g" y="46" width="%g" height="44" rx="8"/>'
                      % (cls, x0 + a * scale, (c - a) * scale)
                      + txt(x0 + (a + c) / 2.0 * scale, 74, t, "mut sm", "middle")))
    b.append(step('<circle cx="%g" cy="68" r="7" fill="#ff7a7a"/>' % (x0 + 28 * scale)
                  + txt(x0 + 28 * scale, 28, "first user feedback \u00b7 week 28", "warnt", "middle")))
    b.append(step(ruler(118)))

    # agile lane
    y = 250
    b.append(step(txt(0, y + 20, "AGILE", "kick") + txt(0, y + 44, "12 sprints", "mut")))
    for i in range(12):
        a = i * 2.5
        b.append(step('<rect class="bar g" x="%g" y="%g" width="%g" height="44" rx="8"/>'
                      % (x0 + a * scale, y, 2.2 * scale)
                      + txt(x0 + (a + 1.1) * scale, y + 28, "S%d" % (i + 1), "mut sm", "middle")))
    b.append(step('<circle cx="%g" cy="%g" r="7" fill="#4fe3c1"/>' % (x0 + 4 * scale, y + 22)
                  + txt(x0 + 4 * scale, y - 16, "first user feedback \u00b7 week 4", "goodt", "middle")))
    for lbl, wkk in (("MVP", 11), ("Pilot", 21), ("GA", 29)):
        b.append(step('<path class="conn g dash" d="M%g,%g V%g"/>' % (x0 + wkk * scale, y - 6, y + 92)
                      + txt(x0 + wkk * scale, y + 112, lbl, "goodt", "middle")))
    b.append(step(ruler(y + 150)))
    return svg("".join(b), WW, 440, "Waterfall delivers once in week 30; Agile delivers every two weeks from week 4")


# ------------------------------------------------------------- section 3 ---
def agile_pipeline():
    top = [("Inception", "vision & outcomes"), ("Epic map", "whole product"),
           ("Estimation", "T-shirt sizes"), ("Release plan", "MVP \u00b7 Pilot \u00b7 GA")]
    bot = [("Epic", "capability"), ("Story", "INVEST"), ("Sprint", "planning"),
           ("Plan \u2192 Code \u2192 Review", "dev cycle"), ("Done", "accepted")]
    b = []
    bw, gap = 300, 42
    for i, (t, s) in enumerate(top):
        x = i * (bw + gap)
        g = box(x, 30, bw, 70, t, s, cls="fill")
        if i:
            g = path("M%g,65 H%g" % (x - gap + 2, x - 8)) + g
        b.append(step(g))
    b.append(step(path("M%g,100 V150 H%g V196" % (3 * (bw + gap) + bw / 2.0, 120), "conn g", "ahg")
                  + txt(3 * (bw + gap) + bw / 2.0 + 14, 140, "backlog of epics", "mut")))
    bw2 = 238
    for i, (t, s) in enumerate(bot):
        x = 10 + i * (bw2 + gap)
        g = box(x, 196, bw2, 70, t, s, cls="end" if i == len(bot) - 1 else "")
        if i:
            g = path("M%g,231 H%g" % (x - gap + 2, x - 8)) + g
        b.append(step(g))
    b.append(step(path("M%g,266 V318 H%g V266" % (10 + 2 * (bw2 + gap) + bw2 / 2.0, 10 + bw2 / 2.0))
                  + txt(10 + (bw2 + gap), 342, "repeat every sprint until the milestone is reached", "mut")))
    return svg("".join(b), WW, 370, "Agile end to end: inception, epic map, estimation, release plan, then sprints")


def outcomes_vs_outputs():
    b = []
    b.append(step(box(10, 30, 330, 150, "", "", cls="ghost")
                  + txt(34, 68, "OUTPUT", "kick")
                  + txt(34, 108, "\u201cThe assistant is deployed\u201d", "inkt")
                  + txt(34, 138, "Something exists.", "mut")
                  + txt(34, 160, "Nobody\u2019s life changed yet.", "mut")))
    b.append(step(path("M348,105 H424", "conn g", "ahg") + txt(352, 92, "so what?", "mut sm")))
    b.append(step(box(430, 30, 330, 150, "", "", cls="end")
                  + txt(454, 68, "OUTCOME", "kick")
                  + txt(454, 108, "25\u201330 days \u2192 5 days", "inkt")
                  + txt(454, 138, "of LoDA-held time per demand", "mut")
                  + txt(454, 160, "Measurable change in behaviour.", "mut")))
    b.append(step(txt(10, 240, "INCEPTION TURNS AN IDEA INTO MEASURABLE INTENT", "kick")))
    items = [("Vision", "why"), ("Outcomes", "+ metrics"), ("Personas", "for whom"),
             ("Scope", "in / out"), ("Risks", "what could fail")]
    for i, (t, s) in enumerate(items):
        x = 10 + i * 152
        g = box(x, 270, 138, 62, t, s, small=True)
        if i:
            g = path("M%g,301 H%g" % (x - 12, x - 6)) + g
        b.append(step(g))
    b.append(step(path("M380,332 V382", "conn g", "ahg")
                  + box(240, 386, 280, 62, "Epic map", "the whole product on one wall", cls="end")))
    return svg("".join(b), W, 470, "Outputs versus outcomes, and the artifacts inception produces")


def lean_inception_week():
    rows = [
        ("MON", ("Kick-off & write the vision", "Product Vision statement", ""),
                ("Is / Is not, Does / Does not", "Scope boundary board", "")),
        ("TUE", ("Describe the personas", "Personas and their needs", ""),
                ("Discover the features", "Raw feature list", "")),
        ("WED", ("Technical, UX & business review", "Effort, value, confidence", ""),
                ("Show the user journeys", "A journey per persona", "")),
        ("THU", ("Display features in journeys", "Features on the journey", ""),
                ("Sequence the features", "Sequencer: MVP and waves", "")),
        ("FRI", ("Build the MVP Canvas", "MVP Canvas", "end"),
                ("Showcase", "Alignment and a go decision", "gold")),
    ]
    xa, wa, xoa, woa = 86, 272, 378, 300
    xb, wb, xob, wob = 716, 272, 1008, 320
    b = [step(txt(0, 16, "DAY", "kick") + txt(xa, 16, "MORNING", "kick")
              + txt(xb, 16, "AFTERNOON", "kick"))]
    for i, (day, am, pm) in enumerate(rows):
        y = 30 + i * 66
        g = txt(0, y + 33, day, "kick")
        for x, w, xo, wo, (act, out, cls) in ((xa, wa, xoa, woa, am), (xb, wb, xob, wob, pm)):
            g += box(x, y, w, 54, act, "", small=True)
            g += path("M%g,%g H%g" % (x + w + 2, y + 27, xo - 8))
            g += box(xo, y, wo, 54, out, "", cls=cls or "fill", small=True)
        b.append(step(g))
    y = 30 + 5 * 66 + 12
    b.append(step('<rect x="0" y="%g" width="%g" height="44" rx="16" fill="rgba(79,227,193,.08)"'
                  ' stroke="rgba(79,227,193,.35)"/>' % (y, WW)
                  + txt(WW / 2.0, y + 28,
                        "ONE WEEK \u00b7 NINE ACTIVITIES \u00b7 ONE SHARED MVP CANVAS", "kick", "middle")))
    return svg("".join(b), WW, y + 50,
               "The Lean Inception week: each activity and the outcome it produces")


def epic_map_concept():
    b = [step(txt(10, 24, "CAPABILITIES \u2192", "kick"))]
    b.append(step('<text class="kick" transform="translate(16,300) rotate(-90)">RELEASES \u2193</text>'))
    cols = ["Experience", "Core answers", "Security", "Platform"]
    for j, c in enumerate(cols):
        b.append(step(txt(70 + j * 172 + 76, 58, c, "mut", "middle")))
    rows = [("MVP", 1), ("Pilot", 2), ("GA", 1)]
    y = 76
    for i, (r, _) in enumerate(rows):
        b.append(step(txt(40, y + 46, r, "kick", "middle")))
        for j in range(4):
            cls = {0: "fill", 1: "", 2: "ghost"}[i]
            b.append(step(box(70 + j * 172, y, 152, 78, "Epic", "", cls=cls, small=True)))
        if i == 0:
            b.append(step('<path class="conn g dash" d="M30,%g H740"/>' % (y + 92)
                          + txt(744, y + 97, "MVP line", "goodt", "end")))
        y += 112
    b.append(step(txt(10, 470, "Draw a line: everything above it ships in that release.", "mut")))
    return svg("".join(b), W, 500, "Epic map: capabilities across, releases down, with a line marking each release")


def loda_epic_map():
    cols = ["Platform", "Intake & Requirements", "Decisions & Approvals", "Commercials & Ops"]
    data = {
        "MVP": {0: [("E1", "Connectors: JIRA, Mail, Teams"), ("E2", "Model router & masking")],
                1: [("E3", "Intake & registration")]},
        "Pilot": {0: [("E4", "State & coordinator")],
                  1: [("E5", "Questionnaire & gap detection"), ("E6", "Alignment call support"),
                      ("E8", "BRD / DDS completeness")],
                  2: [("E7", "Reviewer & approval service"), ("E9", "Triage & dual approval")]},
        "GA": {3: [("E10", "Feasibility & baseline"), ("E11", "Commercial package"),
                   ("E12", "Handoff, SA / PO & dashboard")]},
    }
    cls_by_row = {"MVP": "end", "Pilot": "fill", "GA": "gold"}
    b = []
    x0, cw, gap = 150, 290, 20
    for j, c in enumerate(cols):
        b.append(step(txt(x0 + j * (cw + gap) + cw / 2.0, 26, c.upper(), "kick", "middle")))
    y = 46
    for r in ("MVP", "Pilot", "GA"):
        rows = data[r]
        hmax = max([len(v) for v in rows.values()] + [1])
        rh = hmax * 54 + 14
        b.append(step('<rect x="0" y="%g" width="%g" height="%g" rx="16" fill="rgba(255,255,255,.02)"/>'
                      % (y, WW, rh) + txt(20, y + rh / 2.0 + 6, r, "kick")))
        for j in range(4):
            for k, (code, name) in enumerate(rows.get(j, [])):
                b.append(step(box(x0 + j * (cw + gap), y + 7 + k * 54, cw, 46,
                                  name, "", num=code, align="left", cls=cls_by_row[r], small=True)))
        y += rh + 12
    return svg("".join(b), WW, y, "DC Flow epic map: 12 epics across four capability areas and three milestones")


def estimation_scales():
    b = [step(txt(10, 26, "EPIC LEVEL \u00b7 T-SHIRT", "kick"))]
    sizes = [("XS", "< \u00bd sprint", 46), ("S", "~1 sprint", 66), ("M", "1\u20132 sprints", 90),
             ("L", "2\u20133 sprints", 116), ("XL", "> 3 sprints", 146)]
    x = 10
    for s, d, w in sizes:
        cls = "node hot" if s == "XL" else "node"
        b.append(step('<g class="%s"><rect x="%g" y="48" width="%g" height="76" rx="14"/>'
                      % (cls, x, w)
                      + '<text class="t" x="%g" y="82" text-anchor="middle">%s</text>' % (x + w / 2.0, s)
                      + '<text class="s" x="%g" y="104" text-anchor="middle">%s</text></g>' % (x + w / 2.0, d)))
        x += w + 10
    b.append(step(txt(10, 152, "XL is a signal to split \u2013 not a number to plan with", "warnt")))
    b.append(step(txt(10, 214, "STORY LEVEL \u00b7 STORY POINTS", "kick")))
    pts = [("1", 44), ("2", 48), ("3", 54), ("5", 66), ("8", 84), ("13", 110)]
    x = 10
    for p, w in pts:
        b.append(step('<g class="node fill"><rect x="%g" y="236" width="%g" height="%g" rx="14"/>'
                      % (x, w, 40 + w * 0.5)
                      + '<text class="t" x="%g" y="%g" text-anchor="middle">%s</text></g>'
                      % (x + w / 2.0, 236 + (40 + w * 0.5) / 2.0 + 6, p)))
        x += w + 12
    b.append(step(txt(10, 356, "Fibonacci \u2013 gaps grow because certainty shrinks", "mut")))
    b.append(step(box(10, 386, 350, 70, "Complexity + effort + uncertainty",
                      "relative to a reference story", cls="end", align="left")))
    b.append(step(box(390, 386, 350, 70, "13 or more?", "split the story", cls="hot", align="left")))
    return svg("".join(b), W, 480, "T-shirt sizes for epics and Fibonacci story points for stories")


def risk_to_epic():
    rows = [("Sensitive data reaches an external AI provider", "Local model only, routed centrally", "E2"),
            ("Owners over-trust the AI recommendation", "Evidence with sources, human decides", "E9"),
            ("Approver SLAs are not adopted", "Reminders, escalation, SLA dashboard", "E7"),
            ("Misclassification at intake loses a demand", "Owner spot-check, low-confidence routing", "E3"),
            ("Poor drafts increase review time", "Automatic reviewer before a person sees it", "E7"),
            ("Thin past-demand history weakens estimates", "Curated knowledge base, confidence ranges", "E12")]
    b = [step(txt(0, 20, "RISK FROM INCEPTION", "kick") + txt(470, 20, "MITIGATION", "kick")
              + txt(900, 20, "BECOMES EPIC", "kick"))]
    for i, (r, m, e) in enumerate(rows):
        y = 36 + i * 66
        b.append(step(box(0, y, 440, 54, r, "", cls="hot", align="left", small=True)
                      + path("M448,%g H%g" % (y + 27, 462))
                      + box(470, y, 400, 54, m, "", align="left", small=True)
                      + path("M878,%g H%g" % (y + 27, 892))
                      + box(900, y, 120, 54, e, "", cls="end")))
    return svg("".join(b), 1030, 36 + 6 * 66, "Each inception risk becomes an epic")


# ------------------------------------------------------------- section 4 ---
def hierarchy():
    b = []
    b.append(step(box(260, 10, 240, 58, "Initiative / Theme", "strategic bet", cls="ghost")))
    b.append(step(path("M380,68 V98") + box(260, 100, 240, 58, "Epic", "business outcome", cls="fill")))
    b.append(step(path("M380,158 V186 H120 V214") + path("M380,158 V186 H380 V214", marker=None)
                  + path("M380,186 H640 V214")
                  + box(40, 216, 160, 58, "Story", "sprint value")
                  + box(300, 216, 160, 58, "Story", "sprint value")
                  + box(560, 216, 160, 58, "Story", "sprint value")))
    for x in (40, 300, 560):
        b.append(step(path("M%g,274 V300" % (x + 80))
                      + box(x, 302, 160, 48, "Task", "hours of work", small=True, cls="end")))
    b.append(step(txt(10, 400, "Epic = several sprints \u00b7 Story = one sprint \u00b7 Task = hours", "mut")))
    b.append(step(box(10, 420, 350, 62, "Too big for one sprint?", "then it is an epic \u2013 break it down",
                      cls="hot", align="left")
                  + box(390, 420, 350, 62, "Fits one sprint?", "then it is a story", cls="end", align="left")))
    return svg("".join(b), W, 500, "Hierarchy from initiative to epic, story and task")


def epic_anatomy():
    rows = [("Title", "short, outcome-oriented"), ("Problem / Context", "why we need it"),
            ("Outcome & metrics", "how we measure it"), ("Users / personas", "who benefits"),
            ("Scope / Out of scope", "the boundaries"), ("Acceptance criteria", "when the epic is done"),
            ("NFRs", "performance, security, privacy"), ("Dependencies & risks", "what could block it"),
            ("Size & milestone", "T-shirt \u00b7 MVP / Pilot / GA")]
    b = ['<rect x="0" y="0" width="520" height="500" rx="22" fill="rgba(255,255,255,.025)" stroke="rgba(124,156,255,.3)"/>']
    b.append(txt(24, 34, "EPIC CARD", "kick"))
    for i, (t, s) in enumerate(rows):
        y = 50 + i * 48
        b.append(step('<rect x="18" y="%g" width="484" height="40" rx="10" fill="rgba(255,255,255,.03)"/>' % y
                      + txt(34, y + 26, t, "inkt") + txt(250, y + 26, s, "mut")))
    b.append(step(path("M528,250 H596", "conn g", "ahg")
                  + box(604, 150, 156, 70, "Stories", "INVEST", cls="end")
                  + box(604, 240, 156, 70, "Estimate", "points", cls="end")
                  + box(604, 330, 156, 70, "Sprint plan", "milestone", cls="end")))
    return svg("".join(b), W, 510, "Anatomy of an epic card and what it feeds")


# ------------------------------------------------------------- section 5 ---
def three_cs():
    b = []
    b.append(step(box(10, 20, 230, 110, "", "", cls="fill")
                  + txt(30, 54, "CARD", "kick") + txt(30, 86, "As a \u2026 I want \u2026", "inkt")
                  + txt(30, 110, "so that \u2026", "inkt")))
    b.append(step(path("M248,75 H292") + box(300, 20, 230, 110, "", "")
                  + txt(320, 54, "CONVERSATION", "kick") + txt(320, 86, "PO, dev, QA", "inkt")
                  + txt(320, 110, "refine together", "mut")))
    b.append(step(path("M538,75 H582") + box(590, 20, 170, 110, "", "", cls="end")
                  + txt(610, 54, "CONFIRMATION", "kick") + txt(610, 86, "Given / When", "inkt")
                  + txt(610, 110, "/ Then", "inkt")))
    b.append(step(txt(10, 190, "A STORY IS A PROMISE OF A CONVERSATION", "kick")))
    b.append(step(box(10, 212, 750, 92, "", "", cls="")
                  + txt(34, 252, "As a demand owner  \u00b7  I want every gap in the questionnaire flagged at once", "inkt")
                  + txt(34, 282, "so that I can ask Sabine for all of them in a single follow-up.", "inkt")))
    b.append(step(txt(10, 352, "THE \u2018SO THAT\u2019 IS THE MOST IMPORTANT PART", "kick")
                  + txt(10, 384, "It states the benefit \u2013 which lets the team find a simpler way", "mut")
                  + txt(10, 408, "to deliver the same value.", "mut")))
    return svg("".join(b), W, 430, "The three Cs of a user story and an example")


def invest_tiles():
    items = [("I", "Independent", "Can be built alone"), ("N", "Negotiable", "A conversation, not a contract"),
             ("V", "Valuable", "Someone cares if we ship it"), ("E", "Estimable", "We know enough to size it"),
             ("S", "Small", "Fits in one sprint"), ("T", "Testable", "Clear pass or fail")]
    b = []
    for i, (l, t, s) in enumerate(items):
        x = (i % 3) * 256
        y = (i // 3) * 170
        b.append(step('<g class="node fill"><rect x="%g" y="%g" width="236" height="150" rx="18"/>' % (x, y)
                      + '<text x="%g" y="%g" fill="#7c9cff" font-weight="700" font-size="54">%s</text>' % (x + 24, y + 62, l)
                      + '<text class="t" x="%g" y="%g">%s</text>' % (x + 24, y + 100, t)
                      + '<text class="s" x="%g" y="%g">%s</text></g>' % (x + 24, y + 126, s)))
    b.append(step(txt(0, 390, "A checklist, not a law \u2013 a failing letter tells you what to fix", "mut")))
    return svg("".join(b), 748, 410, "INVEST: six qualities of a good user story")


def gwt_flow():
    b = []
    rows = [("GIVEN", "context / precondition", "access roles came back as \u201cTBD\u201d"),
            ("WHEN", "the action", "the questionnaire answers are merged"),
            ("THEN", "expected outcome", "the field is flagged as missing, with a reason")]
    for i, (k, d, ex) in enumerate(rows):
        y = 20 + i * 108
        b.append(step(box(0, y, 740, 86, "", "", cls="end" if i == 2 else "")
                      + txt(26, y + 34, k, "kick") + txt(26, y + 62, d, "mut")
                      + txt(250, y + 52, ex, "inkt")))
        if i < 2:
            b.append(step(path("M370,%g V%g" % (y + 86, y + 102))))
    b.append(step(path("M740,148 C800,148 800,420 760,420", "conn g", "ahg")))
    b.append(step(box(300, 390, 440, 62, "Becomes a test case", "one per criterion", cls="end")))
    b.append(step(txt(0, 480, "Cover the happy path, the edge cases and the errors", "mut")))
    return svg("".join(b), 810, 500, "Given / When / Then turns into test cases")


def splitting():
    pats = [("By workflow step", "Merge \u2192 flag gaps \u2192 draft follow-up"),
            ("By data or type", "Missing \u00b7 vague \u00b7 not stated"),
            ("By business rule", "Mandatory field \u00b7 optional field"),
            ("By interface", "Mail first, Teams later"),
            ("Happy path first", "Flag missing before judging vague"),
            ("Spike", "Can the local model judge vagueness?")]
    b = [step(box(230, 10, 280, 70, "One big story", "13 points or more", cls="hot"))]
    for i, (t, s) in enumerate(pats):
        x = (i % 3) * 252
        y = 140 + (i // 3) * 110
        b.append(step(path("M370,80 C370,110 %g,110 %g,%g" % (x + 115, x + 115, y - 4))
                      + box(x, y, 236, 84, t, s, small=True, cls="end")))
    b.append(step(txt(0, 390, "Split by workflow step or by rule first \u2013 they are usually the easiest", "mut")))
    return svg("".join(b), 748, 410, "Six patterns for splitting a story that is too big")


def dor_dod():
    b = []
    b.append(step(box(0, 60, 220, 70, "Backlog item", "an idea", cls="ghost")))
    b.append(step(path("M226,95 H288", "conn g", "ahg")
                  + '<path class="conn g" d="M300,20 V170"/>' + txt(300, 196, "DEFINITION OF READY", "kick", "middle")))
    b.append(step(box(320, 60, 220, 70, "Sprint-ready story", "the team can start", cls="fill")))
    b.append(step(path("M546,95 H608", "conn g", "ahg")
                  + '<path class="conn g" d="M620,20 V170"/>' + txt(620, 196, "DEFINITION OF DONE", "kick", "middle")))
    b.append(step(box(640, 60, 110, 70, "Done", "accepted", cls="end")))
    left = ["Story format complete", "Acceptance criteria in G/W/T", "NFRs identified",
            "Estimated", "Dependencies known", "Small enough for a sprint"]
    right = ["Merged via reviewed PR", "All acceptance criteria pass", "Tests green",
             "No critical findings open", "Security & quality gates pass", "PO accepted"]
    for i, t in enumerate(left):
        b.append(step(txt(0, 250 + i * 34, "\u25a1  " + t, "mut")))
    for i, t in enumerate(right):
        b.append(step(txt(400, 250 + i * 34, "\u25a1  " + t, "mut")))
    b.append(step(txt(0, 222, "DoR protects the developers", "kick") + txt(400, 222, "DoD protects the users", "kick")))
    return svg("".join(b), W, 470, "Definition of Ready and Definition of Done as two gates")


# ------------------------------------------------------------- section 6 ---
def dev_cycle(active=None):
    stages = [("Plan", "design & tasks", "Tech lead"), ("Code", "small diffs", "Developer"),
              ("Review", "PR approval", "Reviewer"), ("Test", "from criteria", "QA"),
              ("Done", "accepted", "Product Owner")]
    b = [step(box(0, 96, 190, 70, "Story (Ready)", "passes DoR", cls="ghost"))]
    x0, bw, gap = 230, 206, 36
    for i, (t, s, who) in enumerate(stages):
        x = x0 + i * (bw + gap)
        cls = "end" if i == len(stages) - 1 else ""
        if active == t:
            cls = "fill"
        g = box(x, 96, bw, 70, t, s, cls=cls)
        if i:
            g = path("M%g,131 H%g" % (x - gap + 2, x - 8)) + g
        else:
            g = path("M196,131 H%g" % (x - 8)) + g
        g += ('<circle class="gatedot" cx="%g" cy="%g" r="5"/>' % (x + bw / 2.0, 186)
              + txt(x + bw / 2.0, 214, who, "goodt", "middle")
              + txt(x + bw / 2.0, 236, "human gate", "mut sm", "middle"))
        b.append(step(g))
    rx = x0 + 2 * (bw + gap) + bw / 2.0
    b.append(step(path("M%g,96 C%g,20 %g,20 %g,96" % (rx, rx, x0 + bw / 2.0, x0 + bw / 2.0), "conn r", "ahr")
                  + txt((rx + x0 + bw / 2.0) / 2.0, 36, "rework", "warnt", "middle")))
    b.append(step(txt(0, 300, "AI assists every step \u00b7 a person approves every gate", "kick")))
    return svg("".join(b), WW, 320, "The dev cycle from a ready story to done, with a human gate at each step")


def skills_map():
    rows = [("Idea \u2192 Vision", "idea-to-vision", "Product Owner"),
            ("Vision \u2192 Epic", "epic-creation", "Product Owner"),
            ("Epic \u2192 Stories", "story-mode", "Refinement"),
            ("Story \u2192 Plan", "plan-mode", "Tech lead"),
            ("Plan \u2192 Code", "code-generation", "Developer"),
            ("Code \u2192 Review", "review-mode", "Reviewer")]
    b = [step(txt(0, 20, "STEP", "kick") + txt(330, 20, "AI SKILL", "kick") + txt(700, 20, "HUMAN GATE", "kick"))]
    for i, (s, sk, g) in enumerate(rows):
        y = 38 + i * 70
        b.append(step(box(0, y, 300, 56, s, "", align="left", small=True)
                      + path("M308,%g H%g" % (y + 28, 322))
                      + box(330, y, 330, 56, sk, "", align="left", small=True, cls="fill")
                      + path("M668,%g H%g" % (y + 28, 682), "conn g", "ahg")
                      + box(700, y, 280, 56, g, "", align="left", small=True, cls="end")))
    return svg("".join(b), 990, 38 + 6 * 70, "Which AI skill supports each step and who approves it")


# ------------------------------------------------------------- section 7 ---
def ceremonies():
    b = []
    x0, wsc = 40, 660 / 10.0
    b.append('<path class="axis" d="M%g,250 H%g"/>' % (x0, x0 + 660))
    for d in range(11):
        b.append('<path class="axis" d="M%g,245 V255"/>' % (x0 + d * wsc))
    b.append(txt(x0, 288, "day 1", "mut sm")), b.append(txt(x0 + 660, 288, "day 10", "mut sm", "end"))
    ev = [("Sprint planning", 0, "Pick stories, set the goal", -1),
          ("Daily stand-up", 2.5, "Sync and surface blockers", 1),
          ("Refinement", 5, "Prepare the next stories", -1),
          ("Sprint review", 9, "Demo to the demand owner", 1),
          ("Retrospective", 10, "Improve the process", -1)]
    for t, d, s, side in ev:
        x = x0 + d * wsc
        y = 90 if side < 0 else 310
        b.append(step('<circle class="gatedot" cx="%g" cy="250" r="6"/>' % x
                      + '<path class="conn" d="M%g,250 V%g"/>' % (x, y + (70 if side < 0 else 0))
                      + box(max(0, min(x - 105, 750 - 210)), y, 210, 70, t, s, small=True,
                            cls="end" if "review" in t.lower() else "")))
    return svg("".join(b), 760, 400, "Where the Scrum ceremonies sit inside a two-week sprint")


def burnup():
    b = []
    x0, y0, w, h = 60, 340, 640, 280
    b.append('<path class="axis" d="M%g,%g V%g H%g"/>' % (x0, y0 - h, y0, x0 + w))
    b.append(txt(x0 - 10, y0 - h + 6, "points", "mut sm", "end"))
    b.append(txt(x0 + w, y0 + 50, "sprints", "mut sm", "end"))
    scope = [(0, 150), (1, 150), (2, 170), (3, 170), (4, 185), (5, 185), (6, 190)]
    done = [(0, 0), (1, 22), (2, 44), (3, 68), (4, 92), (5, 115), (6, 140)]
    sx = w / 6.0
    sy = h / 200.0

    def pts(d):
        return " ".join("%g,%g" % (x0 + p[0] * sx, y0 - p[1] * sy) for p in d)
    b.append(step('<polyline class="conn dash" points="%s" fill="none" marker-end=""/>' % pts(scope)
                  + txt(x0 + w - 6, y0 - 190 * sy - 14, "total scope", "mut", "end")))
    b.append(step('<polyline points="%s" fill="none" stroke="#4fe3c1" stroke-width="2.5"/>' % pts(done)
                  + txt(x0 + w - 6, y0 - 140 * sy - 16, "completed", "goodt", "end")))
    for i in range(7):
        b.append(txt(x0 + i * sx, y0 + 24, "S%d" % i, "mut sm", "middle"))
    b.append(step(box(0, 400, 360, 76, "Velocity", "points completed per sprint \u00b7 average of the last 3",
                      cls="fill", align="left")))
    b.append(step(box(390, 400, 360, 76, "Capacity", "people-days available this sprint",
                      align="left")))
    b.append(step(txt(0, 510, "A planning tool for the team \u2013 never a performance metric", "warnt")))
    return svg("".join(b), 760, 530, "Burn-up chart with total scope and completed work")


def milestones():
    ms = [("MVP", "Prove value on replayed demands", "Demand registered in JIRA, questionnaire sent", "end"),
          ("Pilot", "One demand owner, real demands", "Gaps flagged \u00b7 nothing sent unapproved", "fill"),
          ("GA", "All owners, fully auditable", "Commercials live \u00b7 100% JIRA completeness", "gold")]
    b = []
    for i, (t, goal, exit_, cls) in enumerate(ms):
        x = i * 470
        g = box(x, 40, 430, 180, "", "", cls=cls)
        g += txt(x + 28, 86, t.upper(), "kick")
        g += txt(x + 28, 128, goal, "inkt")
        g += txt(x + 28, 164, "Exit criteria", "mut sm")
        g += txt(x + 28, 192, exit_, "mut")
        if i:
            g = path("M%g,130 H%g" % (x - 40 + 2, x - 8)) + g
        b.append(step(g))
    b.append(step(txt(0, 280, "A milestone is a business checkpoint with exit criteria \u2013 not a date on its own", "kick")))
    return svg("".join(b), WW, 300, "Three milestones with their goal and exit criteria")


def roadmap():
    plan_a = ["E1 Connectors", "E1 Connectors", "E2 Model router", "E4 State & coordinator",
              "E7 Reviewer & approvals", "E7 Reviewer & approvals", "E9 Triage", "E10 Feasibility",
              "E11 Commercial", "Hardening"]
    plan_b = ["E1 Connectors", "E3 Intake", "E3 Intake", "E5 Questionnaire & gaps",
              "E5 Questionnaire & gaps", "E6 Alignment", "E8 BRD / DDS", "E8 BRD / DDS",
              "E12 Handoff & dashboard", "Hardening"]
    b = []
    x0, cw, gap = 120, 116, 10
    for i in range(10):
        b.append(step(txt(x0 + i * (cw + gap) + cw / 2.0, 24, "S%d" % (i + 1), "mut sm", "middle")))
    for li, (lane, name) in enumerate(((plan_a, "Team A"), (plan_b, "Team B"))):
        y = 40 + li * 86
        b.append(step(txt(0, y + 44, name, "kick")))
        for i, t in enumerate(lane):
            b.append(step(box(x0 + i * (cw + gap), y, cw, 68, "", "", cls="fill" if li == 0 else "")
                          + '<foreignObject x="%g" y="%g" width="%g" height="64">'
                            '<div xmlns="http://www.w3.org/1999/xhtml" style="font:600 12px Segoe UI,sans-serif;'
                            'color:#e9edf6;padding:8px 9px;line-height:1.25">%s</div></foreignObject>'
                          % (x0 + i * (cw + gap), y + 2, cw, t)))
    for lbl, idx, cls in (("MVP", 2, "goodt"), ("Pilot", 6, "goodt"), ("GA", 9, "goodt")):
        x = x0 + idx * (cw + gap) + cw + gap / 2.0
        b.append(step('<path class="conn g dash" d="M%g,14 V%g"/>' % (x, 218)
                      + txt(x, 242, lbl, cls, "middle")))
    b.append(step(txt(0, 290, "Illustrative plan \u00b7 two teams \u00b7 two-week sprints \u00b7 re-checked at every review", "mut")))
    return svg("".join(b), WW, 310, "Release plan: two team lanes across ten sprints with three milestones")


def traceability():
    items = [("Idea", "one line"), ("Vision", "outcome"), ("Epic E5", "capability"),
             ("Story S5.3", "sprint value"), ("Plan", "phases"), ("Commit / PR", "reviewed"),
             ("Tests", "criteria 1\u20135"), ("Done", "PO accepted")]
    b = []
    bw, gap = 150, 28
    for i, (t, s) in enumerate(items):
        x = i * (bw + gap)
        g = box(x, 40, bw, 74, t, s, cls="end" if i == len(items) - 1 else "", small=True)
        if i:
            g = path("M%g,77 H%g" % (x - gap + 2, x - 8)) + g
        b.append(step(g))
    b.append(step(path("M%g,114 C%g,190 %g,190 %g,114" % (7 * (bw + gap) + bw / 2.0,
                                                          7 * (bw + gap) + bw / 2.0, bw / 2.0, bw / 2.0),
                       "conn g", "ahg")
                  + txt(WW / 2.0, 206, "\u201cWhy does this code exist?\u201d \u2013 walk the chain back to Sabine\u2019s problem",
                        "goodt", "middle")))
    return svg("".join(b), WW, 230, "Traceability chain from idea to done")


# ---------------------------------------------------------------- part B ---
def lab_flow(stages, out):
    b = []
    bw, gap = 150, 30
    for i, (t, s) in enumerate(stages):
        y = 20 + i * 104
        g = box(0, y, 300, 76, t, s, align="left", cls="fill" if i == 0 else "")
        if i:
            g = path("M150,%g V%g" % (y - 28, y - 4)) + g
        b.append(step(g))
    y = 20 + (len(stages) - 1) * 104 + 76
    b.append(step(path("M150,%g V%g" % (y + 2, y + 40), "conn g", "ahg")
                  + box(0, y + 44, 420, 70, out[0], out[1], align="left", cls="end")))
    return svg("".join(b), 430, y + 130, "Lab flow")


def problem_bars():
    rows = [("LoDA-held time per demand", 2.0, "bar r", "25\u201330 days"),
            ("Manual effort per demand", 1.4, "bar", "~30 hours"),
            ("Approval turnaround", 1.0, "bar", "5\u201310 days")]
    b = [step(txt(0, 24, "WHERE THE TIME GOES INSIDE LODA", "kick"))]
    for i, (t, v, cls, lbl) in enumerate(rows):
        y = 56 + i * 76
        b.append(step(txt(0, y + 36, t, "inkt")
                      + '<rect class="%s" x="330" y="%g" width="%g" height="44" rx="8"/>' % (cls, y + 6, v * 150)
                      + txt(342 + v * 150, y + 36, lbl, "mut")))
    b.append(step(txt(0, 310, "WHAT SABINE\u2019S QUESTIONNAIRE CAME BACK WITH", "kick")))
    qs = ["Access roles \u2014 \u201cTBD\u201d", "Data classification \u2014 blank",
          "Integrations \u2014 \u201cto be clarified\u201d", "Target date \u2014 \u201cbefore year-end close\u201d",
          "SAP company codes \u2014 not stated"]
    for i, q in enumerate(qs):
        x = (i % 2) * 380
        y = 340 + (i // 2) * 56
        b.append(step(box(x, y, 360, 44, q, "", align="left", small=True, cls="ghost")))
    return svg("".join(b), 760, 510, "LoDA-held time, manual effort and the gaps in the returned questionnaire")


def personas():
    b = []
    b.append(step(box(0, 20, 360, 150, "", "", cls="end")
                  + txt(26, 58, "THE USER WE BUILD FOR", "kick")
                  + txt(26, 102, "Sabine", "bigt") + txt(26, 134, "Finance Ops \u00b7 Business Partner", "mut")
                  + txt(26, 158, "\u201c4M supplier invoices off the shared drive.\u201d", "mut")))
    b.append(step(box(400, 20, 360, 150, "", "", cls="hot")
                  + txt(426, 58, "THE REASON FOR THE GATES", "kick")
                  + txt(426, 102, "The approvers", "bigt")
                  + txt(426, 134, "Demand Owner \u00b7 Architect / TPO \u00b7 Manager", "mut")
                  + txt(426, 158, "\u201cNothing leaves LoDA until I approve it.\u201d", "mut")))
    b.append(step(txt(0, 230, "EVERY SECTION TODAY COMES BACK TO THESE TWO", "kick")))
    pairs = [("Sabine", "drives the value \u2013 vision, epics, stories"),
             ("Approvers", "drive the controls \u2013 evidence, gates, audit trail")]
    for i, (a, t) in enumerate(pairs):
        b.append(step(box(0, 260 + i * 80, 760, 62, t, "", num=a, align="left", small=True)))
    return svg("".join(b), 760, 350, "The two personas used throughout the training")

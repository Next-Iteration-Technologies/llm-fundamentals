# -*- coding: utf-8 -*-
"""Part A - concept slides."""

from core import slide, concept, cards, table, compare, quote, section, svg
import diagrams as D

G0 = "Opening"
G1 = "1 \u00b7 What is SDLC"
G2 = "2 \u00b7 SDLC types"
G3 = "3 \u00b7 Agile end to end"
G4 = "4 \u00b7 Epic"
G5 = "5 \u00b7 Story"
G6 = "6 \u00b7 Dev cycle"
G7 = "7 \u00b7 Sprints & milestones"


def wide(dia, cap="", foot="", tall=False):
    cls = "wdia" + (" tall" if tall else "") + (" hasfoot" if foot else "")
    o = ['<div class="%s">' % cls]
    if cap:
        o.append('<div class="cap l">%s</div>' % cap)
    o.append(dia)
    if foot:
        o.append('<p class="sub step" style="margin-top:20px;font-size:20px;max-width:1300px">%s</p>' % foot)
    o.append('</div>')
    return "".join(o)


def build():
    S = []

    # ---------------------------------------------------------- opening ---
    hero = """<div class="flow">
      <div class="chip step"><div class="dot"></div><b>Idea</b><small>Vision</small></div>
      <div class="chip step"><div class="dot"></div><b>Epic</b><small>Outcome</small></div>
      <div class="chip step"><div class="dot"></div><b>Story</b><small>INVEST</small></div>
      <div class="chip step"><div class="dot"></div><b>Plan</b><small>Design</small></div>
      <div class="chip step"><div class="dot"></div><b>Code</b><small>Small diffs</small></div>
      <div class="chip step gate"><div class="dot"></div><b>Review</b><small>Human gate</small></div>
      <div class="chip step"><div class="dot"></div><b>Test</b><small>From criteria</small></div>
      <div class="chip step"><div class="dot"></div><b>Done</b><small>Accepted</small></div></div>"""
    S.append(slide(
        "Title", G0,
        "Today we walk one real product idea from a rough idea all the way to reviewed code. First we learn the "
        "classic SDLC vocabulary, then we do it hands-on with AI skills - but the thinking stays ours.",
        '<h1 style="margin-top:30px">SDLC:<br><span class="grad">From Idea to Done</span></h1>'
        '<p class="sub">Traditional foundations, Agile in practice, AI-enabled delivery. '
        'One running example: the DC Flow Demand Assistant.</p>' + hero,
        label="AI-enabled SDLC|Trainer deck"))

    S.append(slide(
        "Agenda", G0,
        "The first half gives you the language. The second half is four labs, each producing the input for the next "
        "one. Roughly two hours of concepts, then the hands-on blocks.",
        cards([("01", "What is SDLC", "Phases, roles, artifacts"),
               ("02", "SDLC types", "Waterfall and Agile, compared"),
               ("03", "Agile end to end", "Inception, epic map, estimation"),
               ("04", "Epic", "What it is and why it matters"),
               ("05", "Story", "INVEST and Given / When / Then"),
               ("06", "Dev cycle", "Plan, code, review, test"),
               ("07", "Sprints & milestones", "Cadence, velocity, releases"),
               ("08", "Four labs", "Idea map, epic, stories, dev cycle", "acc")], cols=4),
        label="Agenda", heading="Concepts first. <span class=\"grad\">Then you build it.</span>"))

    S.append(slide(
        "The problem", G0,
        "This is the pain. A demand takes two to three months before development starts, and about 25 to 30 days of "
        "that is LoDA's own time: chasing the questionnaire, writing minutes and waiting on approvals. Confirm the "
        "baseline against real JIRA timestamps before the session.",
        concept("The process is sound. The handovers are not.",
                "Every stage waits for a person to notice it. Gaps surface one at a time, and approvals sit in inboxes "
                "with no visibility.",
                ["Questionnaire gaps found over about three rounds",
                 "Call briefs and minutes take 2\u20134 hours per call",
                 "Complex demands need two approvals, with no reminders"],
                D.problem_bars(), cap="Baseline \u00b7 to be validated against JIRA",
                stat=("25\u201330", "bad", "days of LoDA-held time per demand,<br>inside a 2\u20133 month cycle (estimated)")),
        label="Running example|LoDA Demand Handling", heading="Weeks of waiting between the steps"))

    S.append(slide(
        "The idea", G0,
        "Keep these two in mind. Sabine is the Business Partner we build for. The approvers are the reason every "
        "decision stays human. The governing rule all day: AI prepares the evidence, people make the decisions.",
        concept("One sentence everybody can repeat",
                "Run LoDA's demand process end to end, preparing the evidence at every step - so people decide faster, "
                "not less.",
                ["AI prepares the evidence, people make the decisions",
                 "The process does not change - the waiting does",
                 "Every step, decision and reason logged in JIRA"],
                D.personas(), cap="Two parties drive the whole day",
                anchor_kicker="The idea in one line"),
        label="Running example|The idea", heading="One idea. <span class=\"grad\">One hard rule.</span>"))

    # ------------------------------------------------------- section 1 ---
    S.append(slide(
        "Part A", G1,
        "We start with the vocabulary. Everything in the labs later uses these words precisely, so it is worth "
        "getting them straight now.",
        section("A", "Concepts", "SDLC, its types, and the Agile path from inception to a running sprint."),
        label="Part A"))

    S.append(slide(
        "What is SDLC", G1,
        "SDLC is not a tool or a document template. It is the agreed way a team turns an idea into working software - "
        "who does what, in what order, and how we know it is done. Ask the room: who has worked on a project where "
        "nobody knew why a feature existed?",
        '<div class="defbox step"><div class="term">Software Development Life Cycle</div>'
        '<div class="mean">A structured process to plan, build, test, deliver and maintain software - '
        'so the team builds the right product, builds it right, and delivers it predictably.</div></div>'
        + cards([("", "Shared understanding", "Instead of unclear requirements"),
                 ("", "Predictable delivery", "Instead of surprise delays"),
                 ("", "Quality built in", "Instead of defects found late"),
                 ("", "Traceability", "Instead of \u201cwho decided this?\u201d"),
                 ("", "A repeatable team process", "Instead of hero developers", "acc")], cols=5),
        label="Section 1|Definition", heading="An agreed path from idea to working software"))

    S.append(slide(
        "The seven phases", G1,
        "Every SDLC model has these phases. What changes between models is the order, how big each step is, and how "
        "often we loop.",
        concept("The phases never disappear",
                "Waterfall, Agile or anything in between - the same seven activities happen. Only their order and "
                "their size change.",
                ["Requirements and analysis define the problem",
                 "Design and implementation create the solution",
                 "Testing, deployment and maintenance keep it alive"],
                D.sdlc_phases_circle(), cap="Seven phases, every model"),
        label="Section 1|Phases", heading="Seven phases. <span class=\"grad\">Different order, same work.</span>"))

    S.append(slide(
        "Phases on the example", G1,
        "Same phases, our example. Notice how each phase produces an artifact the next phase consumes. If a phase "
        "produces nothing, it did not happen.",
        table(["Phase", "DC Flow example", "Artifact"],
              [["<b>Requirements</b>", "Sabine's demand must reach triage without weeks of chasing", "Vision / epic"],
               ["<b>Analysis</b>", "Which steps can be automated? Which must stay human?", "Automation levels, risk list"],
               ["<b>Design</b>", "Coordinator, six agents, tools, reviewer, approval service", "Architecture diagram"],
               ["<b>Implementation</b>", "Gap detection, JIRA and mail connectors", "Code, pull requests"],
               ["<b>Testing</b>", "Missing / vague / not stated / complete cases", "Test cases, reports"],
               ["<b>Deployment</b>", "Pilot with one demand owner", "Release notes"],
               ["<b>Maintenance</b>", "New templates, model updates, past-demand ingest", "Backlog, incidents"]],
              colcls=["", "m", "g"])
        + wide(D.artifact_chain()),
        label="Section 1|Applied", heading="The same phases on DC Flow"))

    S.append(slide(
        "Roles", G1,
        "In small teams one person wears several hats. With AI, the roles stay - the AI assists each role, it does "
        "not replace accountability.",
        concept("Every handover has an owner",
                "A role is not a job title. It is who is accountable when that artifact is wrong.",
                ["One owner per artifact, not one owner per person",
                 "Small teams: one person wears several hats",
                 "AI assists a role - it never owns accountability"],
                D.roles_flow(), cap="Who owns which handover", wide=True),
        label="Section 1|Roles", heading="Who owns what"))

    # ------------------------------------------------------- section 2 ---
    S.append(slide(
        "SDLC models", G2,
        "Mention the others briefly so people know they exist. The V-Model is still common in regulated and "
        "automotive contexts. Today we go deep on Waterfall and Agile only.",
        cards([("01", "Waterfall", "Sequential, phase by phase, signed off", "acc"),
               ("02", "V-Model", "Waterfall with a test level mirrored to each design level"),
               ("03", "Iterative", "Build in pieces, refine each round"),
               ("04", "Spiral", "Risk-driven iterations"),
               ("05", "Agile", "Short cycles, working software early, change welcome", "acc")], cols=5)
        + wide(D.flow([("Predictability", "fixed scope"), ("Risk control", "early feedback"),
                       ("Speed of learning", "short loops"), ("Cost of change", "how late is too late")],
                      h=150),
               cap="Choose a model by these four forces",
               foot="Today we go deep on two: <b>Waterfall</b> and <b>Agile</b>."),
        label="Section 2|Overview", heading="Five models. <span class=\"grad\">Two matter today.</span>"))

    S.append(slide(
        "Waterfall", G2,
        "Waterfall assumes requirements are known and stable. It's like building a bridge: you don't change the "
        "design once the concrete is poured. For DC Flow, the demand owner sees it for the first time after about "
        "seven months. If we misunderstood what a usable draft looks like, we find out at UAT - the most expensive "
        "moment.",
        concept("Building a bridge",
                "The design is fixed before the concrete is poured. Changing it later is expensive.",
                ["Each phase is signed off before the next starts",
                 "Heavy upfront documentation",
                 "Change after sign-off becomes a change request"],
                D.waterfall(), cap="Each phase hands off - no skipping ahead",
                stat=("~28", "bad", "week of first user feedback<br>for DC Flow (Illustrative)")),
        label="SDLC types|Waterfall", heading="One phase at a time. <span class=\"grad\">Feedback at the end.</span>"))

    S.append(slide(
        "Waterfall timeline", G2,
        "Roughly 30 weeks before anyone outside the team touches it. The testing phase gets squeezed whenever "
        "implementation runs late - and it always runs late.",
        table(["Phase", "Duration", "Output"],
              [["<b>Requirements</b>", "4 weeks", "Full BRD for all 12 capabilities"],
               ["<b>Analysis &amp; Design</b>", "6 weeks", "Complete architecture and specifications"],
               ["<b>Implementation</b>", "12 weeks", "The entire assistant built"],
               ["<b>Testing</b>", "6 weeks", "System integration test, user acceptance test"],
               ["<b>Deployment</b>", "2 weeks", "Big-bang go-live"],
               ["<b>Total</b>", "<b>~30 weeks</b>", "<b>First user feedback in week ~28</b>"]],
              colcls=["", "b", "m"])
        + '<p class="sub step" style="font-size:20px">Illustrative figures for a two-team effort. '
          'The shape matters more than the numbers.</p>',
        label="SDLC types|Waterfall", heading="Thirty weeks before a user touches it"))

    S.append(slide(
        "Waterfall trade-offs", G2,
        "Waterfall is not bad. It fits when requirements truly are fixed - a regulatory report with a known format, "
        "a migration with a fixed target. An AI assistant is the opposite: we learn how good a draft has to be only "
        "once owners start approving them.",
        compare("Pain points", "What it costs",
                ["Feedback arrives only at acceptance testing",
                 "Change after sign-off is expensive",
                 "Testing gets squeezed at the end",
                 "Risk is discovered late",
                 "Handovers lose context"],
                "Strengths", "What it buys",
                ["Clear scope and a plan you can contract on",
                 "Strong documentation",
                 "Easy to manage with fixed-price suppliers",
                 "Fits stable, regulated work",
                 "Predictable staffing"])
        + '<p class="sub step" style="font-size:21px">Fits a fixed, well-understood problem. '
          'An AI assistant is <b>not</b> that problem.</p>',
        label="SDLC types|Waterfall", heading="Not bad - just built for a stable problem"))

    S.append(slide(
        "Agile", G2,
        "\u201cOver\u201d doesn't mean \u201cinstead of\u201d. We still document and plan - just enough, just in time. "
        "The sprint review is where the demand owner uses the assistant: every two weeks, not after seven months.",
        concept("The owner tries it every sprint",
                "At each sprint review a real demand owner runs a real demand through the assistant, and the team "
                "adjusts what comes next.",
                ["Working software in short iterations, typically two weeks",
                 "Responding to change over following a plan",
                 "Scrum: sprints and ceremonies \u00b7 Kanban: flow and WIP limits"],
                D.sprint_loop(), cap="The sprint loop - repeat until Done",
                stat=("~4", "good", "week of first user feedback<br>instead of week ~28 (Illustrative)")),
        label="SDLC types|Agile", heading="Short loops. <span class=\"grad\">Learn every two weeks.</span>"))

    S.append(slide(
        "Agile timeline", G2,
        "Same product, roughly the same total effort - but value and learning arrive early, and we can change "
        "priorities every sprint. Ask the room which model fits DC Flow better, and why.",
        wide(D.timeline_compare(), cap="Same product, same effort - very different learning curve",
             foot="The question is not \u201cwhich is faster?\u201d but <b>\u201chow early do we find out we were "
                  "wrong?\u201d</b>"),
        label="SDLC types|Side by side", heading="Week 28 versus <span class=\"grad\">week 4</span>"))

    S.append(slide(
        "Waterfall vs Agile", G2,
        "Expected answer from the room: Agile - how good a draft has to be before an owner will approve it only "
        "shows up once owners start approving them.",
        table(["Aspect", "Waterfall", "Agile"],
              [["Planning", "Upfront and complete", "Rolling, just in time"],
               ["Delivery", "Once, at the end", "Every sprint"],
               ["Change", "A change request", "Welcome - reprioritise"],
               ["Feedback", "Late, at acceptance testing", "Continuous, at sprint review"],
               ["Documentation", "Heavy", "Lightweight and living"],
               ["Risk", "Discovered late", "Discovered early"],
               ["Best for", "Stable, fixed scope", "Uncertain, evolving scope"]],
              colcls=["", "r", "g"])
        + '<p class="sub step" style="font-size:21px">Which one fits DC Flow - and why?</p>',
        label="SDLC types|Comparison", heading="Choose by how much you already know"))

    # ------------------------------------------------------- section 3 ---
    S.append(slide(
        "The Agile flow", G3,
        "This is the map for the rest of the day. Inception sets direction, the epic map shows the whole product, "
        "estimation and milestones make it plannable, and sprints deliver it story by story.",
        wide(D.agile_pipeline(), cap="From inception to done",
             foot="Everything above the line happens <b>once per product</b>. "
                  "Everything below it repeats <b>every sprint</b>."),
        label="Section 3|The flow", heading="The path we follow for the rest of the day"))

    S.append(slide(
        "Inception", G3,
        "A team that ships every output but changes no outcome has failed. Inception forces us to agree what success "
        "looks like before we write code. It takes days, not months.",
        concept("Outcomes, not outputs",
                "\u201cThe assistant is deployed\u201d is an output. \u201cLoDA-held time per demand drops from 25\u201330 "
                "days to 5\u201d is an outcome.",
                ["A short kick-off: days, not months",
                 "Agree why, what, and how we measure success",
                 "Produces the vision, the epic map and a rough estimate"],
                D.outcomes_vs_outputs(), cap="What inception produces"),
        label="Section 3|Inception", heading="Start with the change you want to see"))

    S.append(slide(
        "The inception week", G3,
        "This is the Lean Inception, designed by Paulo Caroli at Thoughtworks - the same lineage as the Agile "
        "Inception Deck. The point to land: every activity has a deliverable. Nothing is a discussion that ends "
        "in nothing. Each box on the left produces the box on its right, and each outcome feeds the next day. "
        "Note what is deliberately absent - architecture, team charters and estimates. Lean Inception strips "
        "those out to fit a week; a classic inception adds them back.",
        wide(D.lean_inception_week(), cap="Lean Inception \u00b7 activity \u2192 outcome",
             foot="The week is <b>timeboxed</b>: five days, not five weeks. The output is not a document set - "
                  "it is a room full of people who agree on the same MVP."),
        label="Section 3|Inception", heading="Nine activities, nine outcomes, one week"))

    S.append(slide(
        "What the week produced", G3,
        "Walk down the right-hand column. Everything in the rest of section 3 came out of this week: the vision "
        "slide next is row 1, the scope line is row 2, the personas are row 3, and the epic map is rows 7 to 9. "
        "That is the message - the epic map is not invented, it is the Sequencer plus the MVP Canvas. Ask the "
        "room which row they think is hardest. It is usually row 5, the technical review, because that is where "
        "the constraints bite.",
        table(["Activity", "Outcome", "DC Flow result"],
              [["Write the vision", "Product Vision",
                "Run the demand process end to end, evidence ready at every step"],
               ["Is / Is not, Does / Does not", "Scope boundary",
                "<b>Is</b> an assistant across the five DC stages &nbsp;\u00b7&nbsp; "
                "<b>Is not</b> a replacement for the Demand Owner"],
               ["Describe the personas", "Personas",
                "Sabine (Business Partner), Demand Owner, Demand Manager, Technical Reviewer"],
               ["Discover the features", "Feature list",
                "Classify mail, register demand, chase gaps, draft minutes, check BRD / DDS, track SA and PO"],
               ["Technical, UX &amp; business review", "Effort, value, confidence",
                "Local models only, JIRA is the source of truth, Windows on-prem, no Docker"],
               ["Show the user journeys", "Journey per persona",
                "Intake \u2192 Alignment &amp; Triage \u2192 Requirements \u2192 Commercials \u2192 Start"],
               ["Display features in journeys", "Features on the journey",
                "Every feature pinned to one of the five stages - gaps become obvious"],
               ["Sequence the features", "Sequencer",
                "The three lines you will see on the epic map: MVP \u00b7 Pilot \u00b7 GA"],
               ["Build the MVP Canvas", "MVP Canvas",
                "MVP = E1 Connectors + E2 Model router + E3 Intake, proving 25\u201330 days \u2192 \u2264 5 days"]],
              size="sm", colcls=["", "m", ""]),
        label="Section 3|Inception", heading="The same nine activities, run for DC Flow"))

    S.append(slide(
        "The vision", G3,
        "The baseline is estimated and must be validated against JIRA timestamps in the first four weeks - that is "
        "risk R4 in the epic. Note the 100% JIRA completeness outcome: it drives a whole set of epics later.",
        '<div class="defbox step"><div class="term">Vision</div><div class="mean">Run LoDA\u2019s demand process end '
        'to end with the evidence prepared at every step - so a demand reaches the Product Team in days, and every '
        'decision stays with a named person.</div></div>'
        + table(["Outcome", "Metric", "Baseline \u2192 Target"],
                [["Faster internal handling", "LoDA-held time per demand", "25\u201330 days \u2192 \u2264 5 days"],
                 ["Less manual effort", "Total human effort per demand", "~30 hrs \u2192 \u2264 8 hrs"],
                 ["Fewer questionnaire rounds", "Follow-up rounds per demand", "~3 \u2192 \u2264 1.5"],
                 ["More capacity, same team", "Demands handled per month", "10\u201330 \u2192 30+"],
                 ["Full auditability", "Steps and closure reasons logged in JIRA", "partial \u2192 100%"]],
                size="sm", colcls=["", "m", "g"])
        + '<p class="sub step" style="font-size:19px"><b>In scope:</b> all five DC stages, from intake to the start '
          'notification &nbsp;\u00b7&nbsp; <b>Out of scope:</b> changing the process itself, Business Partner '
          'response time, SAP integration &nbsp;\u00b7&nbsp; Baseline estimated, to be validated.</p>',
        label="Section 3|Inception", heading="Vision, outcomes and the measures that prove them"))

    S.append(slide(
        "Risks become epics", G3,
        "Every risk here becomes an epic. That is how inception feeds the epic map - the map is not invented, it is "
        "derived from scope plus risks.",
        wide(D.risk_to_epic(), cap="Inception risks drive the backlog",
             foot="A risk with no epic is a risk nobody owns."),
        label="Section 3|Inception", heading="Every risk you name turns into work"))

    S.append(slide(
        "What is an epic map", G3,
        "Similar to a story map, but one level higher. Teams put sticky notes on a wall: capabilities across, "
        "releases down. Draw a horizontal line - everything above it is the MVP.",
        concept("Sticky notes on a wall",
                "Capabilities run left to right, releases run top to bottom. One glance shows the whole product.",
                ["Shows the whole product, not 300 loose stories",
                 "Slice releases horizontally with a line",
                 "Makes gaps and dependencies visible"],
                D.epic_map_concept(), cap="Capabilities across, releases down"),
        label="Section 3|Epic map", heading="The whole product on one wall"))

    S.append(slide(
        "The LoDA epic map", G3,
        "Note how much of the map is platform work. On a self-hosted stack the connectors, model router, reviewer "
        "and approval service have to be built before any functional epic can finish - that is why they sit in the "
        "MVP and early Pilot.",
        wide(D.loda_epic_map(), cap="12 epics \u00b7 4 capability areas \u00b7 3 milestones", tall=True),
        label="Section 3|Epic map", heading="Twelve epics, three milestones",
        sub="The reviewer and approval service land in the <b>Pilot</b> \u2013 nothing may reach a Business Partner "
            "unapproved. Illustrative split."))

    S.append(slide(
        "Why estimate early", G3,
        "At epic level we know too little for precise estimates. Precision is fake at this stage - a range with a "
        "confidence level is honest.",
        concept("Rough, but honest",
                "A range with a confidence level beats a precise number that everybody knows is invented.",
                ["Estimate relative size, not hours",
                 "Used for prioritisation, release planning and funding",
                 "Always state a range and a confidence level"],
                D.estimation_scales(), cap="Two scales, two levels"),
        label="Section 3|Estimation", heading="How big, roughly - <span class=\"grad\">and how sure are we?</span>"))

    S.append(slide(
        "The high-level estimate", G3,
        "Low confidence on triage and the commercial package - both depend on a curated past-demand library that "
        "does not exist yet. Flag them as risks and plan a spike early. This is also the team's first project on "
        "this stack, which widens every range.",
        table(["Epic", "Size", "Sprints", "Confidence"],
              [["E1 Connectors: JIRA, Mail, Teams", '<span class="tag l">L</span>', "2\u20133", "Medium"],
               ["E2 Model router &amp; masking", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E3 Intake &amp; registration", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E4 State &amp; coordinator", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E5 Questionnaire &amp; gap detection", '<span class="tag l">L</span>', "2\u20133", "Medium"],
               ["E6 Alignment call support", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E7 Reviewer &amp; approval service", '<span class="tag l">L</span>', "2\u20133", "Medium"],
               ["E8 BRD / DDS completeness", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E9 Triage &amp; dual approval", '<span class="tag l">L</span>', "2\u20133", "<b>Low</b>"],
               ["E10 Feasibility &amp; baseline", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E11 Commercial package", '<span class="tag l">L</span>', "2\u20133", "<b>Low</b>"],
               ["E12 Handoff, SA / PO &amp; dashboard", '<span class="tag m">M</span>', "1\u20132", "Medium"]],
              size="xs", colcls=["", "", "m", "m"])
        + '<p class="sub step" style="font-size:19px">Rough total <b>18\u201328 sprint-team units</b> \u2192 with two '
          'teams in parallel, about <b>9\u201314 sprints</b>. Replace this with a real figure after two sprints of '
          'measured velocity.</p>',
        label="Section 3|Estimation", heading="Sizes, ranges and where we are guessing"))

    # ------------------------------------------------------- section 4 ---
    S.append(slide(
        "What is an epic", G4,
        "An epic answers \u201cwhat capability do we deliver and why\u201d. Stories answer \u201cwhat does a user get "
        "in this sprint\u201d. If it fits in one sprint it was never an epic.",
        concept("Too big for one sprint",
                "An epic is a large body of work that delivers one clear business outcome, broken down into stories.",
                ["Spans several sprints, sometimes several teams",
                 "Delivers an outcome, not a component",
                 "Always broken down before it is built"],
                D.hierarchy(), cap="Initiative \u2192 Epic \u2192 Story \u2192 Task"),
        label="Section 4|Definition", heading="A capability, not a component"))

    S.append(slide(
        "Why epics matter", G4,
        "Without epics, the backlog becomes 300 unrelated stories and nobody can see the product anymore. Epics are "
        "how the roadmap and the backlog stay the same thing.",
        cards([("01", "Alignment", "One shared description of the outcome everybody can point at"),
               ("02", "Prioritisation", "You can compare and order big chunks of value"),
               ("03", "Roadmap &amp; funding", "Milestones and budget are planned at this level"),
               ("04", "Traceability", "Idea \u2192 epic \u2192 story \u2192 commit \u2192 test"),
               ("05", "Scope control", "Clear in and out of scope stops the drift", "acc")], cols=5)
        + wide(D.flow([("300 loose stories", "nobody sees the product"), ("Group into epics", "by outcome"),
                       ("12 epics", "the product at a glance"), ("Roadmap", "milestones and funding")], h=150),
               cap="What epics buy you"),
        label="Section 4|Why", heading="Without epics the backlog stops making sense"))

    S.append(slide(
        "Anatomy of an epic", G4,
        "This is also the structure the epic-creation skill produces in Lab 2. If a section is empty, that is a "
        "question for the Product Owner, not a gap to fill in with a guess.",
        concept("A card you can review in two minutes",
                "If a reviewer cannot tell what is out of scope and how you will measure success, the epic is not ready.",
                ["Problem and outcome before any solution",
                 "Out of scope is as important as in scope",
                 "NFRs and risks belong on the card"],
                D.epic_anatomy(), cap="What the card must contain"),
        label="Section 4|Structure", heading="What a good epic contains"))

    S.append(slide(
        "Example epic: E5", G4,
        "This is the epic we use in all labs. Notice that sending the follow-up is explicitly out of scope here - "
        "approval belongs to E7. Clear boundaries prevent scope creep.",
        table(["Section", "E5 \u00b7 Questionnaire &amp; gap detection"],
              [["<b>Problem</b>", "Gaps are found one at a time across about three rounds, adding 1\u20133 weeks per demand."],
               ["<b>Outcome</b>", "Every gap in a returned questionnaire is flagged at once and asked in a single approved follow-up."],
               ["<b>Users</b>", "Demand Owner \u00b7 Business Partner (Sabine) receives the result"],
               ["<b>In scope</b>", "Send the pre-filled questionnaire \u00b7 merge replies \u00b7 classify missing, vague and "
                                   "not stated \u00b7 draft one consolidated follow-up \u00b7 remind and escalate"],
               ["<b>Out of scope</b>", '<span style="color:#ff7a7a">Approving or sending the follow-up (that is E7) '
                                       '\u00b7 BRD / DDS checks (E8) \u00b7 triage (E9)</span>'],
               ["<b>Acceptance</b>", "Every mandatory field is classified with a reason \u00b7 one follow-up covers all gaps "
                                     "\u00b7 nothing leaves LoDA without owner approval \u00b7 escalation after three rounds"],
               ["<b>NFRs</b>", "Draft ready within 30 minutes of the reply \u00b7 local model only \u00b7 personal data masked "
                               "before the model \u00b7 every step written to JIRA"],
               ["<b>Dependencies</b>", "E1 Mail and JIRA connectors \u00b7 E2 Model router \u00b7 approved questionnaire template"],
               ["<b>Risks</b>", "Vagueness is a judgement call \u00b7 replies arrive split across several emails"],
               ["<b>Size</b>", '<span class="tag l">L</span> &nbsp; <span class="tag pilot">Pilot</span>']],
              size="xs", colcls=["b", ""]),
        label="Section 4|Worked example", heading="E5 \u00b7 Questionnaire &amp; gap detection"))

    # ------------------------------------------------------- section 5 ---
    S.append(slide(
        "What is a story", G5,
        "The \u201cso that\u201d is the most important part - it tells us why, and lets the team find a simpler way to "
        "deliver the benefit. A story is a promise of a conversation, not a full specification.",
        concept("A promise of a conversation",
                "The card is short on purpose. The detail is agreed between the Product Owner, the developer and QA.",
                ["The smallest unit of user value in one sprint",
                 "As a \u2026 I want \u2026 so that \u2026",
                 "Card, conversation, confirmation"],
                D.three_cs(), cap="The three Cs"),
        label="Section 5|Definition", heading="Small, valuable, and testable"))

    S.append(slide(
        "INVEST", G5,
        "INVEST is a checklist, not a law. If a story fails Estimable, you probably need a spike first. If it fails "
        "Small, split it using the patterns on the next slide.",
        concept("Six questions before you commit",
                "Run every story through the six letters at refinement. The letter that fails tells you what to fix.",
                ["Fails Estimable? Run a spike first",
                 "Fails Small? Split it",
                 "Fails Testable? The acceptance criteria are missing"],
                D.invest_tiles(), cap="Independent \u00b7 Negotiable \u00b7 Valuable \u00b7 Estimable \u00b7 Small \u00b7 Testable",
                wide=True),
        label="Section 5|Quality", heading="INVEST - six checks on every story"))

    S.append(slide(
        "Acceptance criteria", G5,
        "Good acceptance criteria are the bridge between the Product Owner and QA. In Lab 4 we will generate tests "
        "straight from them - which only works if they are specific.",
        concept("Written before the code",
                "Each criterion states a context, an action and an expected outcome - so it can only pass or fail.",
                ["Cover the happy path, the edge cases and the errors",
                 "Each criterion becomes at least one test",
                 "No criterion, no test - no test, not done"],
                D.gwt_flow(), cap="Given / When / Then", wide=True),
        label="Section 5|Acceptance", heading="Given, When, Then"))

    S.append(slide(
        "Example story: S5.3", G5,
        "Notice criterion 5 - nothing is sent automatically. That is the governing rule of the whole product. "
        "Criterion 4 is the one teams always forget: what happens when there is nothing to flag.",
        '<div class="defbox step" style="margin-top:22px;padding:22px 30px"><div class="mean" style="font-size:23px">'
        '<b>As a</b> demand owner &nbsp;<b>I want</b> every gap in a returned questionnaire flagged in one place '
        '&nbsp;<b>so that</b> I can ask the Business Partner for all of them in a single follow-up.</div></div>'
        + table(["#", "Case", "Given / When / Then"],
                [["1", '<span style="color:#4fe3c1">Missing</span>',
                  "Given access roles came back as \u201cTBD\u201d \u00b7 When the answers are merged \u00b7 Then the field "
                  "is flagged as <b>missing</b> with a reason"],
                 ["2", "Vague",
                  "Given the target date reads \u201cbefore year-end close\u201d \u00b7 When the answers are merged "
                  "\u00b7 Then it is flagged as <b>vague</b> and an exact date is requested"],
                 ["3", "Not stated",
                  "Given the questionnaire never mentions SAP company codes \u00b7 When the answers are merged \u00b7 "
                  "Then they are flagged as <b>not stated</b>"],
                 ["4", '<span style="color:#4fe3c1">Complete</span>',
                  "Given every mandatory field is answered clearly \u00b7 When the answers are merged \u00b7 Then no gaps "
                  "are reported and no follow-up is drafted"],
                 ["5", '<span style="color:#ff7a7a">Nothing sent</span>',
                  "Given gaps were found \u00b7 When the follow-up is produced \u00b7 Then it is a <b>draft only</b> and "
                  "nothing leaves LoDA until the owner approves"]],
                size="xs", colcls=["b", "", "m"])
        + '<p class="sub step" style="font-size:19px"><b>NFRs:</b> draft ready within 30 minutes \u00b7 local model '
          'only \u00b7 personal data masked before the model \u00b7 classification logged to JIRA '
          '&nbsp;\u00b7&nbsp; <b>Story points: 8</b></p>',
        label="Section 5|Worked example", heading="S5.3 \u00b7 Flag missing, vague and not-stated answers"))

    S.append(slide(
        "Splitting stories", G5,
        "If a story is 13 points or more, split it. Splitting by workflow step or by business rule is usually the "
        "easiest. A spike is a legitimate split when you simply do not know enough yet.",
        concept("Thirteen points is a warning",
                "A story that does not fit a sprint hides risk. Split it until each piece can be finished and demoed.",
                ["Split by step, by data, or by rule",
                 "Ship the happy path first",
                 "When you cannot estimate, run a spike"],
                D.splitting(), cap="Six splitting patterns", wide=True),
        label="Section 5|Splitting", heading="Too big? <span class=\"grad\">Split it.</span>"))

    S.append(slide(
        "E5 broken into stories", G5,
        "34 points with a velocity of about 20 points per sprint is roughly two sprints - consistent with the L "
        "T-shirt estimate. That is how the high-level and detailed estimates validate each other.",
        table(["ID", "Story", "Points"],
              [["S5.1", "Send the questionnaire pre-filled from the original email", "3"],
               ["S5.2", "Merge answers arriving across several replies", "5"],
               ["S5.3", "Flag missing, vague and not-stated answers", "8"],
               ["S5.4", "Draft one consolidated follow-up for owner approval", "8"],
               ["S5.5", "Remind on schedule and escalate after three rounds", "5"],
               ["S5.6", "Write every step and the approval to JIRA", "5"],
               ["", "<b>Total</b>", "<b>34</b>"]],
              colcls=["b", "", "g"])
        + '<p class="sub step" style="font-size:20px">34 points &divide; velocity ~20 \u2248 <b>2 sprints</b> '
          '\u2014 which matches the <span class="tag l">L</span> T-shirt size from the epic map. '
          'The two estimates check each other.</p>',
        label="Section 5|From epic to stories", heading="Six stories, 34 points"))

    S.append(slide(
        "Ready and Done", G5,
        "Definition of Ready protects developers from vague stories. Definition of Done protects users from "
        "half-finished work. Both are team agreements - write them down on day one.",
        concept("Two gates, two protections",
                "Ready is the gate into a sprint. Done is the gate out of it. Neither is negotiable in the middle of "
                "a sprint.",
                ["A story enters a sprint only when it is Ready",
                 "A story leaves a sprint only when it is Done",
                 "Both are written down and agreed by the team"],
                D.dor_dod(), cap="Definition of Ready \u00b7 Definition of Done", wide=True),
        label="Section 5|Gates", heading="Definition of Ready, Definition of Done"))

    # ------------------------------------------------------- section 6 ---
    S.append(slide(
        "The dev cycle", G6,
        "This loop runs for every story. In an AI-enabled flow, the agent helps at every step - but a human approves "
        "at every gate. That is the whole idea of human-in-the-loop.",
        wide(D.dev_cycle(), cap="One story, from Ready to Done",
             foot="Rework is normal. What is not normal is discovering the need for rework "
                  "<b>after</b> the review gate."),
        label="Section 6|Overview", heading="The loop that runs for every story"))

    S.append(slide(
        "Plan", G6,
        "A fifteen-minute plan saves hours of rework. With AI, the plan is also the contract you give the agent - if "
        "the plan is vague, the code will be too.",
        concept("The contract you give the agent",
                "A plan names the files, the phases and the tests. The agent follows it; you check each phase against it.",
                ["Understand the story and its acceptance criteria",
                 "Explore the codebase: what exists, what changes",
                 "Break into phases, name the risks and the test strategy"],
                D.dev_cycle(active="Plan"), cap="Gate: the tech lead approves before any code",
                stat=("15 min", "neu", "of planning saves<br>hours of rework"), wide=True),
        label="Section 6|Step 1", heading="Plan before you generate"))

    S.append(slide(
        "Code", G6,
        "Small diffs are reviewable diffs. If the agent produces a thousand lines in one go, nobody can review it "
        "properly - and nobody will admit that in the pull request.",
        concept("Small diffs are reviewable diffs",
                "A thousand-line change gets approved without being read. A hundred-line change gets reviewed.",
                ["Implement phase by phase from the approved plan",
                 "Feature branch, small focused commits",
                 "Tests alongside the code, or before it"],
                D.dev_cycle(active="Code"), cap="Gate: the developer steers and checks each phase",
                stat=("1,000", "bad", "lines in one commit means<br>nobody really reviewed it"), wide=True),
        label="Section 6|Step 2", heading="Generate in small, checkable steps"))

    S.append(slide(
        "Review", G6,
        "AI-generated code must go through the same review as human code - or stricter. Never bypass a quality gate "
        "to make a build green. Ask teams what the AI found that humans missed, and the other way round.",
        concept("AI finds patterns, humans find intent",
                "The AI review is good at consistency and known pitfalls. The human review knows what the Product "
                "Owner actually meant.",
                ["Check against the acceptance criteria first",
                 "Then design, readability, tests, security, performance",
                 "Human approval is mandatory - never bypass a gate"],
                D.dev_cycle(active="Review"), cap="Gate: a human reviewer approves the pull request", wide=True),
        label="Section 6|Step 3", heading="AI reviews first. <span class=\"grad\">A person approves.</span>"))

    S.append(slide(
        "Test", G6,
        "Watch out for AI testing its own homework - generating code and then tests that merely confirm whatever the "
        "code does. Tests must come from the acceptance criteria, not from the implementation.",
        concept("Do not let it test its own homework",
                "If the tests are written from the code, they prove the code does what it does. That is not evidence.",
                ["Derive tests from the acceptance criteria",
                 "Unit, then integration, then end to end",
                 "Coverage is a hint, not proof"],
                D.dev_cycle(active="Test"), cap="Gate: QA confirms the tests prove the criteria",
                stat=("100%", "bad", "coverage can still miss<br>every edge case that matters"), wide=True),
        label="Section 6|Step 4", heading="Tests come from the criteria, not the code"))

    S.append(slide(
        "Skills and gates", G6,
        "These are the skills we use in the labs. Each one asks questions and waits for approval - that is "
        "human-in-the-loop by design, not an afterthought.",
        wide(D.skills_map(), cap="One skill per step \u00b7 one human per gate",
             foot="The skill does the typing. <b>The gate is where the thinking shows up.</b>"),
        label="Section 6|AI support", heading="Which skill, and who approves"))

    # ------------------------------------------------------- section 7 ---
    S.append(slide(
        "The sprint", G7,
        "The sprint review is where the demand owner uses the assistant - every two weeks, not after seven months. "
        "Refinement in "
        "the middle of the sprint is what keeps the next sprint Ready.",
        concept("A fixed, protected box of time",
                "Two weeks, the same every time. Scope can change between sprints, never inside one.",
                ["Planning sets the goal, the review proves it",
                 "Refinement prepares the next sprint's stories",
                 "The retro improves how the team works"],
                D.ceremonies(), cap="Where the ceremonies sit in two weeks"),
        label="Section 7|Cadence", heading="Two weeks, five conversations"))

    S.append(slide(
        "Velocity", G7,
        "Velocity is a planning tool for the team, not a performance metric for managers. Never compare velocity "
        "across teams - the points mean different things.",
        concept("A planning tool, not a score",
                "Velocity tells this team how much to pull into the next sprint. It says nothing about another team.",
                ["Velocity: points completed, averaged over three sprints",
                 "Capacity: people-days available this sprint",
                 "A burn-up chart shows scope and progress together"],
                D.burnup(), cap="Burn-up: scope line versus completed line"),
        label="Section 7|Measurement", heading="Plan with velocity. <span class=\"grad\">Never rank with it.</span>"))

    S.append(slide(
        "Milestones", G7,
        "A milestone is a business checkpoint with exit criteria - not a date on its own. If you cannot state the "
        "exit criteria, you do not have a milestone, you have a wish.",
        wide(D.milestones(), cap="Three checkpoints for DC Flow",
             foot="Exit criteria are testable. \u201cEnd of Q3\u201d is not an exit criterion."),
        label="Section 7|Releases", heading="MVP, Pilot, GA - and how you know you are there"))

    S.append(slide(
        "The release plan", G7,
        "An illustrative plan with two teams and two-week sprints. The plan is re-checked at every sprint review - "
        "that is the Agile part. The lines move; the exit criteria do not.",
        wide(D.roadmap(), cap="Two teams \u00b7 ten sprints \u00b7 three milestones",
             foot="The reviewer and approval service land <b>before</b> the Pilot, because that is when the first "
                  "draft could reach a Business Partner."),
        label="Section 7|Releases", heading="Epics become sprints become milestones"))

    S.append(slide(
        "Traceability", G7,
        "If an auditor asks why this code exists, we can walk back to Sabine's problem. That is the payoff of a "
        "disciplined SDLC - and for DC Flow it is also a product requirement, since every decision must be "
        "traceable to a named approver.",
        wide(D.traceability(), cap="Every artifact links to the one before it",
             foot="This chain is also what makes AI assistance safe: each step has a written input and a named approver."),
        label="Section 7|Payoff", heading="From Sabine's problem to a line of code"))

    S.append(slide(
        "Concepts done", G7,
        "Short break, then we build it. From here on, everything is hands-on and every output is the next lab's input.",
        quote("\u201cThe phases never disappear.<br>Agile just makes the loop <span class=\"grad\">short enough to "
              "learn from.</span>\u201d",
              "End of Part A \u00b7 next: four hands-on labs"),
        label="Part A|Wrap"))

    return S

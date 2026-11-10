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
        'One running example: the LoDA archival chatbot.</p>' + hero,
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
        "This is the pain. Engineers spend thousands of hours a year answering routine questions. The idea: a chatbot "
        "that answers these questions safely, using the archive itself. Fill in the real hour figures before the "
        "session.",
        concept("The web client answers the easy questions",
                "Everything else still lands on an engineer's desk - and they answer the same questions again and again.",
                ["Department users cannot find their own documents",
                 "Access questions need a person to interpret the rules",
                 "Reports and reruns are requested by email"],
                D.problem_bars(), cap="Where the time goes",
                stat=("4,XXX", "bad", "hours a year, to be confirmed<br>before the session (Illustrative)")),
        label="Running example|LoDA archival platform", heading="Thousands of hours answering the same questions"))

    S.append(slide(
        "The idea", G0,
        "Keep these two names in mind. Priya is the user we build for. Arun is the reason we need authentication, "
        "authorization and guardrails. Every section today comes back to them.",
        concept("One sentence everybody can repeat",
                "Let department users ask the archive in plain language - and get a checked, permitted, traceable answer.",
                ["Plain language in, verified answer out",
                 "Only what the user is allowed to see",
                 "Every answer carries its source"],
                D.personas(), cap="Two people drive the whole day",
                anchor_kicker="The idea in one line"),
        label="Running example|The idea", heading="One idea. <span class=\"grad\">Two people.</span>"))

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
        table(["Phase", "LoDA chatbot example", "Artifact"],
              [["<b>Requirements</b>", "Priya must find invoice 1234 without an engineer", "Vision / BRD"],
               ["<b>Analysis</b>", "Which questions are frequent? Which data may the bot see?", "Feasibility, risk list"],
               ["<b>Design</b>", "Chat UI, agent, tools, MCP server, login, guardrails", "Architecture diagram"],
               ["<b>Implementation</b>", "search_document tool, agent loop", "Code, pull requests"],
               ["<b>Testing</b>", "Found / not found / no permission cases", "Test cases, reports"],
               ["<b>Deployment</b>", "Pilot with the Finance department", "Release notes"],
               ["<b>Maintenance</b>", "New known issues, model updates", "Backlog, incidents"]],
              colcls=["", "m", "g"])
        + wide(D.artifact_chain()),
        label="Section 1|Applied", heading="The same phases on the LoDA chatbot"))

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
        "design once the concrete is poured. For the LoDA chatbot, Priya sees it for the first time after about "
        "seven months. If we misunderstood her main question, we find out at UAT - the most expensive moment.",
        concept("Building a bridge",
                "The design is fixed before the concrete is poured. Changing it later is expensive.",
                ["Each phase is signed off before the next starts",
                 "Heavy upfront documentation",
                 "Change after sign-off becomes a change request"],
                D.waterfall(), cap="Each phase hands off - no skipping ahead",
                stat=("~28", "bad", "week of first user feedback<br>for the LoDA chatbot (Illustrative)")),
        label="SDLC types|Waterfall", heading="One phase at a time. <span class=\"grad\">Feedback at the end.</span>"))

    S.append(slide(
        "Waterfall timeline", G2,
        "Roughly 30 weeks before anyone outside the team touches it. The testing phase gets squeezed whenever "
        "implementation runs late - and it always runs late.",
        table(["Phase", "Duration", "Output"],
              [["<b>Requirements</b>", "4 weeks", "Full BRD for all 12 capabilities"],
               ["<b>Analysis &amp; Design</b>", "6 weeks", "Complete architecture and specifications"],
               ["<b>Implementation</b>", "12 weeks", "The entire chatbot built"],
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
        "a migration with a fixed target. An AI chatbot is the opposite: we learn what users ask only once they use it.",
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
          'An AI chatbot is <b>not</b> that problem.</p>',
        label="SDLC types|Waterfall", heading="Not bad - just built for a stable problem"))

    S.append(slide(
        "Agile", G2,
        "\u201cOver\u201d doesn't mean \u201cinstead of\u201d. We still document and plan - just enough, just in time. "
        "The sprint review is where Priya sees the chatbot: every two weeks, not after seven months.",
        concept("Priya sees it every sprint",
                "At each sprint review the Finance user tries the working chatbot, and the team adjusts what comes next.",
                ["Working software in short iterations, typically two weeks",
                 "Responding to change over following a plan",
                 "Scrum: sprints and ceremonies \u00b7 Kanban: flow and WIP limits"],
                D.sprint_loop(), cap="The sprint loop - repeat until Done",
                stat=("~4", "good", "week of first user feedback<br>instead of week ~28 (Illustrative)")),
        label="SDLC types|Agile", heading="Short loops. <span class=\"grad\">Learn every two weeks.</span>"))

    S.append(slide(
        "Agile timeline", G2,
        "Same product, roughly the same total effort - but value and learning arrive early, and we can change "
        "priorities every sprint. Ask the room which model fits the LoDA chatbot better, and why.",
        wide(D.timeline_compare(), cap="Same product, same effort - very different learning curve",
             foot="The question is not \u201cwhich is faster?\u201d but <b>\u201chow early do we find out we were "
                  "wrong?\u201d</b>"),
        label="SDLC types|Side by side", heading="Week 28 versus <span class=\"grad\">week 4</span>"))

    S.append(slide(
        "Waterfall vs Agile", G2,
        "Expected answer from the room: Agile - the questions users ask and the risks, such as prompt injection, "
        "only show up when people use it.",
        table(["Aspect", "Waterfall", "Agile"],
              [["Planning", "Upfront and complete", "Rolling, just in time"],
               ["Delivery", "Once, at the end", "Every sprint"],
               ["Change", "A change request", "Welcome - reprioritise"],
               ["Feedback", "Late, at acceptance testing", "Continuous, at sprint review"],
               ["Documentation", "Heavy", "Lightweight and living"],
               ["Risk", "Discovered late", "Discovered early"],
               ["Best for", "Stable, fixed scope", "Uncertain, evolving scope"]],
              colcls=["", "r", "g"])
        + '<p class="sub step" style="font-size:21px">Which one fits the LoDA chatbot - and why?</p>',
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
                "\u201cA chatbot is deployed\u201d is an output. \u201cEngineer hours on routine questions drop by "
                "half\u201d is an outcome.",
                ["A short kick-off: days, not months",
                 "Agree why, what, and how we measure success",
                 "Produces the vision, the epic map and a rough estimate"],
                D.outcomes_vs_outputs(), cap="What inception produces"),
        label="Section 3|Inception", heading="Start with the change you want to see"))

    S.append(slide(
        "The vision", G3,
        "The targets here are illustrative - the Product Owner sets the real ones. Note the zero unauthorised "
        "disclosures outcome: it drives a whole set of epics later.",
        '<div class="defbox step"><div class="term">Vision</div><div class="mean">Department users get checked, '
        'permitted, traceable answers from the archive - without waiting for an engineer.</div></div>'
        + table(["Outcome", "Metric", "Target"],
                [["Fewer routine tickets", "Engineer hours on routine questions", "\u221250% in 6 months"],
                 ["Faster answers", "Time to answer \u201cwhere is document X\u201d", "under 10 seconds"],
                 ["Safe answers", "Unauthorised document disclosures", "zero"],
                 ["Trust", "Answers that carry a source or link", "100%"]],
                size="sm", colcls=["", "m", "g"])
        + '<p class="sub step" style="font-size:19px"><b>In scope:</b> find documents, access requests, upload '
          'status, known-issue fixes, retention info &nbsp;\u00b7&nbsp; <b>Out of scope for v1:</b> editing or '
          'deleting documents, bulk export, non-archive questions &nbsp;\u00b7&nbsp; Targets are illustrative.</p>',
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
        "The MVP proves value on test data. The Pilot puts real Finance users on it - that is why all the security "
        "and privacy epics must be done before the pilot, not after. GA hardens it for every department.",
        wide(D.loda_epic_map(), cap="12 epics \u00b7 4 capability areas \u00b7 3 milestones", tall=True),
        label="Section 3|Epic map", heading="Twelve epics, three milestones",
        sub="Security and privacy sit in the <b>Pilot</b> \u2013 that is when real users arrive, "
            "not at GA. Illustrative split."))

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
        "Low confidence on authorization and guardrails - these are new territory for most teams. Flag them as risks "
        "and plan a spike early. Two L epics with low confidence is the single biggest schedule risk here.",
        table(["Epic", "Size", "Sprints", "Confidence"],
              [["E1 Chat foundation", '<span class="tag s">S</span>', "1", "High"],
               ["E2 Archive tools &amp; agent loop", '<span class="tag l">L</span>', "2\u20133", "Medium"],
               ["E3 Knowledge lookup", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E4 Session store", '<span class="tag m">M</span>', "1\u20132", "High"],
               ["E5 MCP server", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E6 Authentication", '<span class="tag s">S</span>', "1", "High"],
               ["E7 Authorization", '<span class="tag l">L</span>', "2\u20133", "<b>Low</b>"],
               ["E8 Guardrails", '<span class="tag l">L</span>', "2\u20133", "<b>Low</b>"],
               ["E9 PII redaction", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E10 Model gateway", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E11 Observability", '<span class="tag m">M</span>', "1\u20132", "Medium"],
               ["E12 Edge layer", '<span class="tag s">S</span>', "1", "High"]],
              size="xs", colcls=["", "", "m", "m"])
        + '<p class="sub step" style="font-size:19px">Rough total <b>15\u201324 sprint-team units</b> \u2192 with two '
          'teams in parallel, about <b>8\u201312 sprints</b>. Low confidence means: plan a spike first.</p>',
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
        "Example epic: E2", G4,
        "This is the epic we use in all labs. Notice that authorization is explicitly out of scope here - it has its "
        "own epic, E7. Clear boundaries prevent scope creep.",
        table(["Section", "E2 \u00b7 Archive tools &amp; agent loop"],
              [["<b>Problem</b>", "The bare model guesses where a document is. It cannot see the archive."],
               ["<b>Outcome</b>", "Users get answers verified against the LoDA platform, with a source or link."],
               ["<b>Users</b>", "Department users (Priya), support engineers"],
               ["<b>In scope</b>", "Agent loop \u00b7 tools: search_document, request_access, get_upload_status, get_retention"],
               ["<b>Out of scope</b>", '<span style="color:#ff7a7a">Editing or deleting documents, bulk export, '
                                       'authorization (that is E7)</span>'],
               ["<b>Acceptance</b>", "Every document answer comes from a tool result, never a guess \u00b7 every answer "
                                     "carries a source \u00b7 when no tool returns data, the bot says so"],
               ["<b>NFRs</b>", "p95 answer time under 5 s \u00b7 tools read-only except request_access \u00b7 no PII in logs"],
               ["<b>Dependencies</b>", "LoDA platform APIs \u00b7 E1 Chat foundation"],
               ["<b>Risks</b>", "Platform API latency \u00b7 ambiguous user questions"],
               ["<b>Size</b>", '<span class="tag l">L</span> &nbsp; <span class="tag mvp">MVP</span>']],
              size="xs", colcls=["b", ""]),
        label="Section 4|Worked example", heading="E2 \u00b7 Archive tools &amp; agent loop"))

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
        "Example story: S2.1", G5,
        "Notice criterion 2 - \u201cdoes not guess\u201d. That is the whole reason this epic exists. Criterion 5 is "
        "the one teams always forget: what happens when the platform is down.",
        '<div class="defbox step" style="margin-top:22px;padding:22px 30px"><div class="mean" style="font-size:23px">'
        '<b>As a</b> department user (Priya) &nbsp;<b>I want</b> to ask the chatbot for a document by its ID '
        '&nbsp;<b>so that</b> I can find its location without raising a ticket to engineering.</div></div>'
        + table(["#", "Case", "Given / When / Then"],
                [["1", '<span style="color:#4fe3c1">Found</span>',
                  "Given invoice 1234 exists \u00b7 When Priya asks where it is \u00b7 Then the bot answers with its "
                  "location and a link"],
                 ["2", '<span style="color:#ff7a7a">Not found</span>',
                  "Given no document 9999 exists \u00b7 When she asks for it \u00b7 Then the bot says it was not found "
                  "and <b>does not guess</b>"],
                 ["3", "Ambiguous",
                  "Given 1234 exists as both an invoice and a contract \u00b7 When she asks for \u201c1234\u201d "
                  "\u00b7 Then the bot asks which type she means"],
                 ["4", "Invalid input",
                  "Given an ID with invalid characters \u00b7 When she asks \u00b7 Then the bot explains the expected "
                  "format"],
                 ["5", '<span style="color:#ff7a7a">Platform down</span>',
                  "Given the platform does not respond within 3 s \u00b7 When she asks \u00b7 Then the bot says the "
                  "archive is unreachable and offers to retry"]],
                size="xs", colcls=["b", "", "m"])
        + '<p class="sub step" style="font-size:19px"><b>NFRs:</b> p95 under 3 s for the tool call \u00b7 read-only '
          '\u00b7 document ID logged, user PII not logged &nbsp;\u00b7&nbsp; <b>Story points: 5</b></p>',
        label="Section 5|Worked example", heading="S2.1 \u00b7 Find a document by ID"))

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
        "E2 broken into stories", G5,
        "34 points with a velocity of about 20 points per sprint is roughly two sprints - consistent with the L "
        "T-shirt estimate. That is how the high-level and detailed estimates validate each other.",
        table(["ID", "Story", "Points"],
              [["S2.1", "Find a document by ID", "5"],
               ["S2.2", "Search documents by type and date range", "5"],
               ["S2.3", "Request access to a document", "8"],
               ["S2.4", "Check archival status of my uploads", "5"],
               ["S2.5", "Show retention period of a document", "3"],
               ["S2.6", "Agent loop selects the right tool and cites the source", "8"],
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
        "The sprint review is where Priya sees the chatbot - every two weeks, not after seven months. Refinement in "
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
        wide(D.milestones(), cap="Three checkpoints for the LoDA chatbot",
             foot="Exit criteria are testable. \u201cEnd of Q3\u201d is not an exit criterion."),
        label="Section 7|Releases", heading="MVP, Pilot, GA - and how you know you are there"))

    S.append(slide(
        "The release plan", G7,
        "An illustrative plan with two teams and two-week sprints. The plan is re-checked at every sprint review - "
        "that is the Agile part. The lines move; the exit criteria do not.",
        wide(D.roadmap(), cap="Two teams \u00b7 ten sprints \u00b7 three milestones",
             foot="Security and privacy epics all land <b>before</b> the Pilot, because that is when real users arrive."),
        label="Section 7|Releases", heading="Epics become sprints become milestones"))

    S.append(slide(
        "Traceability", G7,
        "If an auditor asks why this code exists, we can walk back to Priya's problem. That is the payoff of a "
        "disciplined SDLC - and it is nearly free if each step writes its artifact down.",
        wide(D.traceability(), cap="Every artifact links to the one before it",
             foot="This chain is also what makes AI assistance safe: each step has a written input and a named approver."),
        label="Section 7|Payoff", heading="From Priya's problem to a line of code"))

    S.append(slide(
        "Concepts done", G7,
        "Short break, then we build it. From here on, everything is hands-on and every output is the next lab's input.",
        quote("\u201cThe phases never disappear.<br>Agile just makes the loop <span class=\"grad\">short enough to "
              "learn from.</span>\u201d",
              "End of Part A \u00b7 next: four hands-on labs"),
        label="Part A|Wrap"))

    return S

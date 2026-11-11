# -*- coding: utf-8 -*-
"""Part B - hands-on labs, wrap-up and appendix."""

from core import slide, cards, table, quote, section, lab, ol, chk, concept
import diagrams as D
from slides_a import wide

GB = "Part B \u00b7 Labs"
L1, L2, L3, L4 = "Lab 1 \u00b7 Idea map", "Lab 2 \u00b7 Epic", "Lab 3 \u00b7 Stories", "Lab 4 \u00b7 Dev cycle"
GW = "Wrap-up"
GA = "Appendix"


def build():
    S = []

    S.append(slide(
        "Part B", GB,
        "Five teams of four. Every team works on DC Flow. What one lab produces is the input to the next, "
        "so nobody can skip ahead.",
        section("B", "Hands-on", "Four labs. Each one's output is the next one's input. All artifacts land under "
                                 "artifacts/."),
        label="Part B"))

    S.append(slide(
        "Lab overview", GB,
        "Note the human gate at the end of every lab. Make the decision out loud - approved, or change X. That habit "
        "is the real takeaway.",
        table(["#", "Lab", "Input \u2192 Output", "Skill", "Gate"],
              [["1", "<b>Show &amp; tell:</b> idea \u2192 epic map", "Idea \u2192 vision + epic map",
                "idea-to-vision", "Product Owner"],
               ["2", "<b>Epic creation</b>", "Vision \u2192 epic E5", "epic-creation", "Product Owner"],
               ["3", "<b>Story creation</b>", "Epic E5 \u2192 6 INVEST stories", "story-mode", "Refinement"],
               ["4", "<b>Dev cycle</b>", "Story S5.3 \u2192 reviewed pull request",
                "plan-mode \u2192 code-generation \u2192 review-mode", "Tech lead + reviewer"]],
              size="sm", colcls=["b", "", "m", "g", "o"])
        + wide(D.flow([("Lab 1", "30 min \u00b7 demo"), ("Lab 2", "45 min \u00b7 teams"),
                       ("Lab 3", "60 min \u00b7 teams"), ("Lab 4", "90 min \u00b7 teams"),
                       ("Wrap-up", "15 min")], h=150),
               cap="Timing"),
        label="Part B|Overview", heading="Four labs, one chain"))

    # ------------------------------------------------------------ lab 1 ---
    S.append(slide(
        "Lab 1 \u00b7 Idea to epic map", L1,
        "This one is a live demo. The trainer drives, the room answers the skill's questions. Pause after the gap "
        "review and ask the room what the AI missed - typical answers: authorization, PII, cost.",
        lab([("01 \u00b7 Scenario",
              "<p>The trainer turns the one-line LoDA idea into a validated vision, then derives the epic map "
              "with the room.</p>"),
             ("02 \u00b7 Steps", ol([
                 "Start <b>idea-to-vision</b> with the one-line idea",
                 "Choose source: <b>new product</b> (idea only)",
                 "Answer the guided questions together: users, problem, outcomes, scope",
                 "Review the gap analysis \u2013 which lenses are missing?",
                 "Approve the vision",
                 "Derive the epic map from scope and risks",
                 "T-shirt size each epic, draw the MVP / Pilot / GA lines"])),
             ("03 \u00b7 Success criteria", chk([
                 "Outcomes are measurable, not just described",
                 "Every inception risk has an epic",
                 "The MVP line is a deliberate decision"]))],
            D.lab_flow([("Idea", "one line"), ("idea-to-vision", "guided questions"),
                        ("Gap review", "what did it miss?"), ("Epic map", "12 epics, 3 milestones")],
                       ("artifacts/vision/product-vision.md", "+ the epic map")),
            cap="30 minutes \u00b7 trainer drives",
            gate=("Human gate \u00b7 Product Owner",
                  "Is the problem worth solving? Are the outcomes measurable? Is the MVP line right?")),
        label="Lab 1|Show &amp; tell", heading="From one line to twelve epics"))

    # ------------------------------------------------------------ lab 2 ---
    S.append(slide(
        "Lab 2 \u00b7 Epic creation", L2,
        "Compare with the reference epic from section 4 only after the teams finish - otherwise they just copy it. "
        "The interesting discussion is what they put out of scope.",
        lab([("01 \u00b7 Scenario",
              "<p>Each team turns the <b>E5</b> line from the epic map into a full epic, using the vision as input.</p>"),
             ("02 \u00b7 Steps", ol([
                 "Run <b>epic-creation</b> with the vision and the E5 line",
                 "Answer the questions: scope, users, constraints",
                 "Check the result against the epic anatomy",
                 "Add or correct: out of scope, NFRs, dependencies, risks",
                 "Confirm the T-shirt size and the milestone"])),
             ("03 \u00b7 Checklist", chk([
                 "Outcome-oriented title, problem and metric",
                 "Clear in and out of scope \u2013 authorization goes to E7",
                 "Epic acceptance criteria and NFRs",
                 "Dependencies, risks, size and milestone"]))],
            D.lab_flow([("Vision + epic map", "from Lab 1"), ("epic-creation", "guided questions"),
                        ("Review vs anatomy", "fill the gaps")],
                       ("artifacts/epics/E5-questionnaire-gaps.md", "one reviewed epic")),
            cap="45 minutes \u00b7 teams of four",
            gate=("Human gate \u00b7 Product Owner", "Approve the epic, or send it back with one specific reason.")),
        label="Lab 2|Hands-on", heading="Build epic E5 end to end"))

    # ------------------------------------------------------------ lab 3 ---
    S.append(slide(
        "Lab 3 \u00b7 Story creation", L3,
        "Planning Poker: everyone shows a card at the same time. If the highest and lowest differ a lot, they "
        "explain - that discussion is the real value, not the number.",
        lab([("01 \u00b7 Scenario",
              "<p>Each team breaks epic E5 into INVEST stories and writes full acceptance criteria for S5.3.</p>"),
             ("02 \u00b7 Steps", ol([
                 "Run <b>story-mode</b> on the E5 epic",
                 "Generate the story list and compare it with your own",
                 "Check INVEST per story \u2013 mark any failing letter",
                 "Write all acceptance criteria for <b>S5.3</b>: missing, vague, not stated, complete, nothing sent",
                 "Identify the NFRs per story",
                 "Planning Poker: estimate every story in points",
                 "Check the total against the epic's T-shirt size"])),
             ("03 \u00b7 Checklist", chk([
                 "Every story has As a / I want / So that",
                 "Every story passes INVEST, or has a stated reason",
                 "S5.3 has at least five criteria including the edge cases",
                 "Points sum is consistent with the epic size"]))],
            D.lab_flow([("Epic E5", "from Lab 2"), ("story-mode", "generate stories"),
                        ("INVEST check", "per story"), ("Planning Poker", "points")],
                       ("artifacts/stories/E5/*.md", "6 stories \u00b7 ~34 points")),
            cap="60 minutes \u00b7 teams of four",
            gate=("Human gate \u00b7 Refinement", "Is S5.3 Ready? Walk the Definition of Ready line by line.")),
        label="Lab 3|Hands-on", heading="Six stories, estimated together"))

    # ------------------------------------------------------------ lab 4 ---
    S.append(slide(
        "Lab 4 \u00b7 Overview", L4,
        "Ninety minutes, three steps, three gates. The story is S5.3 - flag the gaps in a returned questionnaire - because its "
        "acceptance criteria are crisp enough to test.",
        wide(D.flow([("Story S5.3", "Ready"), ("plan-mode", "25 min \u00b7 tech lead approves"),
                     ("code-generation", "35 min \u00b7 developer steers"),
                     ("review-mode", "25 min \u00b7 reviewer approves"), ("Done", "PO accepts")], h=170),
             cap="The dev cycle, for real",
             foot="Outputs: <b>artifacts/plans/S5.3-plan.md</b>, code on a feature branch, and review findings.")
        + cards([("25 min", "Plan", "Phases, interfaces, risks, and a test for every criterion"),
                 ("35 min", "Code", "Feature branch, phase by phase, small commits"),
                 ("25 min", "Review", "AI review, then a peer team reviews your pull request", "acc"),
                 ("5 min", "Done", "Definition of Done and the demo to the Product Owner")], cols=4),
        label="Lab 4|Hands-on", heading="Take S5.3 from Ready to Done"))

    S.append(slide(
        "Lab 4 \u00b7 Plan", L4,
        "The plan must reference the acceptance criteria by number. If a criterion has no test in phase 5, the plan "
        "is incomplete - send it back.",
        lab([("01 \u00b7 Steps", ol([
                 "Run <b>plan-mode</b> with story S5.3",
                 "Answer the clarifying questions, one at a time",
                 "Check that every acceptance criterion appears in a phase",
                 "Approve the plan before any code is written"])),
             ("02 \u00b7 Expected plan shape", "<p style='font-size:17px;color:#8b95aa'>"
              "<b style='color:#e9edf6'>1</b> Tool contract: search_document(document_id, document_type?) "
              "\u2192 location, link, status<br>"
              "<b style='color:#e9edf6'>2</b> Archive client: call the platform search API, 3 s timeout, map errors<br>"
              "<b style='color:#e9edf6'>3</b> Input validation: ID format and length<br>"
              "<b style='color:#e9edf6'>4</b> Agent wiring: register the tool, answer with a source, never guess<br>"
              "<b style='color:#e9edf6'>5</b> Tests from acceptance criteria 1\u20135</p>")],
            D.lab_flow([("Story S5.3", "Ready"), ("plan-mode", "clarifying questions"),
                        ("5 phases", "each tied to a criterion")],
                       ("artifacts/plans/S5.3-plan.md", "approved plan")),
            cap="25 minutes",
            gate=("Human gate \u00b7 Tech lead", "No criterion without a test phase. No plan, no code.")),
        label="Lab 4|Step 1", heading="Plan \u00b7 the contract for the agent"))

    S.append(slide(
        "Lab 4 \u00b7 Code", L4,
        "Developers steer: if the agent drifts from the plan, stop it and correct it. Watch for hardcoded URLs or "
        "credentials - they must come from configuration, never from the source file.",
        lab([("01 \u00b7 Steps", ol([
                 "Create the branch <b>feature/S5.3-flag-questionnaire-gaps</b>",
                 "Run <b>code-generation</b> on the approved plan",
                 "Review each phase before the agent moves on",
                 "Run the tests \u2013 every acceptance-criteria test must pass",
                 "Commit in small steps"])),
             ("02 \u00b7 Watch for", chk([
                 "Drift from the plan \u2013 stop and correct it",
                 "Hardcoded URLs, keys or credentials",
                 "Silent error swallowing",
                 "A single huge commit nobody can review"]))],
            D.lab_flow([("Approved plan", "5 phases"), ("code-generation", "phase by phase"),
                        ("Tests green", "criteria 1\u20135")],
                       ("feature/S5.3-flag-questionnaire-gaps", "small, reviewable commits")),
            cap="35 minutes",
            gate=("Human gate \u00b7 Developer", "You steer every phase. The agent never merges on its own.")),
        label="Lab 4|Step 2", heading="Code \u00b7 steer, do not spectate"))

    S.append(slide(
        "Lab 4 \u00b7 Review", L4,
        "Ask teams to compare: what did the AI review find that the humans missed, and the other way round? Usually "
        "the AI finds consistency issues; humans find \u201cthis is not what the Product Owner meant\u201d.",
        lab([("01 \u00b7 Steps", ol([
                 "Run <b>review-mode</b> on your commits",
                 "For each issue card: refactor, skip, elaborate or backlog",
                 "Swap pull requests with another team for a human review",
                 "Fix what matters, backlog the rest with a reason"])),
             ("02 \u00b7 Review checklist", chk([
                 "Meets every acceptance criterion",
                 "Input validated at the boundary",
                 "Errors mapped to safe messages \u2013 no stack traces",
                 "No secrets in code or tests, no PII in logs",
                 "Tests derived from criteria, not from the code",
                 "Follows the team code guidelines"]))],
            D.lab_flow([("Commits", "feature branch"), ("review-mode", "issue cards"),
                        ("Peer team review", "human eyes")],
                       ("Approved pull request", "findings fixed or backlogged")),
            cap="25 minutes",
            gate=("Human gate \u00b7 Reviewer", "A person approves. Never weaken a gate to make the build green.")),
        label="Lab 4|Step 3", heading="Review \u00b7 AI first, human last"))

    S.append(slide(
        "Lab 4 \u00b7 Done", L4,
        "Final check. If any line is unticked, the story is not done - it is in progress. This is also the moment to "
        "walk the traceability chain out loud.",
        concept("Done means done",
                "Not \u201ccode written\u201d, not \u201cit works on my machine\u201d. Every line below is ticked and "
                "the Product Owner has seen it work.",
                ["Pull request reviewed and approved",
                 "All acceptance criteria tests green",
                 "No open critical findings"],
                D.traceability() if False else D.lab_flow(
                    [("Tests green", "criteria 1\u20135"), ("PR approved", "human reviewer"),
                     ("Traceable", "story \u2192 plan \u2192 commits \u2192 tests")],
                    ("Owner accepts the demo", "all five gaps flagged in one approved follow-up")),
                cap="The last gate", wide=True,
                anchor_kicker="Definition of Done"),
        label="Lab 4|Step 4", heading="The Definition of Done check"))

    # ----------------------------------------------------------- wrap-up ---
    S.append(slide(
        "What we built", GW,
        "In one day the room went from a single sentence to a reviewed pull request, with a human decision at every "
        "step. Walk the chain once more, out loud.",
        wide(D.traceability(), cap="One day, one chain",
             foot="Twelve epics mapped, one epic written, six stories estimated, one story shipped through a "
                  "reviewed pull request."),
        label="Wrap-up", heading="From one sentence to a reviewed pull request"))

    S.append(slide(
        "Takeaways", GW,
        "Six things to carry back into the team. The last one is the one that matters: AI accelerates each step, but "
        "accountability stays with people.",
        cards([("01", "The phases never disappear", "Waterfall or Agile, the same work happens - in a different order"),
               ("02", "Agile shortens the loop", "Value and learning arrive early; Waterfall fits stable scope"),
               ("03", "Inception sets outcomes", "Outputs are not success. Measurable change is"),
               ("04", "Epics align, stories deliver", "INVEST and Given / When / Then make value testable"),
               ("05", "Plan \u2192 Code \u2192 Review", "Runs for every story, with a human gate at every step"),
               ("06", "Accountability stays human", "AI accelerates each step. It never owns the decision", "acc")],
              cols=3),
        label="Wrap-up", heading="Six things to take back"))

    S.append(slide(
        "Retro", GW,
        "Collect the answers on a board. The \u201cwhere did AI get it wrong\u201d column is the most valuable one "
        "for the next training.",
        cards([("", "What worked well?", "Where did the flow feel natural?"),
               ("", "Where did AI help most?", "Which step saved the most time?"),
               ("", "Where did AI get it wrong?", "And who caught it - at which gate?", "warn"),
               ("", "What will you use next sprint?", "One concrete commitment per team", "acc")], cols=4)
        + wide(D.flow([("Keep", "what worked"), ("Drop", "what wasted time"),
                       ("Try", "next sprint"), ("One commitment", "per team")], h=150),
               cap="Close the day"),
        label="Wrap-up", heading="What worked, what broke, what next"))

    S.append(slide(
        "Closing", GW,
        "Close on this. The tooling will change; the discipline will not.",
        quote("\u201cAI writes the artifact.<br><span class=\"grad\">People still own the decision.</span>\u201d",
              "Thank you \u00b7 questions"),
        label="Closing"))

    # ---------------------------------------------------------- appendix ---
    S.append(slide(
        "Glossary", GA,
        "Backup slide. Use it if someone asks for a definition during the labs.",
        table(["Term", "Meaning", "Term", "Meaning"],
              [["<b>SDLC</b>", "Software Development Life Cycle", "<b>INVEST</b>",
                "Independent, Negotiable, Valuable, Estimable, Small, Testable"],
               ["<b>Inception</b>", "Short kick-off aligning vision, outcomes and scope", "<b>G/W/T</b>",
                "Given / When / Then acceptance criteria"],
               ["<b>Outcome</b>", "Measurable change in user or business behaviour", "<b>NFR</b>",
                "Non-functional requirement"],
               ["<b>Epic</b>", "Large body of work delivering a business outcome", "<b>DoR / DoD</b>",
                "Definition of Ready / Definition of Done"],
               ["<b>Epic map</b>", "All epics by capability and release", "<b>T-shirt sizing</b>",
                "Relative epic estimate, XS to XL"],
               ["<b>Story</b>", "Smallest unit of user value in one sprint", "<b>Story points</b>",
                "Relative story estimate, Fibonacci"],
               ["<b>Velocity</b>", "Points completed per sprint", "<b>MVP</b>", "Minimum Viable Product"],
               ["<b>Milestone</b>", "Business checkpoint with exit criteria", "<b>BP</b>",
                "Business Partner - the internal client who raises a demand"],
               ["<b>Demand</b>", "A request for LoDA's help, tracked as a JIRA ticket", "<b>BRD / DDS</b>",
                "Business Requirements Document / Detailed Design Specification"],
               ["<b>Local model</b>", "An AI model running on our own machines, so data never leaves",
                "<b>A0 \u2013 A3</b>", "Automation levels, from fully automated to human decision with AI evidence"]],
              size="xs", colcls=["b", "m", "b", "m"]),
        label="Appendix", heading="Glossary"))

    S.append(slide(
        "Trainer prep", GA,
        "Trainer-only slide. Work through this before the session - especially the lab repo and the context files.",
        '<div style="margin-top:26px"><ul class="chk" style="font-size:21px;columns:2;column-gap:70px">'
        '<li>Validate the LoDA-held baseline against real JIRA timestamps</li>'
        '<li>Confirm the outcome targets with the LoDA Manager</li>'
        '<li>Lab repo prepared with a stub questionnaire record and template</li>'
        '<li>context/ filled in with the DC business and technical context</li>'
        '<li>All skills tested end to end once</li>'
        '<li>artifacts/ empty at session start</li>'
        '<li>Teams and rooms assigned, five teams of four</li>'
        '<li>Planning Poker cards or an online equivalent ready</li>'
        '</ul></div>'
        + '<p class="sub step" style="font-size:20px">Two open items: the 25\u201330 day baseline is estimated and '
          'must be measured (risk R4), and <b>epic-creation</b> and <b>story-mode</b> still point at '
          'machine-specific absolute paths that will not exist on participants\u2019 machines.</p>',
        label="Appendix", heading="Before the session"))

    return S

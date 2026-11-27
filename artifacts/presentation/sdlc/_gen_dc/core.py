# -*- coding: utf-8 -*-
"""Core helpers for the SDLC Keynote Dark deck generator."""

from html import escape as esc

# ----------------------------------------------------------------- styles ---
CSS = """
:root{
  --bg:#060a13;--ink:#e9edf6;--muted:#8b95aa;--faint:#4a5468;
  --a1:#7c9cff;--a2:#4fe3c1;--warn:#ff7a7a;--gold:#f5c26b;
  --card:rgba(255,255,255,.035);--line:rgba(255,255,255,.09);
  --font:"Segoe UI Variable Display","Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:var(--bg);color:var(--ink);font-family:var(--font);overflow:hidden}
.bgfx{position:fixed;inset:0;pointer-events:none;
  background:radial-gradient(900px 600px at 12% 10%,rgba(124,156,255,.16),transparent 60%),
             radial-gradient(800px 600px at 92% 95%,rgba(79,227,193,.11),transparent 60%)}
.grid{position:fixed;inset:0;pointer-events:none;opacity:.35;
  background-image:linear-gradient(rgba(255,255,255,.03) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.03) 1px,transparent 1px);
  background-size:64px 64px;mask-image:radial-gradient(ellipse at center,#000 30%,transparent 75%)}
.stage{position:fixed;left:50%;top:50%;width:1600px;height:900px;transform-origin:center}
.slide{position:absolute;inset:0;padding:76px 104px 90px;opacity:0;visibility:hidden;transition:opacity .5s ease,visibility .5s}
.slide.active{opacity:1;visibility:visible}
.label{font-size:15px;letter-spacing:.22em;text-transform:uppercase;color:var(--a2);font-weight:600}
.label span{color:var(--faint);margin:0 10px}
h1{font-size:108px;line-height:.98;font-weight:700;letter-spacing:-.035em}
h2{font-size:54px;line-height:1.06;font-weight:650;letter-spacing:-.025em;margin-top:14px}
h2.sm{font-size:44px}
.grad{background:linear-gradient(90deg,var(--a1),var(--a2));-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{font-size:25px;color:var(--muted);margin-top:26px;max-width:940px;line-height:1.45}
footer.f{position:absolute;left:104px;right:104px;bottom:36px;display:flex;justify-content:space-between;
  font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--faint)}

/* hero flow */
.flow{position:absolute;left:104px;right:104px;bottom:140px;display:flex;align-items:center}
.chip{flex:1;position:relative;padding:22px 0 0}
.chip .dot{width:14px;height:14px;border-radius:50%;background:var(--bg);border:2px solid var(--a1);position:relative;z-index:2;box-shadow:0 0 0 6px rgba(124,156,255,.08)}
.chip:last-child .dot{border-color:var(--a2);background:var(--a2);box-shadow:0 0 24px var(--a2)}
.chip::before{content:"";position:absolute;top:28px;left:14px;right:0;height:2px;background:linear-gradient(90deg,rgba(124,156,255,.6),rgba(79,227,193,.35))}
.chip:last-child::before{display:none}
.chip b{display:block;font-size:21px;font-weight:600;margin-top:18px}
.chip small{display:block;font-size:14px;color:var(--muted);margin-top:4px}
.chip.gate small{color:var(--a2)}

/* two column concept */
.cols{display:grid;grid-template-columns:520px 1fr;gap:60px;margin-top:34px;height:600px}
.cols.wide{grid-template-columns:430px 1fr}
.anchor{border:1px solid var(--line);background:var(--card);border-radius:20px;padding:24px 26px;position:relative;overflow:hidden}
.anchor::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:linear-gradient(var(--a1),var(--a2))}
.anchor .k{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:600}
.anchor b{display:block;font-size:23px;margin-top:9px;font-weight:600}
.anchor p{font-size:17px;color:var(--muted);margin-top:8px;line-height:1.5}
.pk{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:600;margin:28px 0 10px}
ul.pr{list-style:none}
ul.pr li{font-size:20px;line-height:1.4;padding:11px 0 11px 28px;position:relative;border-top:1px solid var(--line)}
ul.pr li::before{content:"";position:absolute;left:4px;top:21px;width:9px;height:9px;border-radius:3px;background:linear-gradient(135deg,var(--a1),var(--a2))}
.stat{display:flex;align-items:baseline;gap:14px;margin-top:22px}
.stat .n{font-size:60px;font-weight:700;letter-spacing:-.03em}
.stat .n.bad{color:var(--warn)}.stat .n.good{color:var(--a2)}.stat .n.neu{color:var(--a1)}
.stat .t{font-size:16px;color:var(--muted);line-height:1.35}
.dia{position:relative;display:flex;flex-direction:column;justify-content:center}
.cap{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:600;text-align:right;margin-bottom:10px}
.cap.l{text-align:left}
svg{width:100%;height:auto;overflow:visible;display:block}
.dia svg{max-height:600px}
.wdia{margin-top:26px;display:flex;flex-direction:column;justify-content:center;min-height:520px}
.wdia svg{max-height:470px}
.wdia.hasfoot svg{max-height:400px}
.wdia.tall svg{max-height:520px}
.wdia.tall{margin-top:16px;min-height:0}
.sub.aft{margin-top:18px}

/* svg theme */
.node rect{fill:rgba(255,255,255,.04);stroke:rgba(124,156,255,.42);stroke-width:1.4}
.node.end rect{stroke:rgba(79,227,193,.6)}
.node.ghost rect{stroke:rgba(255,255,255,.18);stroke-dasharray:5 5}
.node.hot rect{stroke:rgba(255,122,122,.6)}
.node.gold rect{stroke:rgba(245,194,107,.6)}
.node.fill rect{fill:rgba(124,156,255,.12)}
.node .t{fill:var(--ink);font:600 17px var(--font)}
.node .t.sm{font:600 15px var(--font)}
.node .s{fill:var(--muted);font:400 13px var(--font)}
.node .no{fill:var(--a1);font:700 12px var(--font);letter-spacing:.1em}
.conn{stroke:#56627c;stroke-width:1.6;fill:none}
.conn.g{stroke:#4fe3c1}.conn.r{stroke:#ff7a7a}
.dash{stroke-dasharray:7 7}
.gatedot{fill:var(--a2)}
.warnt{fill:var(--warn);font:600 15px var(--font)}
.goodt{fill:var(--a2);font:600 15px var(--font)}
.mut{fill:var(--muted);font:400 14px var(--font)}
.mut.sm{font:400 12px var(--font)}
.inkt{fill:var(--ink);font:600 16px var(--font)}
.bigt{fill:var(--ink);font:700 38px var(--font);letter-spacing:-.02em}
.kick{fill:var(--a2);font:600 14px var(--font);letter-spacing:.2em}
.axis{stroke:rgba(255,255,255,.16);stroke-width:1;fill:none}
polyline,polygon{fill:none}
.ring{stroke:rgba(124,156,255,.35);stroke-width:2;fill:none;stroke-dasharray:4 10}
.arrowhead{fill:var(--a1)}
.bar{fill:rgba(124,156,255,.35)}
.bar.g{fill:rgba(79,227,193,.45)}
.bar.r{fill:rgba(255,122,122,.4)}
.bar.gold{fill:rgba(245,194,107,.4)}
.pill rect{fill:rgba(79,227,193,.1);stroke:var(--a2);stroke-width:1.4}
.pill text{fill:var(--a2);font:600 15px var(--font)}

/* cards grid */
.cards{display:grid;gap:22px;margin-top:38px}
.cards.c2{grid-template-columns:repeat(2,1fr)}
.cards.c3{grid-template-columns:repeat(3,1fr)}
.cards.c4{grid-template-columns:repeat(4,1fr)}
.cards.c5{grid-template-columns:repeat(5,1fr)}
.card{border:1px solid var(--line);background:var(--card);border-radius:18px;padding:22px 22px 24px;position:relative;overflow:hidden}
.card .no{font-size:13px;font-weight:700;letter-spacing:.12em;color:var(--a1)}
.card b{display:block;font-size:22px;font-weight:600;margin-top:10px;line-height:1.2}
.card p{font-size:16px;color:var(--muted);margin-top:9px;line-height:1.45}
.card.acc{border-color:rgba(79,227,193,.45)}
.card.acc .no{color:var(--a2)}
.card.warn{border-color:rgba(255,122,122,.4)}
.card.warn .no{color:var(--warn)}

/* table */
.tblwrap{margin-top:30px;overflow:hidden}
table{width:100%;border-collapse:collapse;font-size:19px}
table.sm{font-size:17px}
table.xs{font-size:15px}
th{text-align:left;font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);font-weight:600;padding:0 18px 12px 0;border-bottom:1px solid var(--line)}
td{padding:13px 18px 13px 0;border-bottom:1px solid rgba(255,255,255,.055);color:var(--ink);vertical-align:top;line-height:1.35}
table.xs td{padding:8px 14px 8px 0}
td.m{color:var(--muted)}
td.g{color:var(--a2)}td.r{color:var(--warn)}td.b{color:var(--a1)}td.o{color:var(--gold)}
td b,th b{font-weight:650}
.tag{display:inline-block;padding:3px 11px;border-radius:999px;font-size:13px;font-weight:600;letter-spacing:.04em;border:1px solid}
.tag.mvp{color:var(--a2);border-color:rgba(79,227,193,.5)}
.tag.pilot{color:var(--a1);border-color:rgba(124,156,255,.5)}
.tag.ga{color:var(--gold);border-color:rgba(245,194,107,.5)}
.tag.xs,.tag.s{color:var(--a2);border-color:rgba(79,227,193,.4)}
.tag.m{color:var(--a1);border-color:rgba(124,156,255,.4)}
.tag.l,.tag.xl{color:var(--warn);border-color:rgba(255,122,122,.45)}

/* compare */
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:44px;margin-top:34px}
.cmp .pane{border:1px solid var(--line);border-radius:20px;padding:26px 28px;background:var(--card)}
.cmp .pane.bad{border-color:rgba(255,122,122,.3)}
.cmp .pane.good{border-color:rgba(79,227,193,.35)}
.cmp .pane h3{font-size:26px;font-weight:650;margin-bottom:4px}
.cmp .pane .kk{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:600}
.cmp ul{list-style:none;margin-top:16px}
.cmp li{font-size:19px;padding:11px 0 11px 26px;position:relative;border-top:1px solid var(--line);line-height:1.35;color:var(--ink)}
.cmp li::before{content:"";position:absolute;left:2px;top:20px;width:8px;height:8px;border-radius:50%;background:var(--muted)}
.cmp .bad li::before{background:var(--warn)}
.cmp .good li::before{background:var(--a2)}

/* quote */
.quote{display:flex;flex-direction:column;justify-content:center;height:640px;text-align:center}
.quote q{font-size:70px;line-height:1.14;font-weight:650;letter-spacing:-.03em;quotes:none;max-width:1250px;margin:0 auto}
.quote .by{font-size:20px;color:var(--muted);margin-top:36px}

/* lab */
.lab{display:grid;grid-template-columns:560px 1fr;gap:60px;margin-top:30px;height:600px}
.lb{margin-bottom:18px}
.lb .h{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--a2);font-weight:600;margin-bottom:8px}
.lb p{font-size:18px;line-height:1.45;color:var(--ink)}
.lb ol{margin-left:22px}
.lb ol li{font-size:17px;line-height:1.35;padding:5px 0;color:var(--ink)}
.lb ul.chk{list-style:none}
.lb ul.chk li{font-size:17px;line-height:1.35;padding:6px 0 6px 30px;position:relative;color:var(--ink)}
.lb ul.chk li::before{content:"";position:absolute;left:0;top:9px;width:15px;height:15px;border:1.5px solid rgba(79,227,193,.6);border-radius:5px}
.gatebar{border:1px solid rgba(79,227,193,.45);background:rgba(79,227,193,.07);border-radius:16px;padding:15px 20px;display:flex;gap:14px;align-items:center;margin-top:4px}
.gatebar .ic{width:12px;height:12px;border-radius:50%;background:var(--a2);box-shadow:0 0 18px var(--a2);flex:none}
.gatebar b{font-size:18px;font-weight:600}
.gatebar span{font-size:16px;color:var(--muted);display:block;margin-top:3px;line-height:1.35}

/* definition / anatomy */
.defbox{margin-top:34px;border:1px solid var(--line);border-radius:22px;background:var(--card);padding:30px 34px}
.defbox .term{font-size:30px;font-weight:650}
.defbox .mean{font-size:22px;color:var(--muted);margin-top:10px;line-height:1.45}

/* section divider */
.sect{display:flex;flex-direction:column;justify-content:center;height:660px}
.sect .n{font-size:200px;font-weight:700;letter-spacing:-.05em;line-height:.85;color:rgba(255,255,255,.07)}
.sect h2{font-size:76px;margin-top:-40px}
.sect p{font-size:23px;color:var(--muted);margin-top:22px;max-width:820px;line-height:1.45}

/* step reveal */
.step{opacity:0;transform:translateY(10px);transition:opacity .45s ease,transform .45s ease}
.step.on{opacity:1;transform:none}

/* chrome */
.progress{position:fixed;left:0;top:0;height:3px;background:linear-gradient(90deg,var(--a1),var(--a2));transition:width .4s;z-index:6}
.hint{position:fixed;right:20px;bottom:14px;font-size:12px;color:var(--faint);letter-spacing:.06em;z-index:4}
.hint kbd{border:1px solid var(--line);border-radius:4px;padding:1px 6px;font-family:inherit;color:var(--muted)}
.panel{position:fixed;top:0;bottom:0;width:400px;background:rgba(10,14,24,.97);border-left:1px solid var(--line);padding:28px;transform:translateX(100%);transition:transform .3s;right:0;overflow:auto;z-index:7}
.panel.open{transform:none}
.panel h3{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--a2);margin-bottom:14px}
.panel p{font-size:16px;line-height:1.6}
.panel .st{font-size:13px;color:var(--muted);margin-bottom:14px}
.menu{left:0;right:auto;border-left:0;border-right:1px solid var(--line);transform:translateX(-100%);width:430px}
.menu .grp{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--faint);margin:18px 0 6px;font-weight:600}
.menu button{display:block;width:100%;text-align:left;background:none;border:0;color:var(--muted);font:500 15px var(--font);padding:8px 10px;border-radius:8px;cursor:pointer}
.menu button:hover,.menu button:focus-visible,.menu button.cur{background:rgba(124,156,255,.12);color:var(--ink);outline:none}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

JS = """
(function(){
  var stage=document.getElementById('stage');
  var slides=[].slice.call(document.querySelectorAll('.slide'));
  var cur=0;
  function fit(){var s=Math.min(innerWidth/1600,innerHeight/900);
    stage.style.transform='translate(-50%,-50%) scale('+s+')';}
  addEventListener('resize',fit);fit();
  function steps(i){return [].slice.call(slides[i].querySelectorAll('.step'));}
  function show(i,all){
    cur=Math.max(0,Math.min(slides.length-1,i));
    slides.forEach(function(s,k){s.classList.toggle('active',k===cur);});
    steps(cur).forEach(function(e){e.classList.toggle('on',!!all);});
    slides[cur].querySelectorAll('.pg').forEach(function(p){p.textContent=(cur+1)+' / '+slides.length;});
    document.getElementById('noteText').textContent=slides[cur].dataset.notes||'No notes for this slide.';
    document.getElementById('noteTitle').textContent=(cur+1)+'. '+slides[cur].dataset.title;
    document.getElementById('prog').style.width=((cur+1)/slides.length*100)+'%';
    [].forEach.call(document.querySelectorAll('#menuList button'),function(b){
      b.classList.toggle('cur',parseInt(b.dataset.i,10)===cur);});
    if(location.hash!=='#'+(cur+1)){history.replaceState(null,'','#'+(cur+1));}
  }
  function next(){var h=steps(cur).filter(function(e){return !e.classList.contains('on');});
    if(h.length){h[0].classList.add('on');}else if(cur<slides.length-1){show(cur+1,false);}}
  function prev(){var v=steps(cur).filter(function(e){return e.classList.contains('on');});
    if(v.length){v[v.length-1].classList.remove('on');}else if(cur>0){show(cur-1,true);}}
  var list=document.getElementById('menuList'),lastGrp=null;
  slides.forEach(function(s,k){
    if(s.dataset.group&&s.dataset.group!==lastGrp){lastGrp=s.dataset.group;
      var g=document.createElement('div');g.className='grp';g.textContent=lastGrp;list.appendChild(g);}
    var b=document.createElement('button');b.type='button';b.dataset.i=k;
    b.textContent=(k+1)+'.  '+s.dataset.title;
    b.addEventListener('click',function(){show(k,true);document.getElementById('menu').classList.remove('open');});
    list.appendChild(b);});
  addEventListener('keydown',function(e){
    var k=e.key.toLowerCase();
    if(k==='arrowright'||k===' '||k==='pagedown'){e.preventDefault();next();}
    else if(k==='arrowleft'||k==='pageup'){e.preventDefault();prev();}
    else if(k==='arrowdown'){e.preventDefault();show(cur+1,false);}
    else if(k==='arrowup'){e.preventDefault();show(cur-1,true);}
    else if(k==='n'){document.getElementById('notes').classList.toggle('open');}
    else if(k==='m'){var m=document.getElementById('menu');m.classList.toggle('open');
      if(m.classList.contains('open')){var c=m.querySelector('button.cur')||m.querySelector('button');if(c)c.focus();}}
    else if(k==='f'){if(!document.fullscreenElement){document.documentElement.requestFullscreen();}else{document.exitFullscreen();}}
    else if(k==='escape'){document.getElementById('menu').classList.remove('open');document.getElementById('notes').classList.remove('open');}
    else if(k==='home'){show(0,false);}
    else if(k==='end'){show(slides.length-1,true);}
  });
  stage.addEventListener('click',function(e){if(e.target.closest('.panel'))return;next();});
  var h=parseInt((location.hash||'').slice(1),10);
  if(h>0){show(h-1,true);}else{show(0,false);}
})();
"""

# ------------------------------------------------------------ svg helpers ---
MARKERS = """
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#56627c"/></marker>
<marker id="ahg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#4fe3c1"/></marker>
<marker id="ahr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ff7a7a"/></marker>
</defs></svg>
"""


def step(inner):
    return '<g class="step">%s</g>' % inner


def box(x, y, w, h, title, sub="", num=None, cls="", align="center", small=False):
    """A rounded node box."""
    t = ' sm' if small else ''
    o = ['<g class="node %s">' % cls,
         '<rect x="%g" y="%g" width="%g" height="%g" rx="14"/>' % (x, y, w, h)]
    if align == "center":
        cx = x + w / 2.0
        if sub:
            o.append('<text class="t%s" x="%g" y="%g" text-anchor="middle">%s</text>' % (t, cx, y + h / 2.0 - 4, esc(title)))
            o.append('<text class="s" x="%g" y="%g" text-anchor="middle">%s</text>' % (cx, y + h / 2.0 + 15, esc(sub)))
        else:
            o.append('<text class="t%s" x="%g" y="%g" text-anchor="middle">%s</text>' % (t, cx, y + h / 2.0 + 6, esc(title)))
    else:
        tx = x + (44 if num else 18)
        if num:
            o.append('<text class="no" x="%g" y="%g">%s</text>' % (x + 16, y + h / 2.0 + (0 if sub else 5), esc(num)))
        if sub:
            o.append('<text class="t%s" x="%g" y="%g">%s</text>' % (t, tx, y + h / 2.0 - 4, esc(title)))
            o.append('<text class="s" x="%g" y="%g">%s</text>' % (tx, y + h / 2.0 + 15, esc(sub)))
        else:
            o.append('<text class="t%s" x="%g" y="%g">%s</text>' % (t, tx, y + h / 2.0 + 6, esc(title)))
    o.append('</g>')
    return "".join(o)


def path(d, cls="conn", marker="ah"):
    m = ' marker-end="url(#%s)"' % marker if marker else ''
    return '<path class="%s" d="%s"%s/>' % (cls, d, m)


def txt(x, y, s, cls="mut", anchor="start"):
    return '<text class="%s" x="%g" y="%g" text-anchor="%s">%s</text>' % (cls, x, y, anchor, esc(s))


def svg(body, w=760, h=520, label=""):
    return ('<svg viewBox="0 0 %g %g" role="img" aria-label="%s">%s</svg>'
            % (w, h, esc(label), body))


def chain(items, x=10, y=230, bw=150, bh=60, gap=34, cls_last="end", vertical=False):
    """Horizontal chain of boxes with arrows; items = (title, sub) tuples."""
    out = []
    for i, it in enumerate(items):
        t, s = (it + ("",))[:2] if isinstance(it, tuple) else (it, "")
        cls = cls_last if i == len(items) - 1 else ""
        g = box(x + i * (bw + gap), y, bw, bh, t, s, cls=cls)
        if i:
            g = path("M%g,%g H%g" % (x + i * (bw + gap) - gap + 2, y + bh / 2.0,
                                     x + i * (bw + gap) - 8), ) + g
        out.append(step(g))
    return "".join(out)


# ------------------------------------------------------------- slide html ---
def slide(title, group, notes, body, label="", heading="", sub=""):
    head = ""
    if label:
        parts = label.split("|")
        lab = parts[0] if len(parts) == 1 else ('%s <span>/</span> %s' % (parts[0], parts[1]))
        head += '<div class="label">%s</div>' % lab
    if heading:
        head += '<h2%s>%s</h2>' % (' class="sm"' if len(heading) > 52 else '', heading)
    if sub:
        head += '<p class="sub">%s</p>' % sub
    return ('<section class="slide" data-title="%s" data-group="%s" data-notes="%s">%s%s'
            '<footer class="f"><span>AI-enabled SDLC</span><span class="pg"></span></footer></section>'
            % (esc(title), esc(group), esc(notes), head, body))


def concept(anchor_title, anchor_text, principles, diagram, cap="",
            stat=None, anchor_kicker="Real world anchor", wide=False):
    left = ['<div><div class="anchor"><div class="k">%s</div><b>%s</b><p>%s</p></div>'
            % (esc(anchor_kicker), esc(anchor_title), esc(anchor_text))]
    left.append('<div class="pk">Principles</div><ul class="pr">')
    for p in principles:
        left.append('<li>%s</li>' % p)
    left.append('</ul>')
    if stat:
        n, cls, t = stat
        left.append('<div class="stat"><div class="n %s">%s</div><div class="t">%s</div></div>'
                    % (cls, esc(n), t))
    left.append('</div>')
    right = '<div class="dia">%s%s</div>' % (
        ('<div class="cap">%s</div>' % esc(cap)) if cap else '', diagram)
    return '<div class="cols%s">%s%s</div>' % (' wide' if wide else '', "".join(left), right)


def cards(items, cols=3, numbered=True):
    o = ['<div class="cards c%d">' % cols]
    for i, it in enumerate(items):
        num, t, p, cls = (list(it) + ["", ""])[:4] if len(it) > 3 else (list(it) + [""])[:4]
        o.append('<div class="card %s step">%s<b>%s</b><p>%s</p></div>'
                 % (cls, ('<div class="no">%s</div>' % esc(num)) if num else '', esc(t), p))
    o.append('</div>')
    return "".join(o)


def table(headers, rows, size="", colcls=None):
    o = ['<div class="tblwrap"><table class="%s"><thead><tr>' % size]
    for h in headers:
        o.append('<th>%s</th>' % h)
    o.append('</tr></thead><tbody>')
    for r in rows:
        o.append('<tr class="step">')
        for j, c in enumerate(r):
            cc = (colcls[j] if colcls and j < len(colcls) else "")
            o.append('<td class="%s">%s</td>' % (cc, c))
        o.append('</tr>')
    o.append('</tbody></table></div>')
    return "".join(o)


def compare(left_title, left_kick, left_items, right_title, right_kick, right_items):
    def pane(t, k, items, cls):
        o = ['<div class="pane %s step"><div class="kk">%s</div><h3>%s</h3><ul>' % (cls, esc(k), esc(t))]
        for i in items:
            o.append('<li>%s</li>' % i)
        o.append('</ul></div>')
        return "".join(o)
    return '<div class="cmp">%s%s</div>' % (pane(left_title, left_kick, left_items, "bad"),
                                            pane(right_title, right_kick, right_items, "good"))


def quote(text, by=""):
    return ('<div class="quote"><q class="step">%s</q>%s</div>'
            % (text, ('<div class="by step">%s</div>' % esc(by)) if by else ''))


def section(num, title, text):
    return ('<div class="sect"><div class="n">%s</div><h2>%s</h2><p class="step">%s</p></div>'
            % (esc(num), title, esc(text)))


def lab(blocks, diagram, cap="", gate=None):
    left = []
    for h, html in blocks:
        left.append('<div class="lb step"><div class="h">%s</div>%s</div>' % (esc(h), html))
    if gate:
        left.append('<div class="gatebar step"><div class="ic"></div><div><b>%s</b><span>%s</span></div></div>'
                    % (esc(gate[0]), esc(gate[1])))
    right = '<div class="dia">%s%s</div>' % (
        ('<div class="cap">%s</div>' % esc(cap)) if cap else '', diagram)
    return '<div class="lab"><div>%s</div>%s</div>' % ("".join(left), right)


def ol(items):
    return '<ol>%s</ol>' % "".join('<li>%s</li>' % i for i in items)


def chk(items):
    return '<ul class="chk">%s</ul>' % "".join('<li>%s</li>' % i for i in items)


def page(title, slides_html):
    return ("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>%s</style>
</head>
<body>
<div class="bgfx"></div><div class="grid"></div>
<div class="progress" id="prog"></div>
%s
<div class="stage" id="stage">
%s
</div>
<aside class="panel" id="notes" aria-label="Speaker notes">
  <h3>Speaker notes</h3><div class="st" id="noteTitle"></div><p id="noteText"></p></aside>
<aside class="panel menu" id="menu" aria-label="Slide menu"><h3>Slides</h3><div id="menuList"></div></aside>
<div class="hint"><kbd>&rarr;</kbd> next &nbsp;<kbd>&darr;</kbd> slide &nbsp;<kbd>N</kbd> notes &nbsp;<kbd>M</kbd> menu &nbsp;<kbd>F</kbd> fullscreen</div>
<script>%s</script>
</body>
</html>
""" % (esc(title), CSS, MARKERS, slides_html, JS))

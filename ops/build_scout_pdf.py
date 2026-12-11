# -*- coding: utf-8 -*-
# Deal Scout internal PDF proof. Usage: python3 build_scout_pdf.py [deals.json] [logo.jpg] [out.pdf]
# Proof-only extras (never on the live site): new-row highlight for meta.version, and a closing
# "Proof notes" page with the current version's changelog entry.
import json, re, sys
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, HRFlowable, Image, PageBreak)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

DEALS = sys.argv[1] if len(sys.argv) > 1 else 'deals.json'
LOGO  = sys.argv[2] if len(sys.argv) > 2 else 'logo.png'
OUT   = sys.argv[3] if len(sys.argv) > 3 else 'MEP_PE_Deal_Scout_Commercial_PROOF.pdf'
d = json.load(open(DEALS))
m = d['meta']; c = m['counts']
MONTHS=['','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
FULLM=['','January','February','March','April','May','June','July','August','September','October','November','December']
ct = m['current_through'].split('-')
HEADING = "Deal Scout"
TAGLINE = "Private Equity Deal Intelligence for the Trades"
SUBHEAD = ("Commercial-Only &nbsp;·&nbsp; U.S. private-equity–sponsored Mechanical, Electrical, Plumbing (MEP) "
           "and Fire, Life-Safety, Security trade contractor transactions &nbsp;·&nbsp; Baseline: January 1, 2025 – %s %s" % (FULLM[int(ct[1])], ct[0]))

NAVY=colors.HexColor("#1B2A4A"); STEEL=colors.HexColor("#3E5C82"); INK=colors.HexColor("#222222")
GREY=colors.HexColor("#5A6472"); RULE=colors.HexColor("#C7D0DC"); LIGHT=colors.HexColor("#EEF2F7")
TPLAT=colors.HexColor("#E4EFE9"); TADD=colors.HexColor("#ECE6F2"); TREC=colors.HexColor("#F4E7DE")
NEWROW=colors.HexColor("#FFF4CC")

ss=getSampleStyleSheet()
def S(n,**k): return ParagraphStyle(n,parent=ss['Normal'],**k)
h1=S('h1',fontName='Helvetica-Bold',fontSize=22,textColor=NAVY,leading=24,spaceAfter=1)
tagline=S('tagline',fontName='Helvetica-Bold',fontSize=11.5,textColor=STEEL,leading=14,spaceAfter=3)
sub=S('sub',fontName='Helvetica',fontSize=9,textColor=GREY,leading=12)
sect=S('sect',fontName='Helvetica-Bold',fontSize=11,textColor=NAVY,leading=13,spaceBefore=10,spaceAfter=4)
th=S('th',fontName='Helvetica-Bold',fontSize=7.5,textColor=colors.white,leading=9)
cel=S('cel',fontName='Helvetica',fontSize=6.2,textColor=INK,leading=7.6)
cels=S('cels',fontName='Helvetica',fontSize=6,textColor=STEEL,leading=7.4)
celg=S('celg',fontName='Helvetica',fontSize=6,textColor=GREY,leading=7.4)
tagp=S('tagp',fontName='Helvetica-Bold',fontSize=5.6,textColor=colors.HexColor("#1B4A3A"),leading=7)
taga=S('taga',fontName='Helvetica-Bold',fontSize=5.6,textColor=colors.HexColor("#4A3A6A"),leading=7)
tagr=S('tagr',fontName='Helvetica-Bold',fontSize=5.6,textColor=colors.HexColor("#7A3B1E"),leading=7)
note=S('note',fontName='Helvetica',fontSize=6.6,textColor=GREY,leading=9)
mk=S('mk',fontName='Helvetica-Bold',fontSize=6.5,textColor=INK,leading=8.5)
mv=S('mv',fontName='Helvetica',fontSize=6.5,textColor=INK,leading=8.5)
t5h=S('t5h',fontName='Helvetica-Bold',fontSize=8,textColor=STEEL,leading=10,spaceBefore=4)
t5d=S('t5d',fontName='Helvetica',fontSize=7.4,textColor=INK,leading=9.5)
t5w=S('t5w',fontName='Helvetica-Oblique',fontSize=7.4,textColor=colors.HexColor("#333333"),leading=9.5,spaceAfter=2)
ih=S('ih',fontName='Helvetica-Bold',fontSize=7.6,textColor=STEEL,leading=9,spaceBefore=5,spaceAfter=1)
il=S('il',fontName='Helvetica',fontSize=6.8,textColor=INK,leading=8.6)
foot=S('foot',fontName='Helvetica',fontSize=6,textColor=GREY,leading=8)

def fmtdate(s):
    if not s: return '—'
    p=s.split('-')
    if len(p)==3: return "%s %d, %s"%(MONTHS[int(p[1])],int(p[2]),p[0])
    if len(p)==2: return "%s %s"%(MONTHS[int(p[1])],p[0])
    return p[0]
def tagstyle(t):
    s=(t or '').lower()
    if 'platform' in s or 'buyout' in s: return tagp,TPLAT
    if 'recap' in s: return tagr,TREC
    return taga,TADD
def esc(x): return (x if x is not None else '').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def datekey(x):
    p=(x.get('transaction_date') or '0').split('-')
    y=int(p[0]) if p[0].isdigit() else 0
    mo=int(p[1]) if len(p)>1 and p[1].isdigit() else 0
    dy=int(p[2]) if len(p)>2 and p[2].isdigit() else 0
    return (y,mo,dy)

story=[]
logo=Image(LOGO,width=1.7*inch,height=1.7*inch/3.472,mask='auto')
CTA_URL="https://calendly.com/savirett-runding/m-a-deal-scout-ceo-perspective"
cta=S('cta',fontName='Helvetica-Bold',fontSize=7.2,textColor=colors.white,leading=9,alignment=1)
ctab=Table([[Paragraph('<link href="%s">Book Now</link>'%CTA_URL,cta)]],colWidths=[1.1*inch])
ctab.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('ROUNDEDCORNERS',[8,8,8,8]),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5)]))
brandblock=Table([[logo]],colWidths=[1.9*inch])
brandblock.setStyle(TableStyle([('ALIGN',(0,0),(-1,-1),'RIGHT'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
titleblock=[Paragraph(HEADING,h1),Paragraph(TAGLINE,tagline),Paragraph(SUBHEAD,sub)]
head=Table([[titleblock,brandblock]],colWidths=[8.3*inch,1.9*inch])
head.setStyle(TableStyle([('VALIGN',(0,0),(0,0),'TOP'),('VALIGN',(1,0),(1,0),'MIDDLE'),('ALIGN',(1,0),(1,0),'RIGHT'),
  ('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story.append(head); story.append(Spacer(1,10))

mrows=[[Paragraph("Tracked line items",mk),Paragraph("%s (aggregates: Pye-Barker 57 FY2025 + 22 H1 2026)"%c['tracked_line_items'],mv),
        Paragraph("Implied transaction volume",mk),Paragraph("%s incl. aggregates"%c['implied_transaction_volume'],mv)],
       [Paragraph("Platform / recap events",mk),Paragraph("%s"%c['platform_recap_events'],mv),
        Paragraph("Active commercial platforms",mk),Paragraph("%s"%c['active_commercial_platforms'],mv)],
       [Paragraph("Transaction Date field",mk),Paragraph("Deal announcement/close date per source; precision noted.",mv),
        Paragraph("Data rule",mk),Paragraph("Verified public sources only; never estimated. Blank = undisclosed.",mv)]]
mt=Table(mrows,colWidths=[1.4*inch,3.0*inch,1.5*inch,4.3*inch])
mt.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),LIGHT),('BOX',(0,0),(-1,-1),0.5,RULE),('INNERGRID',(0,0),(-1,-1),0.5,RULE),
  ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),
  ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5)]))
story.append(mt); story.append(Spacer(1,10))
ctalede=ParagraphStyle('ctalede',parent=tagline,alignment=1,spaceAfter=0)
ctablock=Table([[Paragraph('For more M&amp;A insight with our CEO',ctalede)],[Spacer(1,5)],[ctab]],colWidths=[4*inch])
ctablock.setStyle(TableStyle([('ALIGN',(0,0),(-1,-1),'CENTER'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
ctablock.hAlign='CENTER'
story.append(ctablock); story.append(Spacer(1,10))

story.append(Paragraph("01 — Master Deal Tracker (Full Dataset — Commercial Only)",sect))
hdr=[Paragraph(x,th) for x in ["#","Acquirer / Sponsor","Target","Subsector","Geography","Deal Type","Transaction Date","Source"]]
data=[hdr]; n=0; newidx=[]
active=sorted([x for x in d['deals'] if not x.get('archived')],key=datekey,reverse=True)
for deal in active:
    n+=1; ts,_=tagstyle(deal['deal_type'])
    if deal.get('new_in')==m['version']: newidx.append(n)
    date_p=Paragraph(fmtdate(deal['transaction_date'])+(' <font size=5 color="#5A6472">(%s)</font>'%esc(deal.get('date_basis')) if deal.get('date_basis') else ''),celg)
    data.append([Paragraph(str(n),celg),Paragraph(esc(deal['sponsor']),cel),Paragraph(esc(deal['target']),cel),
                 Paragraph(esc(deal['subsector']),cel),Paragraph(esc(deal.get('geography')) or '—',cel),
                 Paragraph(esc(deal['deal_type']),ts),date_p,Paragraph(esc(deal['source']),cels)])
cw=[0.28*inch,1.9*inch,1.7*inch,1.6*inch,1.5*inch,1.05*inch,0.95*inch,1.12*inch]
mtab=Table(data,colWidths=cw,repeatRows=1)
st=[('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.4,RULE),('VALIGN',(0,0),(-1,-1),'TOP'),
  ('TOPPADDING',(0,0),(-1,0),4),('BOTTOMPADDING',(0,0),(-1,0),4),('TOPPADDING',(0,1),(-1,-1),2.2),('BOTTOMPADDING',(0,1),(-1,-1),2.2),
  ('LEFTPADDING',(0,0),(-1,-1),3),('RIGHTPADDING',(0,0),(-1,-1),3)]
for i in range(1,len(data)):
    if i%2==0: st.append(('BACKGROUND',(0,i),(-1,i),LIGHT))
for i in newidx: st.append(('BACKGROUND',(0,i),(-1,i),NEWROW))
mtab.setStyle(TableStyle(st)); story.append(mtab)

arch=re.sub(r'\s*(archived in v[\d.]+|in v[\d.]+|v[\d.]+)','',d['notes']['archive']).replace('Archive note:','').strip()
story.append(Spacer(1,5)); story.append(Paragraph("<b>Scope note.</b> "+esc(arch),note))

story.append(Paragraph("02 — Top 5 Deals (Signal Over Volume)",sect))
for t in d['top5']:
    story.append(Paragraph("%d. %s — %s"%(t['rank'],esc(t['deal']).replace('-&gt;','→'),esc(t['type'])),t5h))
    story.append(Paragraph(esc(t['description']),t5d))
    story.append(Paragraph("<b>Why it matters:</b> "+esc(t['why_it_matters']),t5w))

story.append(Paragraph("03 — Top 10 Deal Snapshot (Broad Coverage)",sect))
t10=[[Paragraph(x,th) for x in ["Acquirer / Sponsor → Target","Subsector","Deal Type"]]]
for t in d['top10']:
    ts,_=tagstyle(t['type'])
    t10.append([Paragraph(esc(t['deal']).replace('-&gt;','→'),cel),Paragraph(esc(t['subsector']),cel),Paragraph(esc(t['type']),ts)])
t10t=Table(t10,colWidths=[4.6*inch,2.4*inch,1.5*inch],repeatRows=1)
s2=[('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.4,RULE),('VALIGN',(0,0),(-1,-1),'TOP'),
    ('TOPPADDING',(0,0),(-1,0),4),('BOTTOMPADDING',(0,0),(-1,0),4),('TOPPADDING',(0,1),(-1,-1),3),('BOTTOMPADDING',(0,1),(-1,-1),3),
    ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5)]
for i in range(1,len(t10)):
    if i%2==0: s2.append(('BACKGROUND',(0,i),(-1,i),LIGHT))
t10t.setStyle(TableStyle(s2)); story.append(t10t)

story.append(Paragraph("04 — Platform &amp; Sponsor Intelligence (Commercial)",sect))
for b in d['intel']:
    story.append(Paragraph(esc(b['h']),ih))
    for it in b['items']:
        story.append(Paragraph("•&nbsp; "+esc(it).replace('-&gt;','→'),il))

story.append(Spacer(1,10)); story.append(HRFlowable(width="100%",thickness=0.5,color=RULE,spaceAfter=4))
story.append(Paragraph("Transaction Date = date deal was announced or closed per cited source. Sources: verified public "
                       "disclosures only. Blanks = data unavailable. &nbsp;|&nbsp; Runding · Deal Scout — Private Equity Deal Intelligence for the Trades",foot))

story.append(PageBreak())
story.append(Paragraph("INTERNAL PROOF NOTES — not shown on the live site",sect))
story.append(Paragraph("Version %s · last updated %s · %d new rows highlighted in yellow in Section 01."%(m['version'],m['last_updated'],len(newidx)),t5d))
cl=[x for x in d['changelog'] if x['version']==m['version']]
for x in cl: story.append(Spacer(1,4)); story.append(Paragraph(esc(x['change']),t5d))

LW,LH=landscape(letter)
def header(canvas,doc):
    canvas.saveState()
    canvas.setFillColor(NAVY); canvas.rect(0,LH-24,LW,24,fill=1,stroke=0)
    canvas.setFillColor(colors.white); canvas.setFont('Helvetica-Bold',8.5)
    canvas.drawString(28,LH-16,"PRIVATE EQUITY DEAL SCOUT      |      COMMERCIAL ONLY")
    canvas.drawRightString(LW-28,LH-16,"UPDATED MONTHLY")
    canvas.setFillColor(GREY); canvas.setFont('Helvetica',6)
    canvas.drawRightString(LW-28,14,"Page %d"%doc.page)
    canvas.drawString(28,14,"PROOF · v%s · %s"%(m['version'],m['last_updated']))
    canvas.restoreState()

doc=BaseDocTemplate(OUT,pagesize=landscape(letter),leftMargin=0.4*inch,rightMargin=0.4*inch,topMargin=0.5*inch,bottomMargin=0.35*inch,
    title="Deal Scout - Private Equity Deal Intelligence for the Trades",author="Runding")
frame=Frame(0.4*inch,0.35*inch,LW-0.8*inch,LH-0.85*inch,id='f')
doc.addPageTemplates([PageTemplate(id='p',frames=[frame],onPage=header)])
doc.build(story)
print("rebuilt", OUT, "rows", n, "new", len(newidx))

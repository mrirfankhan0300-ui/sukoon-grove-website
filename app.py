
import streamlit as st
from datetime import date

st.set_page_config(page_title="Sukoon Grove | Wellness & Retreats", page_icon="✨", layout="wide")

# ---------- DESIGN SYSTEM ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');
:root{--forest:#173c32;--forest2:#244f40;--sage:#8b9b7c;--cream:#f7f5ef;--paper:#fffefa;--clay:#b8795d;--ink:#26352e;--muted:#68766d;--line:#e5e0d5}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--cream)}
header[data-testid="stHeader"]{background:transparent}
#MainMenu,footer{visibility:hidden}
.block-container{max-width:1320px;padding-top:1rem;padding-bottom:2rem}
h1,h2,h3{font-family:'Playfair Display',serif!important;font-weight:500!important}
div.stButton>button,div.stFormSubmitButton>button{background:var(--forest);color:#fff;border:1px solid var(--forest);border-radius:2px;padding:.65rem 1.3rem;font-size:11px;letter-spacing:1.2px;text-transform:uppercase}
div.stButton>button:hover,div.stFormSubmitButton>button:hover{background:var(--clay);border-color:var(--clay);color:white}
a{color:var(--forest)!important}
.brand{font-family:'Playfair Display',serif;font-size:29px;color:var(--forest);line-height:1}
.brand-sub{font-size:9px;letter-spacing:3px;color:#7c897e;text-transform:uppercase;margin-top:5px}
.navline{border-bottom:1px solid var(--line);padding:8px 0 20px;margin-bottom:18px}
.kicker{font-size:10px;letter-spacing:3px;text-transform:uppercase;color:var(--clay);font-weight:700}
.hero{min-height:590px;border-radius:4px;background:linear-gradient(90deg,rgba(13,38,31,.78),rgba(13,38,31,.35) 55%,rgba(13,38,31,.08)),url('https://images.unsplash.com/photo-1448375240586-882707db888b?auto=format&fit=crop&w=2200&q=90') center 54%/cover;display:flex;flex-direction:column;justify-content:center;padding:6%}
.hero h1{font-size:clamp(48px,6.4vw,86px)!important;line-height:1.02;color:#fff;max-width:720px;margin:15px 0}
.hero p{font-size:15px;line-height:1.9;color:#f2f1e9;max-width:540px}
.hero .kicker{color:#e6c4a7}
.hero-note{color:#fff;font-size:10px;letter-spacing:2px;text-transform:uppercase;margin-top:22px}
.section{padding:76px 0 12px}
.section-title{font-size:clamp(34px,4vw,52px);line-height:1.1;color:var(--forest);margin:7px 0 14px}
.lead{font-size:15px;line-height:1.9;color:var(--muted);max-width:650px}
.small{font-size:12px;color:var(--muted);line-height:1.8}
.card{background:var(--paper);border:1px solid var(--line);padding:24px;min-height:205px}
.card h3{font-size:26px;color:var(--forest);margin:8px 0}
.card p{font-size:13px;line-height:1.8;color:var(--muted)}
.tag{display:inline-block;background:#e9eee5;color:#47634d;padding:6px 11px;border-radius:30px;font-size:9px;letter-spacing:1.3px;text-transform:uppercase}
.photo-caption{font-size:11px;letter-spacing:1px;color:#758177;text-transform:uppercase;margin-top:8px}
.stat{font-family:'Playfair Display',serif;font-size:38px;color:var(--forest)}
.stat-label{font-size:10px;letter-spacing:1.5px;color:var(--muted);text-transform:uppercase}
.quote{background:#e9e7dc;padding:42px 8%;border-left:3px solid var(--clay);font-family:'Playfair Display',serif;font-size:clamp(22px,3vw,32px);line-height:1.45;color:var(--forest)}
.event{border-top:1px solid var(--line);padding:20px 0}
.event-date{font-size:10px;letter-spacing:2px;color:var(--clay);font-weight:700}
.event-title{font-family:'Playfair Display',serif;font-size:25px;color:var(--forest)}
.footer{background:var(--forest);color:#f7f5ef;padding:45px 5%;margin-top:65px}
.footer p{font-size:12px;line-height:1.9;color:#d8e0d6}
div[data-testid="stForm"]{background:var(--paper);padding:24px;border:1px solid var(--line);border-radius:3px}
details{background:#fffefa!important;border:1px solid var(--line)!important;padding:12px!important}
@media(max-width:700px){.hero{min-height:480px;padding:8%}.section{padding-top:50px}.navhide{display:none}}
</style>
""", unsafe_allow_html=True)

# ---------- NAV ----------
nav1, nav2 = st.columns([1, 2.5], vertical_alignment="center")
with nav1:
    st.markdown('<div class="brand">Sukoon Grove</div><div class="brand-sub">Retreat · Restore · Reconnect</div>', unsafe_allow_html=True)
with nav2:
    st.markdown('<div style="text-align:right;color:#59675e;font-size:10px;letter-spacing:1.3px;text-transform:uppercase;padding-top:10px">OUR STORY　 EXPERIENCES　 RETREATS　 EVENTS　 JOURNAL　 CONTACT</div>', unsafe_allow_html=True)
st.markdown('<div class="navline"></div>', unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="hero">
 <div class="kicker">A nature-led wellbeing destination</div>
 <h1>Find your way<br>back to calm.</h1>
 <p>Step away from the noise and into a gentler rhythm. Discover mindful experiences, restorative retreats and meaningful time in nature.</p>
 <div class="hero-note">Mindful living · Small group experiences · Room to breathe</div>
</div>
""", unsafe_allow_html=True)
st.write("")
h1,h2,h3=st.columns(3)
for col,num,label in [(h1,"01","MOVE WITH EASE"),(h2,"02","BREATHE DEEPLY"),(h3,"03","RECONNECT WITH NATURE")]:
    with col:
        st.markdown(f'<div style="padding:18px 0;border-bottom:1px solid #ded9cd"><span class="kicker">{num}</span><span style="margin-left:14px;font-size:11px;letter-spacing:1.4px;color:#526258">{label}</span></div>',unsafe_allow_html=True)

# ---------- STORY ----------
st.markdown('<div class="section"><div class="kicker">A place to pause</div><div class="section-title">A little less noise.<br>A little more you.</div></div>',unsafe_allow_html=True)
a,b=st.columns([1.08,1],gap="large")
with a:
    st.image("https://images.unsplash.com/photo-1510798831971-661eb04b3739?auto=format&fit=crop&w=1200&q=90",use_container_width=True)
with b:
    st.markdown('<div style="padding:12px 0 0"><p class="lead">Sukoon Grove is a welcoming retreat concept shaped around a simple idea: wellbeing should feel natural, personal and accessible.</p><p class="small">Our spaces and sessions bring together mindful movement, guided breathing, creative reflection and time outdoors. Come for a single class, spend a day with us or make a weekend of it.</p><p class="small">There is no perfect way to begin. You can arrive exactly as you are, choose the experience that feels right, and move at your own pace.</p><br><span class="tag">Gentle by nature · Thoughtful by design</span></div>',unsafe_allow_html=True)

# ---------- EXPERIENCES ----------
st.markdown('<div class="section"><div class="kicker">Explore what feels right</div><div class="section-title">Experiences for everyday wellbeing</div><p class="lead">Thoughtfully guided sessions for beginners, regular practitioners and anyone who needs a moment to reset.</p></div>',unsafe_allow_html=True)
experiences=[
("https://images.unsplash.com/photo-1506126613408-eca07ce68773?auto=format&fit=crop&w=1000&q=90","01 / MOVE","Mindful movement","Gentle yoga-inspired movement, mobility and stretching in a calm, supportive setting."),
("https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?auto=format&fit=crop&w=1000&q=90","02 / BREATHE","Breath & meditation","Guided breathing, quiet reflection and simple meditation practices for daily life."),
("https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1000&q=90","03 / EXPLORE","Nature connection","Mindful walks, garden time and outdoor activities that invite you to slow down."),
("https://images.unsplash.com/photo-1545205597-3d9d02c29597?auto=format&fit=crop&w=1000&q=90","04 / RESTORE","Restorative sessions","Unhurried relaxation sessions designed to help you pause and recharge."),
]
for row in range(2):
    cc=st.columns(2,gap="large")
    for j in range(2):
        idx=row*2+j
        with cc[j]:
            url,kicker,title,desc=experiences[idx]
            st.image(url,use_container_width=True)
            st.markdown(f'<div class="card"><div class="kicker">{kicker}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

# ---------- RETREATS ----------
st.markdown('<div class="section"><div class="kicker">Take a deeper pause</div><div class="section-title">Retreats with room to breathe</div></div>',unsafe_allow_html=True)
r1,r2=st.columns([1.15,1],gap="large")
with r1:
    st.image("https://images.unsplash.com/photo-1445019980597-93fa8acb246c?auto=format&fit=crop&w=1300&q=90",use_container_width=True)
with r2:
    st.markdown('<div style="padding:8px 0"><span class="tag">Featured experience</span><h2 style="font-size:34px;color:#173c32">The weekend reset</h2><p class="lead">Two unhurried days to step out of routine and return with a clearer head.</p><p class="small">• Morning movement and breathing<br>• Guided nature experiences<br>• Nourishing shared meals<br>• Journaling and quiet reflection<br>• Open time to rest and recharge</p></div>',unsafe_allow_html=True)
    st.button("Enquire about retreats",key="retreat_enquire",on_click=lambda: st.session_state.update({"show_booking":True}))
if st.session_state.get("show_booking"):
    st.info("Use the enquiry form below and select Weekend retreat.")

# ---------- DAY VISIT ----------
st.markdown('<div class="section"><div class="kicker">A day at the grove</div><div class="section-title">Follow a softer rhythm</div></div>',unsafe_allow_html=True)
daycols=st.columns(4)
dayparts=[
("08:00","Arrive gently","Welcome tea and a few quiet moments."),
("09:00","Move & breathe","A guided movement and breath session."),
("11:00","Explore outdoors","A mindful walk or garden activity."),
("13:00","Rest & reflect","A relaxed meal and time for yourself.")
]
for col,(tm,ttl,desc) in zip(daycols,dayparts):
    with col:
        st.markdown(f'<div class="card" style="min-height:190px"><div class="kicker">{tm}</div><h3>{ttl}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

# ---------- UPCOMING EVENTS ----------
st.markdown('<div class="section"><div class="kicker">Gather with us</div><div class="section-title">Upcoming events & workshops</div><p class="lead">Sample programme listings. Update dates and availability before publishing.</p></div>',unsafe_allow_html=True)
events=[
("SAT · 9:00 AM","Slow Flow & Morning Tea","A gentle movement class followed by tea and conversation.","75 MIN"),
("SUN · 4:00 PM","Breathwork Circle","A beginner-friendly guided breathing and relaxation session.","60 MIN"),
("NEXT SAT · 8:30 AM","Green Hour Nature Walk","A slow walk with simple prompts for noticing the natural world.","90 MIN"),
("NEXT SUN · 10:00 AM","Journaling for Clarity","A relaxed guided writing session with reflection prompts.","60 MIN"),
]
for dt,title,desc,dur in events:
    x,y,z=st.columns([1,2.5,1])
    with x: st.markdown(f'<div class="event-date">{dt}</div>',unsafe_allow_html=True)
    with y: st.markdown(f'<div class="event-title">{title}</div><div class="small">{desc}</div>',unsafe_allow_html=True)
    with z: st.markdown(f'<div class="small" style="text-align:right;padding-top:8px">{dur}</div>',unsafe_allow_html=True)
    st.markdown('<div style="border-bottom:1px solid #e5e0d5;margin:16px 0"></div>',unsafe_allow_html=True)

# ---------- GALLERY ----------
st.markdown('<div class="section"><div class="kicker">A glimpse of the atmosphere</div><div class="section-title">Space to simply be</div></div>',unsafe_allow_html=True)
g1,g2,g3=st.columns(3,gap="small")
with g1: st.image("https://images.unsplash.com/photo-1510798831971-661eb04b3739?auto=format&fit=crop&w=900&q=85",use_container_width=True)
with g2: st.image("https://images.unsplash.com/photo-1518837695005-2083093ee35b?auto=format&fit=crop&w=900&q=85",use_container_width=True)
with g3: st.image("https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=900&q=85",use_container_width=True)

# ---------- PEOPLE ----------
st.markdown('<div class="section"><div class="kicker">The people who guide the practice</div><div class="section-title">Care, experience & encouragement</div><p class="lead">Our sample team profiles show how facilitator introductions can appear. Replace these with real team biographies and photographs.</p></div>',unsafe_allow_html=True)
p1,p2,p3=st.columns(3,gap="large")
people=[
("https://images.unsplash.com/photo-1551836022-d5d88e9218df?auto=format&fit=crop&w=800&q=85","Movement guide","A calm, encouraging approach to mindful movement and mobility."),
("https://images.unsplash.com/photo-1580489944761-15a19d654956?auto=format&fit=crop&w=800&q=85","Meditation facilitator","Making breathing and meditation approachable for every experience level."),
("https://images.unsplash.com/photo-150064原?auto=format&fit=crop&w=800&q=85","Nature host","Creating thoughtful outdoor experiences and moments of connection.")
]
# Use valid replacement URL for third portrait
people[2]=("https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=800&q=85","Nature host","Creating thoughtful outdoor experiences and moments of connection.")
for col,(url,role,desc) in zip([p1,p2,p3],people):
    with col:
        st.image(url,use_container_width=True)
        st.markdown(f'<div class="card"><div class="kicker">{role}</div><p>{desc}</p></div>',unsafe_allow_html=True)

# ---------- TESTIMONIALS ----------
st.markdown('<div class="section"><div class="kicker">Words from our community</div></div><div class="quote">“A beautiful pause from the pace of everyday life. I left feeling lighter, calmer and ready to bring a little more balance into my week.”<br><span style="font-family:DM Sans;font-size:10px;letter-spacing:2px;color:#9a765e">— GUEST FEEDBACK · SAMPLE</span></div>',unsafe_allow_html=True)

# ---------- MEMBERSHIP ----------
st.markdown('<div class="section"><div class="kicker">Stay connected</div><div class="section-title">Find a rhythm that works for you</div></div>',unsafe_allow_html=True)
m1,m2,m3=st.columns(3,gap="medium")
plans=[
("Drop-in","A single session","Try one class or workshop and see what feels right.","Flexible"),
("Grove Pass","A bundle of sessions","A simple way to make regular time for your wellbeing.","Multi-visit"),
("Retreat Guest","A complete reset","Join a guided retreat with time to rest and reconnect.","Seasonal")
]
for col,(name,sub,desc,tag) in zip([m1,m2,m3],plans):
    with col:
        st.markdown(f'<div class="card"><span class="tag">{tag}</span><h3>{name}</h3><div class="small"><b>{sub}</b></div><p>{desc}</p></div>',unsafe_allow_html=True)

# ---------- FAQ ----------
st.markdown('<div class="section"><div class="kicker">A few helpful answers</div><div class="section-title">Frequently asked questions</div></div>',unsafe_allow_html=True)
faqs=[
("Do I need previous experience?","No. The sample programme is designed to welcome beginners. Choose a session and tell the team if you have questions before attending."),
("What should I bring?","Comfortable clothing, a water bottle and any personal items you need. Session-specific details can be shared after booking."),
("Can I book for a group?","Yes. Use the enquiry form to ask about private groups and tailored gatherings."),
("Are the events suitable for all ages?","Age suitability depends on the event. Please confirm the details with the organiser before booking."),
("How do I reserve a place?","Send an enquiry through the form below. This demo website does not yet process live bookings or payments.")
]
for q,a in faqs:
    with st.expander(q):
        st.write(a)

# ---------- CONTACT ----------
st.markdown('<div class="section"><div class="kicker">Your next step starts here</div><div class="section-title">Let’s plan your pause.</div><p class="lead">Ask about a session, retreat, group visit or anything you would like to know.</p></div>',unsafe_allow_html=True)
cform,cinfo=st.columns([1.15,.85],gap="large")
with cform:
    with st.form("contact_form",clear_on_submit=True):
        name=st.text_input("Full name")
        email=st.text_input("Email address")
        phone=st.text_input("Phone / WhatsApp (optional)")
        interest=st.selectbox("What are you interested in?",["Mindful movement","Breath & meditation","Nature experiences","Weekend retreat","Private group booking","General enquiry"])
        msg=st.text_area("Your message",height=120)
        submitted=st.form_submit_button("Send enquiry")
        if submitted:
            if not name.strip() or not email.strip():
                st.error("Please enter your name and email address.")
            else:
                st.success("Thank you! This demo has validated your enquiry. Connect an email service or database to receive and store submissions.")
with cinfo:
    st.markdown('<div class="card"><div class="kicker">Visit / connect</div><h3>We would love to hear from you.</h3><p><b>Location</b><br>Update with your real venue address</p><p><b>Email</b><br>hello@yourdomain.com</p><p><b>Phone / WhatsApp</b><br>+92 XXX XXXXXXX</p><p><b>Opening hours</b><br>By appointment · Event days vary</p><p style="color:#a06f55;font-size:11px">Replace all sample contact details before publishing.</p></div>',unsafe_allow_html=True)

# ---------- NEWSLETTER ----------
st.markdown('<div class="section"><div class="quote">Make a little room for calm.<br><span style="font-family:DM Sans;font-size:12px;letter-spacing:1px;color:#68766d">Occasional notes, new gatherings and gentle reminders.</span></div></div>',unsafe_allow_html=True)
with st.form("newsletter"):
    nc1,nc2=st.columns([2,1])
    with nc1: newsletter_email=st.text_input("Your email address",placeholder="inamullahlaghari.com")
    with nc2: st.write(""); news_submit=st.form_submit_button("Join the list")
    if news_submit:
        if "@" in newsletter_email:
            st.success("Thanks for your interest. Connect a mailing-list service to store subscriptions.")
        else:
            st.error("Please enter a valid email address.")

# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
 <div style="font-family:'Playfair Display',serif;font-size:34px">Sukoon Grove</div>
 <p>A softer space for a fuller life.<br>Retreat · Restore · Reconnect</p>
 <div style="border-top:1px solid #49675b;margin-top:25px;padding-top:18px;font-size:10px;letter-spacing:1px;color:#d8e0d6">
 © 2026 SUKOON GROVE　 ·　 WELLBEING　 ·　 RETREATS　 ·　 COMMUNITY
 </div>
</div>
""",unsafe_allow_html=True)

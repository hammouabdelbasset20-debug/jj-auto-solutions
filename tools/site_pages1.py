# -*- coding: utf-8 -*-
from site_build import *
GROUPS=[
("diagnostics","Diagnostics &amp; electrical","scanner","Warning lights, running problems and charging faults, checked before parts are swapped.",[
 ("Diagnostic check","Diagnostic work for warning lights, noises and running problems, named in Nextdoor recommendations.","Named on Nextdoor"),
 ("Alternator replacement","A Google reviewer needed an alternator on a 2005 Nissan Altima and was accommodated the same day.","Google review, Dec 2026")]),
("brakes","Brakes &amp; suspension","brakes","Brake jobs, rotors, power steering hoses and noise checks, from Google reviews and Nextdoor.",[
 ("Brake repair","Brake work for cars and trucks; neighbors recommend the shop for brake jobs.","Google review topics · Nextdoor"),
 ("Rotors","Replaced along with a power steering hose on a customer&#x27;s daughter&#x27;s car.","Google review, 2026"),
 ("Power steering hose","Replaced on the same car, per the same 2026 Google review.","Google review, 2026"),
 ("Squeal and noise check","Neighbors looking into squealing sounds were pointed to the shop.","Nextdoor, Dec 2026")]),
("engine","Engine &amp; transmission","engine","Tune-ups, engine and transmission repair and engine replacement, from the shop&#x27;s Nextdoor story and neighbor recommendations.",[
 ("Tune-ups","Listed in the shop&#x27;s Nextdoor description of its services.","Nextdoor shop story"),
 ("Engine repair","Engine work for everyday cars and trucks, listed on Nextdoor.","Nextdoor shop story"),
 ("Transmission repair","Transmission work, listed on Nextdoor.","Nextdoor shop story"),
 ("Engine replacement","A neighbor recommendation mentions an engine changed in a Toyota Tundra.","Nextdoor, Dec 2026"),
 ("Oil coolant hose replacement","Named in Nextdoor requests that neighbors answered with this shop.","Nextdoor, Dec 2026")]),
("body","Body, paint &amp; collision","paint","Accident and total body repair, auto painting and refinishing, mirrors and running boards.",[
 ("Accident and total body repair","Listed in the shop&#x27;s Nextdoor description: “Accident and Total Body Repair.”","Nextdoor shop story"),
 ("Auto body repair","Named in Google review topics for the shop.","Google review topics"),
 ("Auto painting and refinishing","Listed on Nextdoor: “Plus Auto painting and Refinishing!”","Nextdoor shop story"),
 ("Side-view mirror replacement","A reviewer pulled in unannounced; the part came the next day and the car was out within an hour.","Google review, 2023"),
 ("Running boards installation","Installed in under an hour after a first set ordered online did not fit.","Google review, 2025")]),
("ac","Air conditioning &amp; cooling","fluid","Air conditioning repair and AC compressor work, plus freon checks and hydraulic repair.",[
 ("Air conditioning repair","The Google Maps listing also lists the shop as an air conditioning repair service.","Google Maps listing"),
 ("AC compressor work","Neighbors recommend the shop for AC compressor work and truck AC service.","Nextdoor, Dec 2026"),
 ("Freon check","Named in Nextdoor requests that neighbors answered with this shop.","Nextdoor, Dec 2026"),
 ("Hydraulic repair","The Google Maps listing also lists the shop as a hydraulic repair service.","Google Maps listing")]),
("welding","Trailers &amp; welding","welding","Trailer repair and welding, including the trailer and metal frame jobs described in 2026 reviews.",[
 ("Trailer repair","The Google Maps listing also lists the shop as a trailer repair shop.","Google Maps listing"),
 ("Leaf spring replacement","Broken leaf springs replaced on a trailer used by a business.","Google review, May 2026"),
 ("Diamond plate repair","Diamond plating on the front of a trailer replaced.","Google review, May 2026"),
 ("Welding and metal straightening","A damaged metal pool table frame straightened and rewelded; the reviewer says the shop welds.","Google review, May 2026")]),
("maintenance","Maintenance &amp; oil","oil","Oil changes and routine service for cars and trucks, from the Google listing and Nextdoor.",[
 ("Oil change","Named as a service on the Google Maps listing.","Google Maps listing"),
 ("Routine car and truck service","Truck service and general maintenance named in Nextdoor recommendations.","Nextdoor, Dec 2026")]),
]
def tile(g):
    sid,title,im,intro,items=g; return f'<a class="CatTile CatTile--{sid}" href="#{sid}" data-filter="{sid}" aria-label="{title}, {len(items)} services · quote by phone"><span class="CatTile__stage" aria-hidden="true"><span class="CatTile__plate"><span class="CatTile__base"></span><span class="CatTile__mid"></span><span class="CatTile__top"><span class="CatTile__glyph"><svg viewBox="0 0 48 48" width="34" height="34" focusable="false"><circle cx="24" cy="24" r="13" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="24" cy="24" r="4" fill="none" stroke="currentColor" stroke-width="3"/><path d="M24 6v6M24 36v6M6 24h6M36 24h6M11 11l4 4M33 33l4 4M37 11l-4 4M15 33l-4 4" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></span></span></span></span><span><span class="CatTile__title">{title}</span><span class="CatTile__meta">{len(items)} services · quote by phone</span></span></a>'
def section(i,g):
    sid,title,im,intro,items=g; alt=" Section--alt" if i%2 else ""
    lis=''.join(f'<li class="MenuItem" data-menu-item><div><h3 class="MenuItem__name">{n}</h3><p class="MenuItem__desc">{d}</p></div><p class="MenuItem__price MenuItem__price--quote">Call for quote</p><p class="MenuItem__src">{s}</p></li>' for n,d,s in items)
    return f'<section class="Section{alt}" id="{sid}" data-section="{sid}" aria-labelledby="{sid}-title"><div class="Wrap"><div class="MenuHead"><img class="MenuHead__thumb" src="assets/img/{im}-480.webp" srcset="assets/img/{im}-480.webp 480w, assets/img/{im}-960.webp 960w" sizes="(min-width:40rem) 6rem, 4.25rem" width="480" height="360" alt="" loading="lazy" decoding="async"><p class="CatTag CatTag--{sid}">{title}</p><p class="SectionCount" data-section-count>{len(items)} services</p><h2 id="{sid}-title">{title}</h2><p class="Text Text--muted">{intro}</p></div><ul class="MenuList">{lis}</ul><p class="Note">No price is published for this work; ask for a quote at {PHONE}. No price list is published online.</p></div></section>'
total=sum(len(g[4]) for g in GROUPS)
chips='<button class="FilterChip" type="button" data-filter="all" aria-pressed="true">All</button>'+''.join(f'<button class="FilterChip" type="button" data-filter="{g[0]}" aria-pressed="false">{g[1]}</button>' for g in GROUPS)
main=compact("JJ Auto Solutions services in Fort Mill, SC",
 "Seven service groups: diagnostics, brakes, engine and transmission, body and paint, air conditioning, trailers and welding, maintenance. No price list is published online, so every line says what the job is and that a quote comes by phone. Filter by group or search for a job.",
 f'<a class="Button Button--primary" href="tel:{TEL}">Call {PHONE}</a><a class="Button Button--secondary" href="{MAP}" target="_blank" rel="noopener">Get directions {ARROW}</a>',icon_stage())+ribbon()+f'''
<section class="Section Section--alt" aria-labelledby="services-nav-title"><div class="Wrap"><h2 id="services-nav-title">Service groups</h2><p class="Text Text--lead Section__intro">Seven groups and {total} services from public listings and reviews. Pick a tile or use the filters below to narrow the list.</p><div class="CatTiles">{''.join(tile(g) for g in GROUPS)}</div></div></section>
<section class="Section" aria-labelledby="filter-title"><div class="Wrap"><div class="SectionHead" data-chapter="02"><p class="SectionIndex">02 / Find a service</p><h2 id="filter-title">Search or filter the list</h2></div>
<div class="MenuToolbar" data-menu-toolbar><div class="MenuSearch"><label for="menu-search">Search services</label><input id="menu-search" type="search" name="menu-search" placeholder="Try brakes, alternator, trailer, AC" autocomplete="off"></div><div class="FilterChips" role="group" aria-label="Filter by service group">{chips}</div><p class="MenuCount" data-menu-count aria-live="polite">Showing {total} of {total} services</p></div>
<div class="EmptyState" data-menu-empty hidden><p>No service matches that search. Clear the search or pick another group.</p><button class="Button Button--secondary" type="button" data-menu-clear>Clear filters</button></div>
<p class="Note">Service names come from the Google Maps listing, the Nextdoor story and recommendations, and customer reviews, checked 18 December 2026. Prices are not published for any of them; ask for a quote at <a class="Link" href="tel:{TEL}">{PHONE}</a>.</p>
<p class="Note">Not verified here: exact prices, parts brands, warranty terms, how long a job takes, and whether every service is offered on every vehicle. Call <a class="Link" href="tel:{TEL}">{PHONE}</a> to confirm.</p></div></section>
<div id="menu-list">{''.join(section(i,g) for i,g in enumerate(GROUPS))}</div>
<div class="Wrap" style="padding-block-end: var(--space-7)"><p><a class="Button Button--secondary" href="#top">Back to top</a></p></div>
<section class="Section" id="confirm" aria-labelledby="confirm-title"><div class="Wrap"><div class="SectionHead" data-chapter="03"><p class="SectionIndex">03 / Open items</p><h2 id="confirm-title">What is confirmed and what is not</h2><p class="Text Text--lead Section__intro">Checked on 18 December 2026 across the Google Maps listing, Nextdoor and business directories. Items marked to confirm were not published by the shop.</p></div>
<div class="TableWrap"><table class="Table"><caption>Listing facts and open items</caption><thead><tr><th scope="col">Item</th><th scope="col">Status on 18 December 2026</th></tr></thead><tbody>
<tr><th scope="row">Address</th><td>2950 Old Nation Rd, Fort Mill, SC 29715 (Google Maps, Nextdoor)</td></tr>
<tr><th scope="row">Rating</th><td>4.9 from 44 Google reviews</td></tr>
<tr><th scope="row">Hours</th><td>Mon–Thu 9 AM–8 PM; Fri–Sat 9 AM–8:30 PM; closed Sunday (Google Maps). Nextdoor lists Mon–Tue 9:30 AM–8:30 PM and Wed–Sat 9 AM–8:30 PM: to confirm with the owner</td></tr>
<tr><th scope="row">Phone and email</th><td>{PHONE} and {EMAIL} from Nextdoor and directories; Google&#x27;s listing shows no phone: to confirm with the owner</td></tr>
<tr><th scope="row">Prices</th><td>Not published online: to confirm with the owner</td></tr>
<tr><th scope="row">Owner&#x27;s name</th><td>Reviews name Juan (one writes Juan Perez, one writes John); no listing confirms it: to confirm with the owner</td></tr>
<tr><th scope="row">Payment</th><td>Credit cards, debit cards and NFC mobile payments (Google Maps)</td></tr>
<tr><th scope="row">Accessibility</th><td>Wheelchair accessible entrance and parking lot (Google Maps)</td></tr>
<tr><th scope="row">Holiday hours</th><td>Google notes hours might differ around Christmas Eve: call ahead</td></tr>
<tr><th scope="row">Warranty, loaners, towing</th><td>Not published: to confirm with the owner</td></tr></tbody></table></div></div></section>
<section class="Section Section--alt" id="faq" aria-labelledby="faq-title"><div class="Wrap"><div class="SectionHead" data-chapter="04"><p class="SectionIndex">04 / Questions</p><h2 id="faq-title">Questions about service and quotes</h2></div><div class="Accordion">
<details><summary>Do I need an appointment?</summary><p class="Accordion__answer">No appointment rule is published. Google reviews describe a customer pulling in unannounced and an alternator replacement the same day. Call {PHONE} first to check a time.</p></details>
<details><summary>What does a repair cost?</summary><p class="Accordion__answer">No price list is published online. Ask for a quote by phone before work starts. Reviewers describe prices explained item by item and fair pricing.</p></details>
<details><summary>Does the shop work on trailers and weld?</summary><p class="Accordion__answer">Yes, by its own listing and reviews: Google lists it as a trailer repair shop, and a 2026 review covers leaf springs, diamond plate and welding on a metal frame.</p></details>
<details><summary>Does the shop do body repair and painting?</summary><p class="Accordion__answer">Yes. The Nextdoor story lists accident and total body repair, auto painting and refinishing, and Google review topics include auto body repair.</p></details>
<details><summary>Is the shop open on Sunday?</summary><p class="Accordion__answer">No. Google Maps lists Sunday as closed, with Monday to Saturday open.</p></details>
<details><summary>Where is the shop?</summary><p class="Accordion__answer">2950 Old Nation Rd, Fort Mill, SC 29715, near the Indian Land area. The Google Maps listing has directions and notes a wheelchair accessible entrance and parking lot.</p></details></div></div></section>
{closing()}'''
ld=[{"@type":"WebPage","@id":BASE+"services.html#webpage","url":BASE+"services.html","name":"JJ Auto Solutions services in Fort Mill, SC","isPartOf":{"@id":BASE+"#website"},"about":{"id":BASE+"#shop"},"inLanguage":"en"},
{"@type":"FAQPage","@id":BASE+"services.html#faq","mainEntity":[
 {"@type":"Question","name":"Do I need an appointment?","acceptedAnswer":{"@type":"Answer","text":"No appointment rule is published. Google reviews describe a customer pulling in unannounced and an alternator replacement the same day. Call (910) 299-2873 first to check a time."}},
 {"@type":"Question","name":"What does a repair cost?","acceptedAnswer":{"@type":"Answer","text":"No price list is published online. Ask for a quote by phone before work starts."}},
 {"@type":"Question","name":"Does the shop work on trailers and weld?","acceptedAnswer":{"@type":"Answer","text":"Yes. Google lists it as a trailer repair shop, and a 2026 review covers leaf springs, diamond plate and welding on a metal frame."}},
 {"@type":"Question","name":"Does the shop do body repair and painting?","acceptedAnswer":{"@type":"Answer","text":"Yes. The Nextdoor story lists accident and total body repair, auto painting and refinishing."}},
 {"@type":"Question","name":"Is the shop open on Sunday?","acceptedAnswer":{"@type":"Answer","text":"No. Google Maps lists Sunday as closed, with Monday to Saturday open."}}]}]
(ROOT/"services.html").write_text(page("services.html","JJ Auto Solutions services in Fort Mill, SC","Seven service groups at JJ Auto Solutions, 2950 Old Nation Rd, Fort Mill, SC: diagnostics, brakes, engine and transmission, body and paint, AC, trailers and welding, maintenance. Quotes by phone.","PageMenu PageServices",main,ld),encoding="utf-8")
print("services ok", total)

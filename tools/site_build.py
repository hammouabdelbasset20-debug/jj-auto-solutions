# -*- coding: utf-8 -*-
"""Build the six JJ Auto Solutions pages + sitemap/robots."""
import json, pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
BASE="https://hammouabdelbasset20-debug.github.io/jj-auto-solutions/"
NAME="JJ Auto Solutions"; PHONE="(910) 299-2873"; TEL="+19102992873"
EMAIL="jjautosolutions2020@gmail.com"; ADDR="2950 Old Nation Rd, Fort Mill, SC 29715"
MAP="https://www.google.com/maps/place/?q=place_id:ChIJezNUeteDVogRH8jE8b6sThQ"
ARROW='<svg class="Button__arrow" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
IP='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M21 16.6v2.8a1.7 1.7 0 0 1-1.85 1.7A17.6 17.6 0 0 1 3.9 4.85 1.7 1.7 0 0 1 5.6 3h2.8a1.7 1.7 0 0 1 1.7 1.45c.11.9.33 1.78.66 2.62a1.7 1.7 0 0 1-.38 1.8L9.1 10.2a14 14 0 0 0 4.7 4.7l1.33-1.28a1.7 1.7 0 0 1 1.8-.38c.84.33 1.72.55 2.62.66A1.7 1.7 0 0 1 21 16.6z"></path></svg>'
IPIN='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 21s-6.5-5.6-6.5-10.3a6.5 6.5 0 0 1 13 0C18.5 15.4 12 21 12 21z"></path><circle cx="12" cy="10.6" r="2.3"></circle></svg>'
PAGES=[("index.html","Home"),("services.html","Services"),("repairs.html","Repairs"),("gallery.html","Gallery"),("about.html","About"),("contact.html","Contact")]
HOURSNOTE="Mon–Thu 9 AM–8 PM, Fri–Sat 9 AM–8:30 PM. Closed Sunday."
def ribbon():
    it=[("blue","Diagnostics"),("orange","Brakes"),("berry","Engine"),("purple","Body &amp; paint"),("sky","AC &amp; cooling"),("green","Trailers &amp; welding"),("gold","Maintenance")]
    s=''.join(f'<i class="Ribbon__chip Rb--{c}">{n}</i>' for c,n in it); st=f'<span class="Ribbon__set">{s}</span>'
    return f'<div class="Ribbon" aria-hidden="true"><div class="Ribbon__row Ribbon__row--a"><div class="Ribbon__track">{st}{st}</div></div><div class="Ribbon__row Ribbon__row--b"><div class="Ribbon__track">{st}{st}</div></div></div>'
def ticker():
    t="DIAGNOSTICS · BRAKES · ENGINE &amp; TRANSMISSION · BODY &amp; PAINT · AC &amp; COOLING · TRAILERS &amp; WELDING · MAINTENANCE · 2950 OLD NATION RD · FORT MILL SC · "
    return f'<div class="Ticker" aria-hidden="true"><div class="Ticker__track"><span>{t}</span><span>{t}</span></div></div>'
def gear3d(): return '<span class="Gear3D" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></span>'
def sparks(): return '<span class="Spark Spark--1" aria-hidden="true"></span><span class="Spark Spark--2 Spark--b" aria-hidden="true"></span><span class="Spark Spark--3 Spark--c" aria-hidden="true"></span>'
def seal():
    return ('<div class="Seal" aria-hidden="true"><svg viewBox="0 0 120 120" focusable="false"><defs><path id="sealArc" d="M60 60m-43 0a43 43 0 1 1 86 0a43 43 0 1 1-86 0"/></defs>'
    '<circle cx="60" cy="60" r="57" fill="#FFFFFF" stroke="#E5A200" stroke-width="1.5"/><circle cx="60" cy="60" r="52" fill="none" stroke="#16191D" stroke-width=".8" stroke-dasharray="1.5 4"/>'
    '<text class="Seal__text"><textPath href="#sealArc" startOffset="0">AUTO REPAIR · FORT MILL SC · </textPath></text><circle cx="60" cy="60" r="22" fill="#C2410C"/>'
    '<path d="M53 48v14a6 6 0 0 1-6 6h-1M61 48v20M70 48v14a6 6 0 0 1-6 6" fill="none" stroke="#FFFDF8" stroke-width="3" stroke-linecap="round"/>'
    '<circle cx="48" cy="45" r="1.4" fill="#FFD166"/><circle cx="69" cy="44" r="1.2" fill="#FFD166"/><circle cx="77" cy="59" r="1.3" fill="#FFD166"/><circle cx="48" cy="69" r="1.2" fill="#8EC1E8"/><circle cx="68" cy="74" r="1.1" fill="#8EC1E8"/></svg></div>')
def hero_stage():
    return '<div class="HeroStage" aria-hidden="true"><span class="HeroStage__ring HeroStage__ring--a"><i></i></span><span class="HeroStage__ring HeroStage__ring--b"><i></i></span>'+gear3d()+'</div>'
def gear_scene():
    return ('<div class="GearScene" role="img" aria-label="A 3D golden gear turning inside two orbit rings"><div class="GearScene__rig" aria-hidden="true">'
    '<span class="GearScene__ring GearScene__ring--a"><i></i></span><span class="GearScene__ring GearScene__ring--b"><i></i></span>'+gear3d()+'</div></div>')
def icon_stage():
    return ('<div class="IconStage" role="img" aria-label="Three tilted tiles: a wrench, a diagnostic scan tool and an oil drop"><div class="IconPlates" aria-hidden="true">'
    '<div class="IconPlate IconPlate--wrench"><span class="IconPlate__base"></span><span class="IconPlate__mid"></span><span class="IconPlate__top"><svg viewBox="0 0 64 64" width="46" height="46" focusable="false"><path d="M40 10a13 13 0 0 0-11 19L11 47a5 5 0 0 0 7 7l18-18a13 13 0 0 0 18-16l-8 8-7-2-2-7 8-8a13 13 0 0 0-5-1z" fill="none" stroke="#235FA8" stroke-width="4" stroke-linejoin="round"/></svg></span></div>'
    '<div class="IconPlate IconPlate--scan"><span class="IconPlate__base"></span><span class="IconPlate__mid"></span><span class="IconPlate__top"><svg viewBox="0 0 64 64" width="46" height="46" focusable="false"><rect x="10" y="16" width="44" height="32" rx="6" fill="none" stroke="#16191D" stroke-width="4"/><path d="M18 34h6l4-9 6 18 4-9h8" fill="none" stroke="#C2410C" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg></span></div>'
    '<div class="IconPlate IconPlate--drop"><span class="IconPlate__base"></span><span class="IconPlate__mid"></span><span class="IconPlate__top"><svg viewBox="0 0 64 64" width="46" height="46" focusable="false"><path d="M32 10c8 11 14 18 14 26a14 14 0 0 1-28 0c0-8 6-15 14-26z" fill="none" stroke="#237A43" stroke-width="4" stroke-linejoin="round"/><path d="M26 38a6 6 0 0 0 6 6" fill="none" stroke="#237A43" stroke-width="3" stroke-linecap="round"/></svg></span></div></div></div>')
def header(cur):
    ls=''.join(f'<a class="SiteNav__link" href="{f}"'+(' aria-current="page"' if f==cur else '')+f'>{l}</a>' for f,l in PAGES)
    return f'''<a class="SkipLink" href="#main">Skip to content</a>
<header class="SiteHeader"><div class="Wrap SiteHeader__inner">
<a class="Brand" href="index.html" aria-label="JJ Auto Solutions, home"><img class="Brand__logo" src="assets/logo.svg" width="46" height="46" alt=""><span class="Wordmark" aria-hidden="true"><span class="Wordmark__y">JJ</span><span class="Wordmark__rest">Auto</span><span class="Wordmark__donut">Solutions</span><img class="Wordmark__dot" src="assets/logo-mark.svg" width="12" height="12" alt=""></span></a>
<nav class="SiteNav" id="site-nav" aria-label="Pages">{ls}<a class="Button Button--primary SiteNav__cta" href="tel:{TEL}">Call {PHONE}</a></nav>
<a class="Button Button--primary SiteHeader__cta" href="tel:{TEL}">Call {PHONE}</a>
<button class="NavToggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span class="NavToggle__bar" aria-hidden="true"></span></button>
</div></header>'''
def footer():
    nav=''.join(f'<a class="Link" href="{f}">{l}</a>' for f,l in PAGES)+f'<a class="Link" href="{MAP}" target="_blank" rel="noopener">Google Maps listing</a>'
    return f'''<footer class="SiteFooter"><div class="Wrap SiteFooter__grid">
<div class="SiteFooter__brand Stack" style="--stack-gap: var(--space-2)"><img class="SiteFooter__logo" src="assets/logo.svg" width="40" height="40" alt=""><p class="Wordmark Wordmark--footer" aria-hidden="true"><span class="Wordmark__y">JJ</span><span class="Wordmark__rest">Auto</span><span class="Wordmark__donut">Solutions</span><img class="Wordmark__dot" src="assets/logo-mark.svg" width="15" height="15" alt=""></p><p class="Text Text--small Text--muted">2950 Old Nation Rd<br>Fort Mill, SC 29715</p><p class="Text Text--small"><a class="Link" href="tel:{TEL}">{PHONE}</a></p></div>
<nav class="SiteFooter__nav" aria-label="Footer">{nav}</nav>
<div class="SiteFooter__notes"><p class="SiteFooter__note">Facts on this site come from the Google Maps listing, Nextdoor, directory listings and customer reviews, checked 18 December 2026. Prices, the owner&#x27;s name and holiday hours are to confirm with the owner.</p><p class="SiteFooter__note SiteFooter__note--stock">Photos are stock illustrations, not the shop&#x27;s own; the owner&#x27;s photos will replace them. Stock photos: Pexels (Pexels License).</p></div>
</div></footer>
<nav class="MobileBar" aria-label="Call or get directions"><a class="MobileBar__btn MobileBar__btn--call" href="tel:{TEL}">{IP}Call</a><a class="MobileBar__btn MobileBar__btn--dir" href="{MAP}" target="_blank" rel="noopener">{IPIN}Directions</a></nav>'''
def closing():
    return f'''<section class="Closing" aria-labelledby="closing-title"><div class="Orbit" aria-hidden="true"><span class="Orbit__ring Orbit__ring--a"><i></i></span><span class="Orbit__ring Orbit__ring--b"><i></i></span><span class="Orbit__ring Orbit__ring--c"><i></i></span><span class="Orbit__core"></span></div>
<div class="Wrap"><h2 id="closing-title">Call the shop at {PHONE}</h2><p class="Text Text--lead">JJ Auto Solutions is at 2950 Old Nation Rd, Fort Mill, SC 29715. Open Monday to Saturday; closed Sunday.</p>
<div class="Cluster Closing__actions"><a class="Button Button--onDark" href="tel:{TEL}">Call now</a><a class="Button Button--ghostDark" href="{MAP}" target="_blank" rel="noopener">Get directions {ARROW}</a></div></div></section>'''
def compact(title,lead,actions,visual="",bad=True):
    ob='<p class="OpenBadge" data-open-badge>Mon–Thu 9 AM–8 PM, Fri–Sat 9 AM–8:30 PM</p>' if bad else ''
    vis=f'<div class="Hero__visual">{visual}</div>' if visual else ''
    return f'''<section class="Hero Hero--compact" aria-labelledby="page-title"><div class="Wrap"><div class="Hero__grid"><div class="Hero__text">
<h1 id="page-title">{title}</h1><p class="Text Text--lead Hero__lead">{lead}</p><div class="Hero__actions">{actions}</div>
<p class="Text Text--small Text--muted Hero__meta" data-open-status>{HOURSNOTE}</p>{ob}</div>{vis}</div></div></section>'''
def hours_table():
    rows=[("1","Monday","9 AM to 8 PM"),("2","Tuesday","9 AM to 8 PM"),("3","Wednesday","9 AM to 8 PM"),("4","Thursday","9 AM to 8 PM"),("5","Friday","9 AM to 8:30 PM"),("6","Saturday","9 AM to 8:30 PM"),("0","Sunday","Closed")]
    return '<table class="Table Table--hours"><caption>Hours from the Google Maps listing, checked 18 December 2026</caption><tbody>'+''.join(f'<tr data-day="{d}"><th scope="row">{n}</th><td>{t}</td></tr>' for d,n,t in rows)+'</tbody></table>'
biz={"@type":"AutoRepair","@id":BASE+"#shop","name":NAME,"url":BASE,"image":BASE+"og.jpg","logo":BASE+"assets/logo.svg",
"description":"Car repair and maintenance shop on Old Nation Road in Fort Mill, South Carolina, offering diagnostics, brakes, engine and transmission repair, body and paint, air conditioning, trailer repair and welding.",
"telephone":"+1 910-299-2873","email":EMAIL,"address":{"@type":"PostalAddress","streetAddress":"2950 Old Nation Rd","addressLocality":"Fort Mill","addressRegion":"SC","postalCode":"29715","addressCountry":"US"},
"geo":{"@type":"GeoCoordinates","latitude":35.0721702,"longitude":-80.934251},"hasMap":MAP,"areaServed":[{"@type":"City","name":"Fort Mill"},{"@type":"City","name":"Indian Land"}],
"aggregateRating":{"@type":"AggregateRating","ratingValue":"4.9","reviewCount":"44"},
"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday"],"opens":"09:00","closes":"20:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Friday","Saturday"],"opens":"09:00","closes":"20:30"}],
"paymentAccepted":"Credit card, debit card, NFC mobile payments","currenciesAccepted":"USD",
"amenityFeature":[{"@type":"LocationFeatureSpecification","name":"Wheelchair accessible entrance","value":True},{"@type":"LocationFeatureSpecification","name":"Wheelchair accessible parking lot","value":True}]}
site={"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":NAME,"inLanguage":"en"}
def page(fn,title,desc,cls,main,graph,extra=""):
    canon=BASE+("" if fn=="index.html" else fn)
    ld=json.dumps({"@context":"https://schema.org","@graph":[site,biz]+graph},ensure_ascii=False,separators=(",",":"))
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}"><meta name="theme-color" content="#F6F5F1">
<meta property="og:locale" content="en_US"><meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{NAME}, auto repair in Fort Mill, SC">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{BASE}og.jpg">
<link rel="icon" href="assets/logo-mark.svg" type="image/svg+xml"><link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="assets/favicon-16.png" sizes="16x16" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
{extra}<link rel="stylesheet" href="assets/site.css?v=1"><link rel="stylesheet" href="assets/3d.css?v=1"><link rel="stylesheet" href="assets/theme.css?v=1"><link rel="stylesheet" href="assets/vivid.css?v=1"><link rel="stylesheet" href="assets/auto.css?v=1"><script src="assets/site.js?v=1" defer></script>
<script type="application/ld+json">{ld}</script></head>
<body id="top" class="{cls}">{header(fn)}<main id="main">{main}</main>{footer()}</body></html>'''
def img(name,alt="",w=480,h=360,sizes="(min-width:64rem) 38vw, (min-width:40rem) 48vw, 96vw",src=True,maxw=960,eager=False):
    st=f' srcset="assets/img/{name}-480.webp 480w, assets/img/{name}-960.webp 960w"' if src and maxw>=960 else ''
    return f'<img src="assets/img/{name}-480.webp"{st} sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" loading="{"eager" if eager else "lazy"}" decoding="async">'
CASES=[("glazed","engine",4,3,"Engine &amp; transmission","Tune-ups, engine and transmission repair and engine replacement, named on the Nextdoor listing and in neighbor recommendations.","Quote by phone","8 services","services.html#engine","01"),
("special","welding",4,5,"Trailers &amp; welding","Trailer repair, leaf springs, diamond plate and welding, including a trailer and a metal frame repaired in 2026 reviews.","Quote by phone","5 services","services.html#welding","02"),
("filled","brakes",4,5,"Brakes &amp; suspension","Brake pads and rotors, a power steering hose and noise checks, from Google reviews and Nextdoor recommendations.","Quote by phone","5 services","services.html#brakes","03"),
("drinks","polish",4,3,"Body, paint &amp; collision","Accident and total body repair, painting and refinishing, side mirrors and running boards.","Quote by phone","6 services","services.html#body","04"),
("boxes","scanner",4,5,"Diagnostics &amp; AC","Diagnostic work, an alternator replaced the same day, AC repair and freon checks.","Quote by phone","6 services","services.html#diagnostics","05")]
def case_card(c):
    cls,im,w,h,t,d,pr,ct,href,num=c
    return f'<article class="CaseCard CaseCard--{cls}"><a class="CaseCard__media" href="{href}" aria-hidden="true" tabindex="-1">{img(im,"",480,480*h//w)}</a><div class="CaseCard__body"><p class="CaseCard__num">{num}</p><h3><a href="{href}">{t}</a></h3><p>{d}</p><p class="CaseCard__price">{pr} <span>· {ct}</span></p><a class="CaseCard__link" href="{href}">Open section {ARROW}</a></div></article>'
index_main=f'''<section class="Hero Hero--home" aria-labelledby="hero-title">
<div class="Hero__art"><img class="Hero__img" src="assets/img/hero-960.webp" srcset="assets/img/hero-480.webp 480w, assets/img/hero-960.webp 960w, assets/img/hero-1440.webp 1440w" sizes="(min-width:64rem) 30rem, 64vw" width="960" height="960" alt="Stock photo of cars inside an independent repair garage with blue two-post lifts" fetchpriority="high" decoding="async">{hero_stage()}{seal()}{sparks()}</div>
<div class="Wrap Hero__inner"><div class="Hero__top"><p class="Hero__stamp"><span>4.9</span> from 44 Google reviews</p><p class="OpenBadge" data-open-badge>Mon–Thu 9 AM–8 PM, Fri–Sat 9 AM–8:30 PM</p></div>
<div class="Hero__content"><h1 id="hero-title" class="Hero__title"><span class="Hero__brand">JJ Auto Solutions</span><span class="Hero__line">Auto repair in Fort Mill, SC</span></h1>
<p class="Text Text--lead Hero__lead">Car repair, body work, welding and trailer service on Old Nation Road in Fort Mill, South Carolina. Open Monday to Saturday. Rated 4.9 from 44 Google reviews.</p>
<div class="Hero__actions"><a class="Button Button--gold" href="services.html">See the services {ARROW}</a><a class="Button Button--ghostLight" href="tel:{TEL}">Call {PHONE}</a></div>
<p class="Text Text--small Hero__meta" data-open-status>{HOURSNOTE}</p></div></div></section>
<section class="TrustBar" aria-label="JJ Auto Solutions at a glance"><ul class="Wrap TrustBar__list">
<li class="TrustBar__item"><span class="TrustBar__value">4.9/5</span><span class="TrustBar__label">44 Google reviews</span></li>
<li class="TrustBar__item"><span class="TrustBar__value">2024</span><span class="TrustBar__label">Nextdoor Neighborhood Favorite</span></li>
<li class="TrustBar__item"><span class="TrustBar__value">6</span><span class="TrustBar__label">days a week, Monday to Saturday</span></li>
<li class="TrustBar__item"><span class="TrustBar__value">2950</span><span class="TrustBar__label">Old Nation Rd, Fort Mill SC</span></li></ul></section>
{ribbon()}
<section class="Section" id="services" aria-labelledby="services-title"><div class="Wrap"><div class="SectionHead" data-chapter="01"><p class="SectionIndex">01 / The shop</p><h2 id="services-title">What JJ Auto Solutions fixes</h2><p class="Text Text--lead Section__intro">Seven service groups taken from the Google Maps listing, the Nextdoor story and what customers describe in reviews. No price list is published; ask for a quote by phone.</p></div>
<div class="CaseGrid">{''.join(case_card(c) for c in CASES)}</div>
<div class="CaseMore"><h3 class="CaseMore__title">More from the shop</h3><ul class="MiniList">
<li><a href="services.html#ac"><span class="MiniList__num">05</span><span class="MiniList__name">AC &amp; cooling</span><span class="MiniList__price">Quote</span><span class="MiniList__desc">Air conditioning repair, AC compressor work, freon checks and hydraulic repair.</span></a></li>
<li><a href="services.html#maintenance"><span class="MiniList__num">07</span><span class="MiniList__name">Maintenance &amp; oil</span><span class="MiniList__price">Quote</span><span class="MiniList__desc">Oil changes and routine car and truck service.</span></a></li>
<li><a href="repairs.html"><span class="MiniList__num">★</span><span class="MiniList__name">What reviewers had fixed</span><span class="MiniList__price">Repairs</span><span class="MiniList__desc">An alternator, rotors, a side-view mirror, running boards, trailer leaf springs and welding.</span></a></li></ul></div>
<div class="Cluster Section__actions"><a class="Button Button--primary" href="services.html">See all 7 service groups {ARROW}</a><a class="Button Button--secondary" href="gallery.html">Photo gallery</a></div></div></section>
<section class="Section Section--alt" id="how" aria-labelledby="how-title"><div class="Wrap"><div class="SectionHead" data-chapter="02"><p class="SectionIndex">02 / How it works</p><h2 id="how-title">Call, bring it in, get a quote</h2><p class="Text Text--lead Section__intro">There is no online booking and no published price list. Call the shop, describe the job and ask for a quote before work starts.</p></div>
<div class="OrderIntro"><p class="Note">Hours, services and payment notes come from the Google Maps listing and Nextdoor, checked 18 December 2026. Quotes are by phone; no price list was found online.</p></div>
<ul class="Grid OrderGrid">
<li class="InfoTile OrderTile"><div class="InfoTile__float"><span class="InfoTile__slab" aria-hidden="true"></span><div class="InfoTile__face"><span class="InfoTile__icon" aria-hidden="true">{IP}</span><h3 class="OrderTile__title">Call the shop</h3><p class="OrderTile__text">Call <a class="Link" href="tel:{TEL}">{PHONE}</a> or write to <a class="Link" href="mailto:{EMAIL}">{EMAIL}</a>.</p><p class="OrderTile__meta">The phone number and email come from Nextdoor and business directories; Google&#x27;s listing shows no phone yet.</p></div></div></li>
<li class="InfoTile OrderTile"><div class="InfoTile__float"><span class="InfoTile__slab" aria-hidden="true"></span><div class="InfoTile__face"><span class="InfoTile__icon" aria-hidden="true">{IPIN}</span><h3 class="OrderTile__title">Bring it in</h3><p class="OrderTile__text">Pull in at 2950 Old Nation Rd, Fort Mill, SC 29715, Monday to Saturday. Reviews describe same-day help and next-day parts.</p><p class="OrderTile__meta">Call ahead for a time and to confirm holiday hours.</p></div></div></li>
<li class="InfoTile OrderTile"><div class="InfoTile__float"><span class="InfoTile__slab" aria-hidden="true"></span><div class="InfoTile__face"><span class="InfoTile__icon" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false"><path d="M4 7h16v10H4zM8 21h8M12 17v4M7 11h4M7 13.5h6"/></svg></span><h3 class="OrderTile__title">Ask for a quote</h3><p class="OrderTile__text">No price list is published online. Ask what the job includes and what it costs before work begins.</p><p class="OrderTile__meta">Reviewers describe prices explained item by item and fair pricing.</p></div></div></li></ul></div></section>
<section class="PhotoBand" aria-label="From the Google reviews"><img class="PhotoBand__img" src="assets/img/band-960.webp" srcset="assets/img/band-480.webp 480w, assets/img/band-960.webp 960w" sizes="(min-width:64rem) 24rem, 68vw" width="960" height="960" alt="Stock photo of a classic red car with its hood open in a workshop" loading="lazy" decoding="async"><div class="PhotoBand__shade" aria-hidden="true"></div>
<div class="Wrap PhotoBand__inner"><blockquote class="PhotoBand__quote">“He got my car in and out way quicker than I expected, kept me updated the whole time ... and the pricing was beyond fair.”</blockquote><p class="PhotoBand__by">Google review, May 2026</p><a class="Button Button--onDark" href="repairs.html">What reviewers had fixed {ARROW}</a></div></section>
<section class="Section Section--dark" aria-labelledby="facts-title"><div class="Wrap"><div class="SectionHead" data-chapter="03"><p class="SectionIndex">03 / The shop</p><h2 id="facts-title">JJ Auto Solutions at a glance</h2><p class="Text Text--lead Section__intro">Rating, hours and address from the Google Maps listing, checked 18 December 2026. Phone and email from Nextdoor and business directories.</p></div>
<ul class="InfoTiles">
<li class="InfoTile InfoTile--rating"><div class="InfoTile__float"><span class="InfoTile__slab" aria-hidden="true"></span><div class="InfoTile__face"><span class="InfoTile__icon" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false"><path d="M12 3.6l2.6 5.3 5.8.9-4.2 4.1 1 5.8-5.2-2.8-5.2 2.8 1-5.8-4.2-4.1 5.8-.9z"/></svg></span><p class="InfoTile__value">4.9</p><p class="InfoTile__label">out of 5 from 44 Google reviews</p><p class="InfoTile__link">Nextdoor Neighborhood Favorite 2024</p></div></div></li>
<li class="InfoTile"><div class="InfoTile__float"><span class="InfoTile__slab" aria-hidden="true"></span><div class="InfoTile__face"><span class="InfoTile__icon" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg></span><p class="InfoTile__value"><span>9 AM–8 PM</span></p><p class="InfoTile__label">Monday to Thursday. Friday and Saturday 9 AM–8:30 PM. Closed Sunday.</p><a class="InfoTile__link" href="contact.html">See the full hours</a></div></div></li>
<li class="InfoTile"><div class="InfoTile__float"><span class="InfoTile__slab" aria-hidden="true"></span><div class="InfoTile__face"><span class="InfoTile__icon" aria-hidden="true">{IPIN}</span><p class="InfoTile__value"><span>2950 Old Nation Rd</span></p><p class="InfoTile__label">Fort Mill, SC 29715</p><a class="InfoTile__link" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a></div></div></li></ul></div></section>
<section class="Section" aria-labelledby="reviews-title"><div class="Wrap"><div class="SectionHead" data-chapter="04"><p class="SectionIndex">04 / Reviews</p><h2 id="reviews-title">What customers mention in Google reviews</h2><p class="Text Text--lead Section__intro">Short quotes from the shop&#x27;s Google Maps reviews, alongside the words reviewers use most.</p></div>
<div class="RatingMeter"><p class="Label">Rating on Google Maps, checked 18 December 2026</p><p class="RatingMeter__value"><span class="RatingMeter__score">4.9</span> out of 5 from 44 reviews</p><div class="Meter" role="img" aria-label="Rated 4.9 out of 5 from 44 Google reviews"><span class="Meter__fill"></span></div></div>
<div class="Grid" style="margin-block-start: var(--space-6)">
<figure class="Quote"><p class="Quote__stars">5 stars on Google</p><blockquote>“I had a great experience with Juan. I needed an alternator replaced on my 2005 Nissan Altima, and he was able to accommodate me the same day.”</blockquote><figcaption>Google review, December 2026</figcaption></figure>
<figure class="Quote"><p class="Quote__stars">5 stars on Google</p><blockquote>“He replaced the power steering hose and the rotors. His prices were very reasonable and I will definitely be going back.”</blockquote><figcaption>Google review, 2026</figcaption></figure>
<figure class="Quote"><p class="Quote__stars">5 stars on Google</p><blockquote>“BEST mechanic experience I&#x27;ve ever had! Juan was super helpful, experienced and knowledgeable!”</blockquote><figcaption>Google review, 2023</figcaption></figure></div>
<p class="Note">Review topics on Google also include honest mechanic, fair pricing, thorough explanation and reliability. More jobs are on the <a class="Link" href="repairs.html">repairs page</a>.</p></div></section>
<section class="Section Section--alt" aria-labelledby="find-title"><div class="Wrap"><div class="SectionHead" data-chapter="05"><p class="SectionIndex">05 / Visit us</p><h2 id="find-title">Visit us on Old Nation Road</h2></div>
<a class="VisitMap" href="{MAP}" target="_blank" rel="noopener"><span class="VisitMap__icon" aria-hidden="true">{IPIN}</span><span class="VisitMap__body"><span class="VisitMap__label">Map and directions</span><span class="VisitMap__address">2950 Old Nation Rd, Fort Mill, SC 29715</span></span><svg class="VisitMap__arrow" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6"></path></svg></a>
<p class="Text Text--small Text--muted">Wheelchair accessible entrance and parking lot, per the Google Maps listing.</p>
<div class="Grid" style="margin-block-start: var(--space-5)"><div class="Card Stack" style="--stack-gap: var(--space-3)"><h3>Address</h3><p class="Text">2950 Old Nation Rd<br>Fort Mill, SC 29715</p><a class="Link" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a></div>
<div class="Card Stack" style="--stack-gap: var(--space-3)"><h3>Phone</h3><p class="Text"><a class="Link" href="tel:{TEL}">{PHONE}</a></p><p class="Text Text--small Text--muted">Call to confirm today&#x27;s hours and a quote.</p></div>
<div class="Card Stack" style="--stack-gap: var(--space-3)"><h3>Hours</h3><p class="Text">Monday to Saturday<br>9 AM to 8 or 8:30 PM</p><p class="Text Text--small Text--muted">Closed Sunday.</p><a class="Link" href="contact.html">See the full hours</a></div></div></div></section>
{closing()}'''
index_ld=[{"@type":"WebPage","@id":BASE+"#webpage","url":BASE,"name":"JJ Auto Solutions: auto repair in Fort Mill, SC","isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#shop"},"inLanguage":"en"}]
(ROOT/"index.html").write_text(page("index.html","JJ Auto Solutions: auto repair in Fort Mill, SC","JJ Auto Solutions is a car repair and maintenance shop at 2950 Old Nation Rd, Fort Mill, SC 29715. Open Monday to Saturday. Rated 4.9 from 44 Google reviews.","PageHome",index_main,index_ld,'<link rel="preload" as="image" href="assets/img/hero-960.webp" imagesrcset="assets/img/hero-480.webp 480w, assets/img/hero-960.webp 960w, assets/img/hero-1440.webp 1440w" imagesizes="(min-width:64rem) 30rem, 64vw" fetchpriority="high">\n'),encoding="utf-8")
print("index ok")

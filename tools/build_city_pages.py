"""Builds one page per city at /personnel-de-maison/<slug>/index.html.

Run from the repo root:  python3 tools/build_city_pages.py
All city texts below are NEW (written by Claude for local SEO) and should be
reviewed by MG Expert. Facts reused from the site: address, opening hours,
profiles (marocains, subsahariens, philippins), logé / non logé, 12-month
guarantee, 7j/7 support.
"""
import json, os, urllib.parse
from build_service_pages import S, SITE, WA, WA_SVG, chrome, dim, esc

ADDR = {"@type":"PostalAddress","streetAddress":"55 Bd Mohammed Zerktouni, 1er étage, appt 3",
        "addressLocality":"Casablanca","postalCode":"20000","addressCountry":"MA"}

C = [
 dict(slug='casablanca', name='Casablanca', accent='#D13F85', accent50='#FDF1F6',
  hero='bureau.webp', alt="Conseillère MG Expert Service à son bureau de Casablanca",
  badge='Notre bureau',
  desc="Agence de personnel de maison à Casablanca : femme de ménage, nounou, cuisinière, garde-malade, chauffeur. Profils vérifiés, garantie 12 mois.",
  lead="Notre agence est à Casablanca, boulevard Mohammed Zerktouni. Passez nous voir ou appelez-nous : nous trouvons la bonne personne pour votre foyer.",
  intro=["Casablanca est notre ville : c'est ici que se trouve notre bureau et que nous rencontrons nos candidates. Entre les longues journées de travail, les trajets et l'école des enfants, beaucoup de familles casablancaises ont besoin d'un soutien fiable à la maison, à temps plein ou quelques heures par semaine.",
         "Parce que nous sommes sur place, vous pouvez venir au bureau, rencontrer la personne sélectionnée avant de vous décider, et nous joindre facilement si un remplacement est nécessaire pendant les 12 mois de garantie."],
  areas=['Maarif','Gauthier','Racine','Anfa','Aïn Diab','Californie','Oasis','CIL','Bourgogne','Palmier','Belvédère','Hay Hassani','Sidi Maârouf','Bouskoura','Dar Bouazza'],
  top=[('femme-de-menage',"Le service le plus demandé à Casablanca : entretien de l'appartement ou de la villa, linge et repassage, à temps plein ou quelques jours par semaine."),
       ('nounou',"Pour les parents qui travaillent : garde des enfants, sorties d'école, devoirs et repas, en toute confiance."),
       ('chauffeur',"Trajets vers l'école, rendez-vous et courses : un chauffeur privé vous fait gagner un temps précieux dans la circulation casablancaise.")],
  faq=[("Peut-on rencontrer l'équipe MG Expert à Casablanca ?","Oui. Notre bureau se trouve au 55 boulevard Mohammed Zerktouni, 1er étage, appartement 3. Nous sommes ouverts du lundi au vendredi de 9h à 17h et le samedi de 10h à 18h."),
       ("Dans quels quartiers de Casablanca intervenez-vous ?","Dans toute la ville et ses environs : Maarif, Gauthier, Anfa, Californie, Aïn Diab, Oasis, Bouskoura, Dar Bouazza et tous les autres quartiers."),
       ("Proposez-vous du personnel logé à Casablanca ?","Oui. Nous proposons du personnel logé ou non logé, à temps plein ou à temps partiel. Précisez-le lors de la consultation gratuite pour que nous sélectionnions les bons profils."),
       ("En combien de temps puis-je avoir une femme de ménage ou une nounou ?","Nous vous présentons des profils adaptés en général sous 24h après la consultation gratuite. Le délai dépend de vos critères : horaires, tâches, langues, logement.")]),

 dict(slug='rabat', name='Rabat', accent='#1F7A55', accent50='#E9F4EE',
  hero='hero-gouvernante.webp', alt="Gouvernante MG Expert Service dans une maison marocaine à Rabat",
  badge='Rabat · Salé · Témara',
  desc="Personnel de maison à Rabat, Salé et Témara : gouvernante, nounou, femme de ménage, cuisinière. Profils vérifiés, garantie 12 mois. Consultation gratuite.",
  lead="Rabat, Salé, Témara, Harhoura : nous trouvons du personnel de maison qualifié et vérifié pour les familles de la capitale.",
  intro=["Rabat est une ville de familles, de fonctionnaires et de diplomates. Beaucoup de foyers y recherchent du personnel discret et organisé : une gouvernante pour tenir une grande maison, une nounou pour les enfants, ou une cuisinière capable de préparer un dîner pour des invités.",
         "Pas besoin de venir à Casablanca : la consultation gratuite se fait par téléphone ou sur WhatsApp. Nous vous présentons des profils adaptés, vous rencontrez la personne avant de vous engager, et notre garantie de 12 mois s'applique comme partout au Maroc."],
  areas=['Agdal','Hay Riad','Souissi','Hassan','Océan','Les Orangers','Aviation','Akkari','Salé','Témara','Harhoura','Skhirat'],
  top=[('gouvernante',"Pour les grandes maisons et les familles qui reçoivent souvent : gestion du foyer, supervision du personnel, organisation des réceptions."),
       ('nounou',"Garde et éveil des enfants pendant vos journées de travail, avec des profils marocains, subsahariens ou philippins."),
       ('cuisiniere',"Cuisine marocaine et internationale, pour les repas de tous les jours comme pour les dîners avec vos invités.")],
  faq=[("Faut-il venir à votre bureau de Casablanca pour recruter à Rabat ?","Non. La consultation gratuite se fait par téléphone ou sur WhatsApp, et nous organisons avec vous la rencontre avec les candidates."),
       ("Intervenez-vous à Salé, Témara et Harhoura ?","Oui. Nous plaçons du personnel de maison à Rabat et dans les villes voisines : Salé, Témara, Harhoura et Skhirat."),
       ("Avez-vous des profils qui parlent anglais ?","Oui. Nous proposons des profils marocains, subsahariens et philippins. Indiquez-nous les langues souhaitées lors de la consultation gratuite, et nous sélectionnons les candidates en conséquence."),
       ("Une gouvernante peut-elle encadrer le reste du personnel ?","Oui. C'est l'un de ses rôles : elle organise le travail de la maison, supervise le personnel et veille au bon déroulement des repas et des réceptions.")]),

 dict(slug='tanger', name='Tanger', accent='#1878B8', accent50='#EAF3FA',
  hero='hero-nounou.webp', alt="Nounou MG Expert Service avec des enfants dans une maison à Tanger",
  badge='Tanger & environs',
  desc="Personnel de maison à Tanger : nounou, femme de ménage, nounou de nuit, cuisinière, garde-malade. Profils vérifiés, garantie 12 mois. Consultation gratuite.",
  lead="Tanger grandit vite, et le besoin de personnel de maison fiable aussi. Nous trouvons la bonne personne pour votre famille, vérifiée et garantie 12 mois.",
  intro=["Avec le port de Tanger Med, la zone franche et les nouveaux quartiers résidentiels, de nombreuses familles s'installent à Tanger, souvent loin de leurs proches. Trouver une nounou ou une femme de ménage de confiance devient alors une priorité, surtout quand les deux parents travaillent.",
         "Nous recrutons pour les familles tangéroises comme pour celles qui viennent d'arriver, marocaines ou étrangères. La consultation gratuite se fait par téléphone ou sur WhatsApp, et nos profils marocains, subsahariens et philippins permettent de répondre à des besoins variés, y compris en langues."],
  areas=['Centre-ville','Malabata','Marshan','Iberia','Californie','Boubana','Mesnana','Val Fleuri','Ghandouri','Achakar','Cap Spartel'],
  top=[('nounou',"Pour les parents qui travaillent ou les familles qui viennent de s'installer : garde, sorties d'école et activités, en toute confiance."),
       ('femme-de-menage',"Entretien régulier de l'appartement ou de la villa, linge et repassage, pour une maison impeccable sans y passer vos week-ends."),
       ('nounou-bonne',"Une nounou de nuit pour les premiers mois avec un nouveau-né : biberons, veille du sommeil et sécurité de vos enfants.")],
  faq=[("Pouvez-vous trouver du personnel si nous venons de nous installer à Tanger ?","Oui. Dès votre arrivée, décrivez-nous vos besoins lors de la consultation gratuite : nous vous présentons des profils adaptés à votre famille et à votre logement."),
       ("Dans quels quartiers de Tanger intervenez-vous ?","Dans toute la ville et ses environs : centre-ville, Malabata, Marshan, Iberia, Californie, Boubana, Mesnana, Achakar et ailleurs."),
       ("Quels profils proposez-vous à Tanger ?","Des profils marocains, subsahariens et philippins, à temps plein, à temps partiel, logés ou non logés, selon vos besoins."),
       ("Que se passe-t-il si la personne ne nous convient pas ?","Vous bénéficiez d'une période d'intégration et d'une garantie de 12 mois. Si le profil ne correspond pas à vos attentes, nous vous proposons un remplacement.")]),

 dict(slug='agadir', name='Agadir', accent='#A8560F', accent50='#FBF0E6',
  hero='hero-gardemalade.webp', alt="Garde-malade MG Expert Service accompagnant une dame âgée à Agadir",
  badge='Agadir & Souss',
  desc="Personnel de maison à Agadir : garde-malade, femme de ménage, cuisinière, nounou. Profils vérifiés, garantie 12 mois. Consultation gratuite.",
  lead="Villas, résidences et familles d'Agadir : nous trouvons votre personnel de maison qualifié et vérifié, du ménage à l'aide aux personnes âgées.",
  intro=["Agadir attire des familles, mais aussi de nombreux retraités, marocains et européens, qui choisissent la ville pour son climat. Beaucoup ont besoin d'une aide à domicile : une garde-malade pour un parent âgé, une cuisinière, ou une femme de ménage pour entretenir une villa.",
         "Que vous viviez à Agadir depuis toujours ou que vous vous y installiez pour votre retraite, nous plaçons du personnel sur le long terme : à temps plein, à temps partiel ou logé. Comme partout au Maroc, chaque profil est vérifié, vous rencontrez la personne avant de vous engager, et la garantie de 12 mois s'applique."],
  areas=['Founty','Talborjt','Cité Suisse','Hay Mohammadi','Dakhla','Charaf','Sonaba','Tilila','Inezgane','Aourir','Tamraght','Taghazout'],
  top=[('garde-malade',"Pour un parent âgé ou un proche en convalescence : aide au quotidien, présence et sécurité, de jour comme de nuit."),
       ('femme-de-menage',"Entretien régulier des villas et des appartements, linge et repassage, à temps plein ou quelques jours par semaine."),
       ('cuisiniere',"Les repas de la maison au quotidien : cuisine marocaine ou internationale, menus adaptés à vos goûts et à votre régime.")],
  faq=[("Proposez-vous une garde-malade pour une personne âgée à Agadir ?","Oui. Nos gardes-malades accompagnent les personnes âgées, en convalescence ou à mobilité réduite, de jour comme de nuit, selon vos besoins."),
       ("Proposez-vous des remplacements de courte durée ?","Non. Nous plaçons du personnel sur le long terme, à temps plein, à temps partiel ou logé. Si la personne ne vous convient pas, la garantie de 12 mois vous permet de la remplacer."),
       ("Dans quels quartiers d'Agadir intervenez-vous ?","À Agadir et dans les environs : Founty, Talborjt, Cité Suisse, Hay Mohammadi, Sonaba, Inezgane, Aourir, Tamraght, Taghazout et ailleurs."),
       ("Le personnel peut-il être logé dans la villa ?","Oui. Nous proposons du personnel logé ou non logé. Précisez-le lors de la consultation gratuite.")]),
]

SVC = {s['slug']: s for s in S}

def page(c, top, foot):
    url = f'{SITE}/personnel-de-maison/{c["slug"]}/'
    title = f'Personnel de maison à {c["name"]} | Agence MG Expert Service'
    wa = f'https://api.whatsapp.com/send?phone={WA}&text=' + urllib.parse.quote(f'Bonjour MG Expert Service, je recherche du personnel de maison à {c["name"]}.')
    hw, hh = dim(c['hero'])
    ld = [
      {"@context":"https://schema.org","@type":"Service","name":f"Personnel de maison à {c['name']}","serviceType":"Agence de personnel de maison",
       "description":c['desc'],"url":url,"image":f"{SITE}/images/{c['hero']}",
       "provider":{"@type":"EmploymentAgency","@id":f"{SITE}/#business","name":"MG Expert Service","url":SITE+'/',"telephone":"+212665378868","address":ADDR},
       "areaServed":{"@type":"City","name":c['name'],"containedInPlace":{"@type":"Country","name":"Maroc"}},
       "hasOfferCatalog":{"@type":"OfferCatalog","name":f"Nos services à {c['name']}","itemListElement":[
          {"@type":"Offer","itemOffered":{"@type":"Service","name":s['name'],"url":f"{SITE}/service/{s['slug']}/"}} for s in S]}},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Accueil","item":SITE+'/'},
        {"@type":"ListItem","position":2,"name":f"Personnel de maison à {c['name']}","item":url}]},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c['faq']]},
    ]
    ldtags = '\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)
    intro = ''.join(f'<p>{esc(p)}</p>' for p in c['intro'])
    areas = ''.join(f'<li>{esc(a)}</li>' for a in c['areas'])
    topc = ''.join(f'<a class="cy-card" href="/service/{k}/"><img width="900" height="900" loading="lazy" src="/images/{SVC[k]["img"]}" alt=""><span class="cy-n">0{n+1}</span><h3>{esc(SVC[k]["name"])} à {esc(c["name"])}</h3><p>{esc(t)}</p><span class="link-arrow">En savoir plus →</span></a>' for n,(k,t) in enumerate(c['top']))
    allsv = ''.join(f'<li><a href="/service/{s["slug"]}/">{esc(s["name"])}</a></li>' for s in S)
    faq_html = ''.join(f'<div class="qcard"><div class="q"><span>{n+1}</span><h3>{esc(q)}</h3></div><p>{esc(a)}</p></div>' for n,(q,a) in enumerate(c['faq']))
    others = ''.join(f'<a href="/personnel-de-maison/{o["slug"]}/" style="--c:{o["accent"]}"><span>Personnel de maison</span><b>{esc(o["name"])}</b></a>' for o in C if o is not c)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(c['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<meta name="theme-color" content="#E8559A">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(c['desc'])}">
<meta property="og:image" content="{SITE}/images/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="MG Expert Service">
<meta property="og:locale" content="fr_MA">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
<link rel="stylesheet" href="/css/service.css">
<link rel="stylesheet" href="/css/city.css">
{ldtags}
</head>
<body class="svc-page city-page" style="--city:{c['accent']};--city-50:{c['accent50']}">

{top}<main>
  <section class="sp-hero cy-hero">
    <span class="mz-ring" aria-hidden="true"></span><span class="mz-deco" aria-hidden="true"></span>
    <div class="wrap">
      <div class="sp-hero-txt">
        <nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span>/</span>Personnel de maison à {esc(c['name'])}</nav>
        <span class="eyebrow">Agence de personnel de maison · {esc(c['name'])}</span>
        <h1>Personnel de maison à <em>{esc(c['name'])}</em></h1>
        <p class="lead">{esc(c['lead'])}</p>
        <div class="sp-btns">
          <a class="btn btn-primary" href="{esc(wa)}" target="_blank" rel="noopener">Écrire sur WhatsApp</a>
          <a class="btn btn-ghost" href="/#consultation">Consultation gratuite</a>
        </div>
        <ul class="sp-facts"><li><b>{len(S)}</b>métiers</li><li><b>12 mois</b>de garantie</li><li><b>7j/7</b>service client</li></ul>
      </div>
      <figure class="sp-hero-img"><img width="{hw}" height="{hh}" src="/images/{c['hero']}" alt="{esc(c['alt'])}"><span class="sp-cat">{esc(c['badge'])}</span></figure>
    </div>
  </section>

  <section class="sp-intro-sec">
    <div class="wrap sp-intro-grid">
      <div class="sp-intro">
        <h2 class="cy-h2">Votre agence de personnel de maison à {esc(c['name'])}</h2>
        {intro}
      </div>
      <aside class="sp-incl cy-areas">
        <h2>Où nous intervenons</h2>
        <ul>{areas}</ul>
        <p>… et partout ailleurs à {esc(c['name'])} et dans ses environs.</p>
      </aside>
    </div>
  </section>

  <section class="cy-top-sec">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">Les plus demandés</span><h2>Nos services phares à {esc(c['name'])}</h2></div>
      <div class="cy-top">{topc}</div>
      <div class="cy-all"><p>Tous nos métiers à {esc(c['name'])} :</p><ul>{allsv}</ul></div>
    </div>
  </section>

  <section class="h-steps sp-steps">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">Comment ça marche</span><h2>Un processus simple, rapide et sécurisé</h2></div>
      <ol class="tl">
        <li><span class="tl-star"><b>1</b></span><h3>Consultation gratuite</h3><p>Vous nous décrivez vos besoins : horaires, missions, langues, logement.</p></li>
        <li><span class="tl-star"><b>2</b></span><h3>Sélection et vérification</h3><p>Nous vérifions les références et vous présentons les meilleurs profils.</p></li>
        <li><span class="tl-star"><b>3</b></span><h3>Placement et suivi</h3><p>Votre employé(e) commence, et nous restons joignables 7j/7, avec une garantie de 12 mois.</p></li>
      </ol>
    </div>
  </section>

  <section class="gband">
    <div class="wrap">
      <span class="g-star" aria-hidden="true"></span>
      <p>Rencontrez la personne sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de la remplacer.</p>
      <a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
    </div>
  </section>

  <section class="faq-cards">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">FAQ</span><h2>Vos questions sur notre agence à {esc(c['name'])}</h2></div>
      <div class="qgrid q4">{faq_html}</div>
    </div>
  </section>

  <section class="cy-other-sec">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">Partout au Maroc</span><h2>Nous intervenons aussi à</h2></div>
      <div class="cy-other">{others}</div>
    </div>
  </section>
</main>

{foot}<a class="wa-float" href="https://api.whatsapp.com/send?phone={WA}" target="_blank" rel="noopener" aria-label="WhatsApp">
  <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8 0-1.3.7-2 1-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 .9c.3.1.5.2.5.3.1.2.1.6-.1 1.2Z"/></svg>
</a>

<script src="/js/anim.js" defer></script>
<script src="/js/lang.js" defer></script>
</body>
</html>
'''

if __name__ == '__main__':
    top, foot = chrome('services.html')
    top = top.replace('<a href="/services.html" class="active">','<a href="/services.html">')
    for c in C:
        d = f'personnel-de-maison/{c["slug"]}'; os.makedirs(d, exist_ok=True)
        open(f'{d}/index.html','w',encoding='utf-8').write(page(c, top, foot))
        print('page', d)

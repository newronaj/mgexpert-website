"""Builds the practical guide articles (article-*.html at the root) and lists them on nouvelles.html.

Run from the repo root:  python3 tools/build_articles.py
ALL TEXT IN THIS FILE IS NEW (written by Claude, December 2026), not from the original site.
Legal facts (loi 19-12, SMIG, CNSS) were checked against press and legal sources in December 2026,
but MG Expert should re-read them; the articles tell readers to confirm with the CNSS / labour inspectorate.
"""
import json, re, html

SITE = 'https://www.mgexpert.ma'
DATE, DATE_FR = '2026-12-18', '18 décembre 2026'
TEMPLATE = 'article-femme-de-menage.html'
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

A = [
 dict(slug='article-salaire-employee-de-maison', cat='Guide', short='Salaire employée de maison',
  img='equipe.webp', w=1264, h=848, alt="L'équipe internationale MG Expert Service", mins=4,
  title='Salaire femme de ménage au Maroc 2026 : minimum légal et prix',
  h1="Quel salaire pour une femme de ménage ou une nounou au Maroc en 2026 ?",
  desc="Salaire minimum légal d'une employée de maison au Maroc (loi 19-12), ce qui fait varier le salaire d'une femme de ménage, nounou ou garde-malade, et les autres coûts à prévoir.",
  teaser="Le salaire d'une employée de maison dépend d'un minimum fixé par la loi, puis du métier, des horaires et du logement. Voici les repères pour fixer un salaire juste.",
  side=("Vous cherchez une employée de maison ?","Parlez-nous de vos besoins et de votre budget : nous vous présentons des profils adaptés.",'services.html','Voir nos services'),
  body="""
<p>Avant d'embaucher une <a href="service/femme-de-menage/"><strong>femme de ménage</strong></a>, une <a href="service/nounou/"><strong>nounou</strong></a> ou une <a href="service/garde-malade/"><strong>garde-malade</strong></a>, la première question est souvent la même : combien faut-il la payer ? Au Maroc, la réponse tient en deux parties : un <strong>minimum fixé par la loi</strong>, puis un salaire qui dépend du poste et de vos besoins.</p>
<h2 class="h3">Le minimum légal : 60 % du SMIG</h2>
<p>Depuis l'entrée en vigueur de la <a href="article-contrat-employee-de-maison-loi-19-12.html">loi n° 19-12</a> en octobre 2018, le salaire d'un travailleur domestique ne peut pas être inférieur à <strong>60 % du SMIG</strong>, le salaire minimum de l'industrie, du commerce et des professions libérales.</p>
<p>En 2026, le SMIG horaire est d'environ 17,92 DH bruts. Pour un temps plein (191 heures par mois), le minimum d'une employée de maison est donc d'<strong>environ 2 050 DH bruts par mois</strong>. Les repas et le logement que vous fournissez ne sont pas comptés pour atteindre ce minimum.</p>
<p>Ce montant change quand le SMIG est revalorisé : vérifiez le chiffre en vigueur auprès du ministère de l'Emploi ou de la CNSS avant de signer le contrat.</p>
<h2 class="h4">Ce qui fait varier le salaire</h2>
<p>Le minimum légal n'est qu'un plancher. En pratique, le salaire dépend surtout de :</p>
<ul>
<li><strong>Le métier</strong> : une gouvernante qui gère toute la maison, un chauffeur ou une garde-malade de nuit n'ont pas les mêmes responsabilités qu'une aide ménagère à temps partiel.</li>
<li><strong>Les horaires</strong> : temps plein, temps partiel, nuits, week-ends.</li>
<li><strong>Le logement</strong> : une employée logée chez vous n'a pas les mêmes frais qu'une employée qui rentre chez elle chaque soir.</li>
<li><strong>L'expérience et les références</strong> : plusieurs années dans des familles, avec des références vérifiables, se paient.</li>
<li><strong>Les langues</strong> : une nounou qui parle français ou anglais avec vos enfants est plus recherchée.</li>
<li><strong>La taille du foyer</strong> : nombre d'enfants, surface de la maison, personnes âgées à accompagner.</li>
<li><strong>La ville</strong> : les salaires ne sont pas les mêmes à Casablanca, Rabat, Tanger ou Agadir.</li>
</ul>
<h2 class="h4">Les autres coûts à prévoir</h2>
<ul>
<li><strong>Les cotisations CNSS</strong> : la déclaration est obligatoire. Une partie des cotisations est à votre charge, l'autre est retenue sur le salaire. Lire notre guide : <a href="article-declarer-employee-de-maison-cnss.html">déclarer son employée de maison à la CNSS</a>.</li>
<li><strong>Les congés payés</strong> : après six mois de travail continu, l'employée a droit à au moins un jour et demi de congé payé par mois de travail.</li>
<li><strong>Le repos hebdomadaire</strong> : au moins 24 heures consécutives chaque semaine.</li>
<li><strong>Les frais de transport ou de repas</strong>, si vous vous y êtes engagé dans le contrat.</li>
</ul>
<h2 class="h4">Comment fixer un salaire juste</h2>
<p>Écrivez le salaire, les horaires et les tâches dans le <strong>contrat de travail</strong>, payez à date fixe chaque mois et gardez une trace de chaque paiement. Un salaire clair dès le départ évite les malentendus, et une employée bien payée reste plus longtemps : c'est souvent la meilleure économie.</p>
<h2 class="h3">En résumé</h2>
<p>✔ Jamais moins de 60 % du SMIG, soit environ 2 050 DH bruts par mois à temps plein en 2026<br>✔ Un salaire qui dépend du métier, des horaires, du logement et de l'expérience<br>✔ Des cotisations CNSS et des congés payés à prévoir en plus</p>
<p>Lors de la <a href="./#consultation">consultation gratuite</a>, parlez-nous de votre budget : nous vous présentons des profils qui y correspondent, avec une garantie de remplacement de 12 mois.</p>
""",
  faq=[("Quel est le salaire minimum d'une femme de ménage au Maroc ?","La loi 19-12 fixe le minimum à 60 % du SMIG. En 2026, cela représente environ 2 050 DH bruts par mois pour un temps plein. Vérifiez le montant en vigueur, car il suit les revalorisations du SMIG."),
       ("Le logement et les repas comptent-ils dans le salaire minimum ?","Non. Le logement et la nourriture fournis par l'employeur ne sont pas comptés pour atteindre le salaire minimum légal.")]),

 dict(slug='article-declarer-employee-de-maison-cnss', cat='Guide', short='Déclaration CNSS',
  img='bureau.webp', w=1264, h=848, alt="Accueil de l'agence MG Expert Service", mins=4,
  title="Déclarer son employée de maison à la CNSS : le guide simple",
  h1="Déclarer son employée de maison à la CNSS : le guide simple",
  desc="Pourquoi et comment déclarer une femme de ménage, une nounou ou une garde-malade à la CNSS au Maroc : les étapes, les documents, les cotisations et les risques.",
  teaser="La déclaration de votre employée de maison à la CNSS est obligatoire. Elle protège votre employée, et vous aussi. Voici les étapes, simplement.",
  side=("Besoin de personnel de maison ?","Nous vous proposons des profils vérifiés sous 24h. Consultation gratuite.",'services.html','Voir nos services'),
  body="""
<p>Vous employez une <a href="service/femme-de-menage/"><strong>femme de ménage</strong></a>, une <a href="service/nounou/"><strong>nounou</strong></a> ou un <a href="service/chauffeur/"><strong>chauffeur</strong></a> ? Depuis la <a href="article-contrat-employee-de-maison-loi-19-12.html">loi 19-12</a> et ses textes d'application, les travailleurs domestiques ont droit à la <strong>sécurité sociale</strong>, et c'est à l'employeur, donc à vous, de les déclarer à la <strong>CNSS</strong>.</p>
<h2 class="h3">Pourquoi déclarer votre employée ?</h2>
<ul>
<li><strong>Pour elle</strong> : l'assurance maladie (AMO), les allocations familiales, les indemnités en cas de maladie ou de maternité, et des droits à la retraite.</li>
<li><strong>Pour vous</strong> : vous êtes en règle. En cas de contrôle, d'accident ou de litige, une employée non déclarée vous expose à des amendes et au paiement des cotisations en retard.</li>
<li><strong>Pour la relation de travail</strong> : une employée déclarée se sent reconnue et reste plus longtemps.</li>
</ul>
<h2 class="h4">Les étapes</h2>
<ul>
<li><strong>1. Vous inscrire comme employeur</strong>, en ligne sur le portail Damancom de la CNSS ou dans une agence CNSS.</li>
<li><strong>2. Immatriculer votre employée</strong>, si elle n'a pas encore de numéro CNSS, puis la rattacher à votre compte employeur.</li>
<li><strong>3. Déclarer et payer chaque mois</strong> les cotisations calculées sur le salaire déclaré.</li>
</ul>
<h2 class="h4">Les documents à préparer</h2>
<p>En général : votre carte nationale (ou carte de séjour), celle de votre employée et une copie du <strong>contrat de travail</strong> écrit. La CNSS peut demander d'autres pièces : vérifiez la liste à jour sur son site ou en agence avant de vous déplacer.</p>
<h2 class="h4">Combien ça coûte ?</h2>
<p>Les cotisations sont calculées sur le salaire déclaré, qui ne peut pas être inférieur au <a href="article-salaire-employee-de-maison.html">salaire minimum des travailleurs domestiques</a>. Elles sont partagées : une part est à la charge de l'employeur, l'autre est retenue sur le salaire de l'employée. Les taux sont fixés par la CNSS et peuvent changer : consultez le barème en vigueur sur <strong>cnss.ma</strong>.</p>
<h2 class="h4">Les erreurs à éviter</h2>
<ul>
<li>Attendre plusieurs mois avant de déclarer une employée déjà en poste.</li>
<li>Déclarer un salaire plus bas que le salaire réellement payé.</li>
<li>Oublier de signaler la fin du contrat quand l'employée vous quitte.</li>
</ul>
<h2 class="h3">En résumé</h2>
<p>✔ La déclaration à la CNSS est obligatoire<br>✔ Trois étapes : inscription employeur, immatriculation de l'employée, paiement mensuel<br>✔ Vérifiez toujours les taux et documents à jour auprès de la CNSS</p>
<p>Cet article est un guide général, pas un conseil juridique. Pour votre situation précise, renseignez-vous auprès de la CNSS.</p>
""",
  faq=[("Est-il obligatoire de déclarer sa femme de ménage à la CNSS au Maroc ?","Oui. Les travailleurs domestiques ont droit à la sécurité sociale, et c'est l'employeur qui doit les déclarer à la CNSS et payer les cotisations chaque mois."),
       ("Où déclarer son employée de maison ?","En ligne sur le portail Damancom de la CNSS, ou dans une agence CNSS. Préparez votre carte nationale, celle de l'employée et le contrat de travail.")]),

 dict(slug='article-contrat-employee-de-maison-loi-19-12', cat='Guide', short='Contrat et loi 19-12',
  img='entretien.webp', w=1264, h=848, alt="Entretien de sélection d'une candidate chez MG Expert Service", mins=4,
  title="Contrat employée de maison et loi 19-12 : ce qu'il faut savoir",
  h1="Contrat de travail d'une employée de maison : ce qu'impose la loi 19-12",
  desc="Loi 19-12 sur les travailleurs domestiques au Maroc : contrat écrit, âge minimum, horaires, repos, congés et salaire minimum. L'essentiel pour embaucher en règle.",
  teaser="Contrat écrit, âge minimum, horaires, repos, congés : la loi 19-12 encadre l'emploi des travailleurs domestiques depuis 2018. L'essentiel, en clair.",
  side=("Embaucher sereinement","Profils vérifiés, période d'intégration et garantie de remplacement de 12 mois.",'./#consultation','Consultation gratuite'),
  body="""
<p>La <strong>loi n° 19-12</strong>, entrée en vigueur le <strong>2 octobre 2018</strong>, fixe les conditions de travail des travailleurs domestiques au Maroc : femmes de ménage, nounous, cuisinières, gardes-malades, chauffeurs, gouvernantes. Si vous employez quelqu'un chez vous, elle vous concerne directement.</p>
<h2 class="h3">Un contrat écrit, obligatoire</h2>
<p>L'emploi d'un travailleur domestique doit faire l'objet d'un <strong>contrat de travail écrit</strong>, à durée déterminée ou indéterminée, établi selon le modèle prévu par les textes d'application. Le contrat signé doit ensuite être <strong>déposé auprès de l'inspection du travail</strong>, qui en remet un récépissé.</p>
<p>Le contrat précise notamment :</p>
<ul>
<li>l'identité de l'employeur et de l'employée ;</li>
<li>les tâches confiées et le lieu de travail ;</li>
<li>les horaires, le jour de repos et les congés ;</li>
<li>le salaire, et le logement ou les repas s'ils sont fournis ;</li>
<li>la période d'essai, limitée à <strong>15 jours</strong> pour un contrat à durée indéterminée.</li>
</ul>
<h2 class="h4">Âge minimum : 18 ans</h2>
<p>Il est interdit d'employer une personne de <strong>moins de 18 ans</strong> comme travailleur domestique. La période de transition qui permettait, sous conditions, d'employer des jeunes de 16 et 17 ans est terminée depuis 2023.</p>
<h2 class="h4">Horaires, repos et congés</h2>
<ul>
<li><strong>48 heures</strong> de travail par semaine au maximum.</li>
<li>Un <strong>repos hebdomadaire</strong> d'au moins 24 heures consécutives.</li>
<li>Un <strong>congé annuel payé</strong> d'au moins un jour et demi par mois de travail, après six mois de travail continu chez le même employeur.</li>
</ul>
<h2 class="h4">Le salaire</h2>
<p>Le salaire ne peut pas être inférieur à <strong>60 % du SMIG</strong>. Nous détaillons les montants dans notre article <a href="article-salaire-employee-de-maison.html">quel salaire pour une employée de maison</a>. L'employée doit aussi être <a href="article-declarer-employee-de-maison-cnss.html">déclarée à la CNSS</a>.</p>
<h2 class="h4">Et si les règles ne sont pas respectées ?</h2>
<p>La loi prévoit des <strong>amendes</strong>, plus lourdes en cas d'emploi d'un mineur et en cas de récidive. La fin du contrat est elle aussi encadrée (préavis, indemnités selon l'ancienneté) : en cas de doute, renseignez-vous auprès de l'inspection du travail.</p>
<h2 class="h3">En résumé</h2>
<p>✔ Contrat écrit, déposé à l'inspection du travail<br>✔ 18 ans minimum, 48 heures par semaine au maximum, 24 heures de repos hebdomadaire<br>✔ Congés payés, salaire minimum et déclaration CNSS</p>
<p>Cet article est un guide général, pas un conseil juridique. Le texte officiel de la loi est publié au Bulletin officiel et sur le portail Adala du ministère de la Justice.</p>
""",
  faq=[("Le contrat de travail est-il obligatoire pour une femme de ménage au Maroc ?","Oui. Depuis la loi 19-12, entrée en vigueur le 2 octobre 2018, l'emploi d'un travailleur domestique doit faire l'objet d'un contrat écrit, déposé auprès de l'inspection du travail."),
       ("Combien d'heures par semaine une employée de maison peut-elle travailler ?","48 heures par semaine au maximum, avec un repos hebdomadaire d'au moins 24 heures consécutives.")]),

 dict(slug='article-choisir-garde-malade', cat='Garde-malade', short='Choisir une garde-malade',
  img='garde-malade.webp', w=900, h=900, alt='Garde-malade MG Expert Service aidant une personne âgée à domicile', mins=4,
  title='Comment choisir une garde-malade à domicile pour un parent âgé',
  h1='Comment choisir une garde-malade à domicile pour un parent âgé',
  desc="Évaluer les besoins, les qualités à rechercher, les questions à poser en entretien et comment organiser le jour et la nuit : nos conseils pour choisir une garde-malade.",
  teaser="Quand un parent vieillit ou sort de l'hôpital, il faut trouver vite la bonne personne. Nos conseils pour choisir une garde-malade compétente et patiente.",
  side=("Besoin d'une garde-malade ?","De jour, de nuit ou les deux : nous vous proposons des profils vérifiés sous 24h.",'service/garde-malade/','Voir le service'),
  body="""
<p>Un parent qui perd en autonomie, une sortie d'hôpital, une convalescence qui s'annonce longue : il faut souvent trouver une <a href="service/garde-malade/"><strong>garde-malade à domicile</strong></a> rapidement, alors que le choix est important. Voici comment s'y prendre.</p>
<h2 class="h3">1. Faire le point sur les besoins</h2>
<ul>
<li><strong>L'autonomie</strong> : votre proche se déplace-t-il seul ? A-t-il besoin d'aide pour la toilette, l'habillage, les repas ?</li>
<li><strong>Les horaires</strong> : une présence de jour, une veille de nuit, ou les deux ?</li>
<li><strong>La santé</strong> : maladie chronique, troubles de la mémoire, suites d'opération. Notez les consignes du médecin.</li>
<li><strong>La maison</strong> : escaliers, salle de bain adaptée, chambre pour une garde-malade logée.</li>
</ul>
<h2 class="h4">2. Garde-malade, aide-soignante ou infirmière ?</h2>
<p>La garde-malade accompagne votre proche au quotidien : présence, aide aux gestes de tous les jours, repas, déplacements, surveillance et compagnie. Les <strong>actes médicaux</strong> (injections, pansements complexes, perfusions) restent du ressort des infirmiers et des médecins, qui peuvent intervenir en complément.</p>
<h2 class="h4">3. Les qualités à rechercher</h2>
<ul>
<li><strong>La patience et la douceur</strong>, surtout avec une personne désorientée ou douloureuse.</li>
<li><strong>Une expérience</strong> auprès de personnes dans une situation proche de celle de votre parent.</li>
<li><strong>La force et les bons gestes</strong> pour aider à se lever, à marcher ou à changer de position sans risque.</li>
<li><strong>La langue</strong> : votre parent doit pouvoir lui parler facilement, en darija, en arabe ou en français.</li>
<li><strong>Des références vérifiables</strong> auprès de familles précédentes.</li>
</ul>
<h2 class="h4">4. Les questions à poser en entretien</h2>
<ul>
<li>Quelles personnes avez-vous accompagnées, et pendant combien de temps ?</li>
<li>Comment réagiriez-vous si mon père tombait la nuit ?</li>
<li>Avez-vous l'habitude des personnes atteintes de troubles de la mémoire ?</li>
<li>Comment organisez-vous une journée type ?</li>
</ul>
<h2 class="h4">5. Bien organiser le quotidien</h2>
<p>Prévoyez un <strong>jour de repos</strong> et un relais pour ce jour-là, un cahier pour noter les repas, les médicaments donnés et les événements de la journée, et la liste des numéros utiles (médecin, famille, urgences). Pour une présence 24h sur 24, il faut souvent deux personnes, l'une de jour et l'autre de nuit.</p>
<h2 class="h3">En résumé</h2>
<p>✔ Définir les besoins avant de chercher<br>✔ Vérifier l'expérience, les références et la langue parlée<br>✔ Organiser le repos et la transmission des informations</p>
<p>MG Expert Service vous présente des gardes-malades dont les références ont été vérifiées, à Casablanca, Rabat, Tanger, Agadir et partout au Maroc. La <a href="./#consultation">consultation est gratuite</a>, et chaque placement bénéficie d'une garantie de remplacement de 12 mois.</p>
""",
  faq=[("Une garde-malade peut-elle faire des soins médicaux ?","Non. La garde-malade accompagne votre proche au quotidien : présence, repas, déplacements, surveillance. Les actes médicaux restent du ressort des infirmiers et des médecins."),
       ("Faut-il une garde-malade de jour et une de nuit ?","Pour une présence 24h sur 24, il faut souvent deux personnes, l'une de jour et l'autre de nuit, chacune avec son jour de repos.")]),
]

def esc(t): return html.escape(t, quote=True)

def head(a):
    url = f'{SITE}/{a["slug"]}.html'
    art = {"@context":"https://schema.org","@type":"Article","headline":a['h1'],"description":a['desc'],"datePublished":DATE,"dateModified":DATE,
           "image":f"{SITE}/images/{a['img']}","mainEntityOfPage":url,"inLanguage":"fr-MA",
           "author":{"@type":"Organization","name":"MG Expert Service","url":SITE+'/'},
           "publisher":{"@id":f"{SITE}/#business","@type":"Organization","name":"MG Expert Service","logo":{"@type":"ImageObject","url":f"{SITE}/images/logo.png"}}}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":"Accueil","item":SITE+'/'},
          {"@type":"ListItem","position":2,"name":"Nouvelles","item":SITE+'/nouvelles.html'},
          {"@type":"ListItem","position":3,"name":a['short'],"item":url}]}
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in a['faq']]}
    ld = '\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in (art,bc,fq))
    return f'''<title>{esc(a['title'])}</title>
<meta name="description" content="{esc(a['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<meta name="theme-color" content="#E8559A">
<meta property="og:site_name" content="MG Expert Service">
<meta property="og:locale" content="fr_MA">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(a['h1'])}">
<meta property="og:description" content="{esc(a['desc'])}">
<meta property="og:image" content="{SITE}/images/{a['img']}">
<meta property="article:published_time" content="{DATE}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/article.css">
{ld}
</head>'''

def more_card(o):
    return f'''        <a class="more-card" href="{o['slug']}.html">
          <div class="mc-img"><img width="{o['w']}" height="{o['h']}" loading="lazy" src="images/{o['img']}" alt="{esc(o['alt'])}"></div>
          <span class="p-cat">{esc(o['cat'])}</span>
          <h3>{esc(o['h1'])}</h3>
        </a>'''

def main_html(a):
    t, txt, href, label = a['side']
    others = [o for o in A if o is not a][:2]
    faq = ''.join(f'<h3>{esc(q)}</h3><p>{esc(r)}</p>' for q,r in a['faq'])
    return f'''<main class="article">
  <header class="art-hero">
    <div class="wrap">
      <a class="back" href="nouvelles.html"><span>←</span> Toutes les nouvelles</a>
      <div class="art-meta"><span class="p-cat">{esc(a['cat'])}</span><time datetime="{DATE}">{DATE_FR}</time><span class="p-min">{CLOCK}{a['mins']} min de lecture</span></div>
      <h1>{esc(a['h1'])}</h1>
    </div>
  </header>

  <figure class="art-img"><div class="wrap"><img width="{a['w']}" height="{a['h']}" src="images/{a['img']}" alt="{esc(a['alt'])}"></div></figure>

  <div class="wrap art-grid">
    <article class="art-body">{a['body']}<h2 class="h4">Questions fréquentes</h2>
{faq}
    </article>
    <aside class="art-side">
      <div class="side-card">
        <span class="star"></span>
        <h2>{esc(t)}</h2>
        <p>{esc(txt)}</p>
        <a class="btn btn-primary" href="./#consultation">Consultation gratuite</a>
        <a class="side-link" href="{href}">{esc(label)} {ARROW}</a>
      </div>
    </aside>
  </div>

  <section class="more">
    <div class="wrap">
      <div class="more-head"><h2>À lire aussi</h2><a href="nouvelles.html">Toutes les nouvelles {ARROW}</a></div>
      <div class="more-grid">
{chr(10).join(more_card(o) for o in others)}
      </div>
    </div>
  </section>
</main>'''

def post_card(a):
    return f'''        <a class="post" href="{a['slug']}.html" data-c="guide">
          <div class="p-img"><img width="{a['w']}" height="{a['h']}" loading="lazy" src="images/{a['img']}" alt="{esc(a['alt'])}"></div>
          <div class="p-body">
            <div class="p-meta"><span class="p-cat">{esc(a['cat'])}</span><time datetime="{DATE}">{DATE_FR}</time><span class="p-min">{CLOCK}{a['mins']} min</span></div>
            <h2>{esc(a['h1'])}</h2>
            <p>{esc(a['teaser'])}</p>
            <span class="p-read">Lire l'article {ARROW}</span>
          </div>
        </a>'''

if __name__ == '__main__':
    tpl = open(TEMPLATE, encoding='utf-8').read()
    pre = tpl[:tpl.index('<title>')]
    mid = tpl[tpl.index('</head>')+len('</head>'):tpl.index('<main class="article">')]
    post = tpl[tpl.index('</main>')+len('</main>'):]
    for a in A:
        open(a['slug']+'.html','w',encoding='utf-8').write(pre+head(a)+mid+main_html(a)+post)
        print('article', a['slug'])
    # List them on the news page (between markers, so re-runs replace the block)
    n = open('nouvelles.html', encoding='utf-8').read()
    block = '<!-- guides:start -->\n' + '\n'.join(post_card(a) for a in A) + '\n        <!-- guides:end -->'
    if '<!-- guides:start -->' in n:
        n = re.sub(r'<!-- guides:start -->.*?<!-- guides:end -->', lambda m: block, n, flags=re.S)
    else:
        n = n.replace('      </div>\n    </div>\n  </section>\n\n  <section class="topics">', '        '+block+'\n      </div>\n    </div>\n  </section>\n\n  <section class="topics">', 1)
    total = len(re.findall(r'class="post( feat)?"', n))
    n = re.sub(r'(data-f="all">Tous<i>)\d+', lambda m: m.group(1)+str(total), n)
    if 'data-f="guide"' not in n:
        n = n.replace('<button class="tab" data-f="menage">', f'<button class="tab" data-f="guide">Guides pratiques<i>{len(A)}</i></button>\n        <button class="tab" data-f="menage">', 1)
    open('nouvelles.html','w',encoding='utf-8').write(n)
    print('nouvelles.html: posts', total)

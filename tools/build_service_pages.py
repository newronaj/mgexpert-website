"""Builds one page per service at /service/<slug>/index.html.

Run from the repo root:  python3 tools/build_service_pages.py
Texts marked ORIGINAL come from the old WordPress service pages / the current site.
Texts marked NEW were written for these pages (SEO) and should be reviewed by MG Expert.
"""
import json, os, html, urllib.parse

SITE = 'https://www.mgexpert.ma'
WA = '212665378868'

S = [
 dict(slug='femme-de-menage', name='Femme de ménage', short='Femme de ménage', cat='Maison',
  img='femme-de-menage.webp', hero='femme-de-menage.webp', wa='je recherche une femme de ménage.',
  alt='Femme de ménage MG Expert Service nettoyant une table dans un salon marocain',
  title='Femme de ménage à Casablanca et partout au Maroc | MG Expert',
  desc="Femme de ménage qualifiée et vérifiée à Casablanca et partout au Maroc : entretien, linge, repassage, vitres. Profils sous 24h, garantie 12 mois. Consultation gratuite.",
  # ORIGINAL
  kicker='Service de Femme de Ménage', tagline='Un service fiable pour un intérieur impeccable',
  intro=["Chez MG Expert Service, nous vous proposons des <strong>femmes de ménage qualifiées</strong> pour un entretien soigné et professionnel de votre domicile ou de votre entreprise. Nos employées, rigoureusement sélectionnées, assurent un nettoyage efficace et adapté à vos besoins.",
         "Nous disposons d'un large choix de profils <strong>marocains, subsahariens et philippins</strong>, permettant de vous offrir un service diversifié, fiable et conforme à vos exigences."],
  incl=["Nettoyage et entretien des pièces à vivre","Dépoussiérage et lavage des surfaces","Gestion du linge : lavage, séchage, repassage","Nettoyage des vitres et des sols","Désinfection et entretien des sanitaires et de la cuisine"],
  integ="Rencontrez la personne sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de la remplacer.",
  # NEW
  h1='Femme de ménage à Casablanca <em>et partout au Maroc</em>',
  why="Trouver une femme de ménage de confiance prend souvent du temps : bouche-à-oreille, essais, déceptions. MG Expert Service s'en charge pour vous. Lors d'une consultation gratuite, nous définissons ensemble la fréquence, les tâches, les horaires et le logement (logée ou non). Nous vérifions ensuite les références de chaque candidate et vous présentons des profils adaptés, en général sous 24h. Quelques heures par semaine ou à temps plein, vous rencontrez la personne avant de vous engager, et notre garantie de remplacement vous protège pendant 12 mois.",
  faq=[("En combien de temps pouvez-vous me proposer une femme de ménage ?","En général sous 24h après la consultation gratuite. Le délai dépend de vos critères : horaires, tâches, langue parlée, logement."),
       ("La femme de ménage s'occupe-t-elle aussi du linge et du repassage ?","Oui. La gestion du linge (lavage, séchage, repassage) fait partie des tâches proposées. Précisez-le lors de la consultation gratuite pour que nous sélectionnions le bon profil.")]),
 dict(slug='nounou', name='Nounou', short='Nounou', cat='Enfants',
  img='nounou.webp', hero='hero-nounou.webp', wa='je recherche une nounou.',
  alt='Nounou MG Expert Service jouant avec des enfants',
  title='Nounou à domicile à Casablanca et partout au Maroc | MG Expert',
  desc="Nounou qualifiée et bienveillante à Casablanca et partout au Maroc : soins, éveil, devoirs, sécurité de vos enfants. Profils vérifiés, garantie 12 mois. Consultation gratuite.",
  kicker='Service de Nounou', tagline="Une présence bienveillante pour l'épanouissement de votre enfant",
  intro=["Chez MG Expert Service, nous vous proposons des <strong>nounous qualifiées et expérimentées</strong> pour prendre soin de vos enfants au quotidien. Nos professionnelles assurent un accompagnement éducatif et affectif, en veillant à leur bien-être et à leur développement.",
         "Nous mettons à votre disposition des profils <strong>marocains, subsahariens et philippins</strong>, soigneusement sélectionnés pour garantir un service fiable et adapté à votre mode de vie."],
  incl=["Soins et hygiène de l'enfant (toilette, repas, change)","Participation à l'éveil et aux activités pédagogiques","Accompagnement dans le quotidien (sieste, jeux, sorties)","Aide aux devoirs et apprentissage de bonnes habitudes","Sécurité et surveillance adaptées à l'âge de l'enfant"],
  integ="Rencontrez la nounou sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de la remplacer.",
  h1='Nounou à domicile à Casablanca <em>et partout au Maroc</em>',
  why="Confier ses enfants est une décision importante. C'est pourquoi chaque nounou que nous présentons est passée par des entretiens approfondis et une vérification de ses références. Nous tenons compte de l'âge de vos enfants, de vos horaires, des langues parlées à la maison et de vos habitudes éducatives. Vous échangez avec plusieurs profils avant de choisir, la nounou bénéficie d'une période d'intégration dans votre foyer, et nous restons joignables 7j/7 avec une garantie de remplacement de 12 mois.",
  faq=[("Puis-je rencontrer la nounou avant de m'engager ?","Oui. Nous vous présentons plusieurs profils et vous pouvez échanger avec chacun avant de faire votre choix, puis la nounou bénéficie d'une période d'intégration."),
       ("Proposez-vous des nounous qui parlent français ou anglais ?","Nos profils sont marocains, subsahariens et philippins. Indiquez les langues souhaitées lors de la consultation gratuite : nous vous présentons les profils qui correspondent.")]),
 dict(slug='baby-sitter', name='Baby-sitter', short='Baby-sitter', cat='Enfants',
  img='baby-sitter.webp', hero='baby-sitter.webp', wa='je recherche une baby-sitter.',
  alt='Baby-sitter MG Expert Service tenant un bébé dans ses bras',
  title='Baby-sitter à Casablanca et partout au Maroc | MG Expert Service',
  desc="Baby-sitter qualifiée à Casablanca et partout au Maroc pour une soirée, un événement ou une urgence. Profils vérifiés et expérimentés, garantie 12 mois. Consultation gratuite.",
  kicker='Service de Baby Sitting', tagline='Un accompagnement ponctuel pour la garde de vos enfants',
  intro=["Vous avez besoin d'une <strong>solution de garde occasionnelle</strong> pour une soirée, un événement ou une urgence ? MG Expert Service met à votre disposition des <strong>babysitters qualifiées et expérimentées</strong> pour veiller sur vos enfants en toute sécurité.",
         "Nos babysitters, issues de profils <strong>marocains, subsahariens et philippins</strong>, sont sélectionnées pour leur sérieux et leur capacité à s'adapter aux besoins des familles."],
  incl=["Surveillance et accompagnement en l'absence des parents","Jeux, activités et occupations adaptées à l'enfant","Gestion des repas et du coucher en toute sérénité","Assistance aux devoirs si nécessaire","Sécurité et bien-être garantis"],
  integ="Rencontrez la babysitter sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de la remplacer.",
  h1='Baby-sitter à Casablanca <em>et partout au Maroc</em>',
  why="Un dîner, un mariage, un rendez-vous imprévu : il faut parfois quelqu'un de confiance, rapidement. Plutôt que de chercher au dernier moment, faites appel à MG Expert Service. Nous vous présentons des baby-sitters dont les références ont été vérifiées, habituées aux enfants de tous âges. Une soirée, quelques heures en semaine ou des week-ends réguliers : dites-nous ce dont vous avez besoin et nous trouvons la bonne personne.",
  faq=[("Puis-je réserver une baby-sitter pour une seule soirée ?","Oui. Nous proposons des services ponctuels (quelques heures, une soirée, un événement) comme réguliers."),
       ("Quelle est la différence entre une baby-sitter et une nounou ?","La baby-sitter intervient de façon ponctuelle ou occasionnelle, en votre absence. La nounou accompagne votre enfant au quotidien, sur la durée.")]),
 dict(slug='cuisiniere', name='Cuisinier(ère)', short='Cuisinier(ère)', cat='Maison',
  img='cuisiniere.webp', hero='hero-cuisiniere.webp', wa='je recherche un cuisinier ou une cuisinière.',
  alt='Cuisinière MG Expert Service préparant un repas dans une cuisine marocaine',
  title='Cuisinière à domicile à Casablanca et partout au Maroc | MG Expert',
  desc="Cuisinier ou cuisinière à domicile à Casablanca et partout au Maroc : menus équilibrés, cuisine marocaine ou internationale, régimes spécifiques. Garantie 12 mois.",
  kicker='Service de Cuisinier(ère)', tagline='Une cuisine savoureuse et adaptée à votre quotidien',
  intro=["Chez MG Expert Service, nous vous proposons des <strong>cuisiniers et cuisinières expérimentés</strong> pour préparer des repas variés et équilibrés selon vos préférences et vos exigences. Que ce soit pour une cuisine quotidienne, des repas spécifiques ou des occasions spéciales, nos professionnels s'adaptent à votre mode de vie et à vos goûts.",
         "Nous mettons à votre disposition des profils <strong>marocains, subsahariens et philippins</strong>, sélectionnés pour leur expertise culinaire et leur fiabilité."],
  incl=["Élaboration de menus équilibrés selon vos préférences","Préparation des repas quotidiens ou pour des événements spéciaux","Cuisine adaptée aux régimes spécifiques (diététique, végétarien, halal, etc.)","Gestion des courses alimentaires et sélection des produits","Respect strict des normes d'hygiène et de sécurité alimentaire"],
  integ="Rencontrez le cuisinier sélectionné et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de le remplacer.",
  h1='Cuisinière à domicile à Casablanca <em>et partout au Maroc</em>',
  why="Cuisine marocaine traditionnelle, plats internationaux, repas pour les enfants ou régime particulier : chaque foyer a ses goûts. Lors de la consultation gratuite, nous notons vos habitudes, le nombre de repas et de personnes, et les cuisines que vous aimez. Nous vous présentons ensuite des cuisiniers et cuisinières dont l'expérience correspond, au quotidien ou pour vos réceptions.",
  faq=[("Le cuisinier peut-il suivre un régime particulier ?","Oui : diététique, végétarien, halal ou autre. Précisez-le lors de la consultation gratuite et nous sélectionnons un profil habitué à ce type de cuisine."),
       ("Le cuisinier peut-il aussi faire les courses ?","Oui. La gestion des courses alimentaires et la sélection des produits font partie des services proposés.")]),
 dict(slug='garde-malade', name='Garde-malade', short='Garde-malade', cat='Assistance',
  img='garde-malade.webp', hero='hero-gardemalade.webp', wa='je recherche une garde-malade.',
  alt='Garde-malade MG Expert Service aidant une personne âgée à domicile',
  title='Garde-malade à domicile à Casablanca et partout au Maroc | MG Expert',
  desc="Garde-malade à domicile à Casablanca et partout au Maroc pour personnes âgées, en convalescence ou à mobilité réduite. Jour et nuit, profils vérifiés, garantie 12 mois.",
  kicker='Service de Garde-Malade', tagline='Une assistance bienveillante pour vos proches',
  intro=["Chez MG Expert Service, nous mettons à votre disposition des <strong>garde-malades qualifiés</strong> pour accompagner et assister les personnes âgées, en convalescence ou à mobilité réduite. Nos professionnels assurent un suivi attentif et bienveillant, offrant à vos proches le confort et l'accompagnement dont ils ont besoin au quotidien.",
         "Nos équipes sont composées de <strong>profils marocains, subsahariens et philippins</strong>, sélectionnés avec rigueur pour leur sérieux et leur expertise dans le domaine du soin et de l'accompagnement."],
  incl=["Assistance aux gestes du quotidien","Aide à la prise des repas et à l'hydratation","Mobilisation et accompagnement aux déplacements","Veille et surveillance de jour comme de nuit","Stimulation et accompagnement moral"],
  integ="Rencontrez l'accompagnant sélectionné et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de le remplacer.",
  h1='Garde-malade à domicile à Casablanca <em>et partout au Maroc</em>',
  why="Quand un parent vieillit, sort de l'hôpital ou perd en autonomie, il faut trouver vite une personne compétente et patiente. MG Expert Service vous aide à mettre en place cet accompagnement à domicile : présence de jour, de nuit ou les deux, aide aux gestes du quotidien et compagnie. Nous tenons compte de l'état de santé, des habitudes et du caractère de votre proche pour vous proposer le bon profil, avec une garantie de remplacement de 12 mois.",
  faq=[("Proposez-vous une garde-malade de nuit ?","Oui. La veille et la surveillance de jour comme de nuit font partie de nos services. Indiquez les horaires souhaités lors de la consultation gratuite."),
       ("La garde-malade remplace-t-elle une infirmière ?","Non. La garde-malade accompagne votre proche au quotidien (repas, déplacements, présence, surveillance). Les actes médicaux restent du ressort des professionnels de santé.")]),
 dict(slug='nounou-bonne', name='Nounou-bonne', short='Nounou-bonne', cat='Enfants',
  img='nounou-bonne.webp', hero='nounou-bonne.webp', wa='je recherche une nounou-bonne.',
  alt='Nounou-bonne MG Expert Service à domicile',
  title='Nounou-bonne, nounou de nuit à Casablanca et au Maroc | MG Expert',
  desc="Nounou-bonne à Casablanca et partout au Maroc : garde de nuit de vos enfants, veille du sommeil, biberons et soins nocturnes. Profils vérifiés, garantie 12 mois.",
  kicker='Service de Nounou-bonne', tagline="Un service d'exception pour vos besoins spécifiques",
  intro=["Besoin d'une <strong>nounou de nuit fiable et bienveillante</strong> ? MG Expert Service vous propose des <strong>nounous-bonnes expérimentées</strong> pour assurer la garde et la surveillance nocturne de vos enfants en toute sécurité. Nos professionnelles veillent sur leur sommeil, répondent à leurs besoins et assurent un environnement serein et rassurant.",
         "Nous mettons à votre disposition des profils <strong>marocains, subsahariens et philippins</strong>, choisis pour leur douceur, leur vigilance et leur professionnalisme."],
  incl=["Veille et surveillance du sommeil des enfants","Gestion des biberons et soins nocturnes","Réconfort et apaisement en cas de réveil","Accompagnement au retour au sommeil en douceur","Sécurité et bien-être assurés toute la nuit"],
  integ="Rencontrez la personne sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de la remplacer.",
  h1='Nounou-bonne, nounou de nuit à Casablanca <em>et partout au Maroc</em>',
  why="Les nuits courtes épuisent les parents, surtout avec un nouveau-né. La nounou-bonne prend le relais la nuit : elle veille sur le sommeil de vos enfants, s'occupe des biberons et des réveils, pour que vous puissiez vous reposer l'esprit tranquille. Nous vérifions les références de chaque candidate et tenons compte de l'âge de vos enfants, de leurs habitudes et de vos horaires pour vous proposer le bon profil.",
  faq=[("Une nounou-bonne peut-elle s'occuper d'un nouveau-né ?","Oui. Veille du sommeil, gestion des biberons, soins nocturnes et réconfort en cas de réveil font partie de ses missions."),
       ("Quelle est la différence entre une nounou et une nounou-bonne ?","La nounou accompagne votre enfant au quotidien, en journée. La nounou-bonne assure la garde et la surveillance de vos enfants pendant la nuit.")]),
 dict(slug='gouvernante', name='Gouvernante', short='Gouvernante', cat='Maison',
  img='gouvernante.webp', hero='hero-gouvernante.webp', wa='je recherche une gouvernante.',
  alt='Gouvernante MG Expert Service dans une maison marocaine',
  title='Gouvernante à domicile à Casablanca et partout au Maroc | MG Expert',
  desc="Gouvernante expérimentée à Casablanca et partout au Maroc : gestion complète du foyer, supervision du personnel, repas, linge, réceptions. Discrétion, garantie 12 mois.",
  kicker='Service de Gouvernante', tagline='Une organisation impeccable pour votre foyer',
  intro=["Vous souhaitez une <strong>gestion complète et efficace de votre maison</strong> ? MG Expert Service met à votre disposition des <strong>gouvernantes expérimentées</strong> qui assurent la coordination des tâches ménagères et la bonne organisation de votre intérieur.",
         "Nous sélectionnons des profils <strong>marocains, subsahariens et philippins</strong>, réputés pour leur rigueur, leur sens de l'organisation et leur professionnalisme."],
  incl=["Supervision et coordination des employés de maison","Gestion des repas, du linge et des courses","Entretien et organisation générale du foyer","Accueil des invités et gestion des événements familiaux","Discrétion et professionnalisme garantis"],
  integ="Rencontrez la personne sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de la remplacer.",
  h1='Gouvernante à domicile à Casablanca <em>et partout au Maroc</em>',
  why="Une gouvernante à domicile est bien plus qu'une aide ménagère : c'est une véritable gestionnaire du foyer qui veille à son bon fonctionnement et au bien-être de toute la famille. Pour les grandes maisons et les villas avec plusieurs employés, elle coordonne l'équipe, anticipe les besoins et vous libère de l'organisation au quotidien.",
  faq=[("Quelle différence entre une gouvernante et une femme de ménage ?","La femme de ménage se charge de l'entretien. La gouvernante gère l'ensemble du foyer : organisation, repas, linge, courses, accueil des invités et, si besoin, supervision des autres employés."),
       ("La gouvernante peut-elle encadrer d'autres employés de maison ?","Oui. La supervision et la coordination des employés de maison font partie de ses missions.")]),
 dict(slug='grand-menage', name='Grand ménage', short='Grand ménage', cat='Maison',
  img='grand-menage.webp', hero='grand-menage.webp', wa='je souhaite un grand ménage.',
  alt='Grand ménage à domicile par une intervenante MG Expert Service',
  title='Grand ménage à Casablanca et partout au Maroc | MG Expert',
  desc="Grand ménage à Casablanca et partout au Maroc : nettoyage en profondeur après déménagement, travaux ou pour remettre la maison à neuf. Équipe expérimentée, devis personnalisé.",
  kicker='Service de Grand Ménage', tagline='Un nettoyage en profondeur pour votre espace',
  intro=["Chez MG Expert Service, nous vous offrons un service de <strong>grand ménage professionnel</strong> pour redonner éclat et propreté à votre espace. Que ce soit après un déménagement, une rénovation ou simplement pour un nettoyage en profondeur, notre équipe qualifiée prend en charge chaque détail avec soin et efficacité.",
         "Nous mettons à votre disposition des <strong>professionnels expérimentés et de confiance</strong>, sélectionnés selon des critères exigeants. Nos équipes sont composées de profils <strong>marocains, subsahariens et asiatiques (Philippines)</strong>, vous garantissant un service diversifié et adapté à vos besoins."],
  incl=["Nettoyage en profondeur des sols et surfaces","Dépoussiérage et désinfection des meubles et équipements","Nettoyage des vitres et encadrements","Entretien des tapis et moquettes","Désinfection et assainissement des sanitaires et cuisines","Élimination des traces de travaux ou déménagements"],
  integ="Faites confiance à MG Expert Service pour un intérieur sain, propre et agréable. Contactez-nous dès maintenant pour un devis personnalisé !",
  h1='Grand ménage à Casablanca <em>et partout au Maroc</em>',
  why="Avant d'emménager, après des travaux ou au changement de saison, un simple ménage ne suffit pas. Le grand ménage s'attaque à tout ce qu'on remet à plus tard : vitres et encadrements, tapis, sanitaires, cuisine, traces de plâtre et de peinture. Décrivez-nous votre logement (surface, nombre de pièces, état) et nous vous proposons une intervention adaptée, avec un devis personnalisé.",
  faq=[("Intervenez-vous après des travaux ?","Oui. L'élimination des traces de travaux ou de déménagement fait partie du grand ménage."),
       ("Comment obtenir un devis ?","Contactez-nous par WhatsApp ou via la consultation gratuite en précisant la surface, le nombre de pièces et l'état du logement : nous vous envoyons un devis personnalisé.")]),
 dict(slug='chauffeur', name='Chauffeur', short='Chauffeur', cat='Assistance',
  img='chauffeur.webp', hero='chauffeur.webp', wa='je recherche un chauffeur.',
  alt="Chauffeuse MG Expert Service ouvrant la portière d'une voiture devant une villa",
  title='Chauffeur privé à Casablanca et partout au Maroc | MG Expert',
  desc="Chauffeur privé fiable à Casablanca et partout au Maroc : trajets quotidiens, école, rendez-vous, événements et longue distance. Profils vérifiés, garantie 12 mois.",
  kicker='Service de Chauffeur', tagline='Un transport sécurisé et personnalisé pour tous vos déplacements',
  intro=["Besoin d'un <strong>chauffeur privé fiable et expérimenté</strong> ? MG Expert Service vous propose des <strong>chauffeurs professionnels</strong> pour assurer vos déplacements avec confort et sécurité.",
         "Nous sélectionnons des profils <strong>marocains, subsahariens et philippins</strong>, compétents et courtois, garantissant un service haut de gamme adapté à vos exigences."],
  incl=["Transport privé pour trajets quotidiens ou professionnels","Mise à disposition pour événements et déplacements longue distance","Conduite sécurisée et respectueuse des règles de circulation","Assistance pour les courses et les déplacements de la famille","Entretien et soin du véhicule confié"],
  integ="Rencontrez la personne sélectionnée et bénéficiez d'une période d'intégration. Si le profil ne correspond pas pleinement à vos attentes, nous vous offrons la possibilité de le remplacer.",
  h1='Chauffeur privé à Casablanca <em>et partout au Maroc</em>',
  why="Un chauffeur privé ponctuel et discret pour vos trajets du quotidien, les déplacements de vos enfants ou vos rendez-vous professionnels, en toute sécurité. Dans la circulation des grandes villes, c'est du temps et de la sérénité gagnés chaque jour. Nous vérifions l'expérience de conduite et les références de chaque candidat avant de vous le présenter.",
  faq=[("Le chauffeur peut-il conduire mes enfants à l'école ?","Oui. Les trajets de la famille (école, activités, courses) font partie des services proposés."),
       ("Le chauffeur s'occupe-t-il de l'entretien du véhicule ?","Oui, il prend soin du véhicule qui lui est confié. Précisez vos attentes lors de la consultation gratuite.")]),
]

# Old WordPress addresses that should forward to the new pages
OLD = {'concierge':'baby-sitter','coursier':'grand-menage','agent-de-securite':'chauffeur',
       'noubone':'nounou-bonne','servcie-gouvernante':'gouvernante'}

CITIES = ['Casablanca','Rabat','Tanger','Agadir']

GENERAL_FAQ = [  # ORIGINAL (services page)
 ("Quels sont les critères de sélection du personnel ?","Nous appliquons un processus de recrutement strict qui inclut la vérification des références, des entretiens approfondis et des tests de compétences selon le poste. Nous nous assurons que chaque candidat possède l'expérience, le savoir-faire et les qualités humaines nécessaires pour offrir un service fiable et professionnel."),
 ("Puis-je recruter du personnel pour une mission ponctuelle ?","Bien sûr ! Nous proposons à la fois des services ponctuels et réguliers, que ce soit pour quelques heures, quelques jours ou un engagement à long terme."),
 # NEW (written by Claude, not from the original site)
 ("La consultation est-elle payante ?","Non. La consultation est toujours gratuite : vous nous décrivez vos besoins et nous vous présentons des profils adaptés."),
 ("Intervenez-vous en dehors de Casablanca ?","Oui. Notre agence est basée à Casablanca, et nous plaçons du personnel de maison partout au Maroc, notamment à Rabat, Tanger et Agadir."),
]

def esc(t): return html.escape(t, quote=True)
def strip(t):
    import re; return re.sub(r'<[^>]+>','',t)

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.7-1.2s.2-1.1.1-1.2-.2-.2-.5-.3z"/></svg>'

def chrome(src):
    """Header + footer copied from services.html, made root-relative."""
    s = open(src, encoding='utf-8').read()
    top = s[s.index('<div class="topbar">'):s.index('<main>')]
    foot = s[s.index('<footer>'):s.index('<script>\n  // Category filter')]
    def root(x):
        for a,b in [('href="./"','href="/"'),('href="./#','href="/#'),('src="images/','src="/images/'),
                    ('href="a-propos.html"','href="/a-propos.html"'),('href="services.html','href="/services.html'),
                    ('href="nouvelles.html"','href="/nouvelles.html"'),('href="service/','href="/service/'),('href="contact.html"','href="/contact.html"'),('href="personnel-de-maison/','href="/personnel-de-maison/')]:
            x = x.replace(a,b)
        return x
    return root(top), root(foot)

def dim(img):
    import subprocess,re
    o = subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight','images/'+img],capture_output=True,text=True).stdout
    return re.search(r'pixelWidth: (\d+)',o).group(1), re.search(r'pixelHeight: (\d+)',o).group(1)

def page(sv, top, foot):
    url = f'{SITE}/service/{sv["slug"]}/'
    wa = f'https://api.whatsapp.com/send?phone={WA}&text=' + urllib.parse.quote(f'Bonjour MG Expert Service, {sv["wa"]}')
    hw, hh = dim(sv['hero'])
    faqs = sv['faq'] + GENERAL_FAQ
    ld = [
      {"@context":"https://schema.org","@type":"Service","name":f"{sv['name']} à Casablanca et partout au Maroc","serviceType":sv['name'],
       "description":sv['desc'],"url":url,"image":f"{SITE}/images/{sv['img']}",
       "provider":{"@type":"EmploymentAgency","@id":f"{SITE}/#business","name":"MG Expert Service","url":SITE+'/',
                   "telephone":"+212665378868","address":{"@type":"PostalAddress","streetAddress":"55 Bd Mohammed Zerktouni, 1er étage, appt 3","addressLocality":"Casablanca","postalCode":"20000","addressCountry":"MA"}},
       "areaServed":[{"@type":"City","name":c} for c in CITIES]+[{"@type":"Country","name":"Maroc"}]},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Accueil","item":SITE+'/'},
        {"@type":"ListItem","position":2,"name":"Services","item":SITE+'/services.html'},
        {"@type":"ListItem","position":3,"name":sv['name'],"item":url}]},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]},
    ]
    ldtags = '\n'.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>' for x in ld)
    incl = ''.join(f'<li><span class="inc-ic" aria-hidden="true"></span>{esc(i)}</li>' for i in sv['incl'])
    intro = ''.join(f'<p>{p}</p>' for p in sv['intro'])
    faq_html = ''.join(f'<div class="qcard"><div class="q"><span>{n+1}</span><h3>{esc(q)}</h3></div><p>{esc(a)}</p></div>' for n,(q,a) in enumerate(faqs))
    others = ''.join(f'<a href="/service/{o["slug"]}/"><img width="900" height="900" loading="lazy" src="/images/{o["img"]}" alt=""><span>{esc(o["short"])}</span></a>' for o in S if o is not sv)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(sv['title'])}</title>
<meta name="description" content="{esc(sv['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<meta name="theme-color" content="#E8559A">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(sv['title'])}">
<meta property="og:description" content="{esc(sv['desc'])}">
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
{ldtags}
</head>
<body class="svc-page">

{top}<main>
  <section class="sp-hero">
    <span class="mz-ring" aria-hidden="true"></span><span class="mz-deco" aria-hidden="true"></span>
    <div class="wrap">
      <div class="sp-hero-txt">
        <nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span>/</span><a href="/services.html">Services</a><span>/</span>{esc(sv['name'])}</nav>
        <span class="eyebrow">{esc(sv['kicker'])}</span>
        <h1>{sv['h1']}</h1>
        <p class="lead">{esc(sv['tagline'])}</p>
        <div class="sp-btns">
          <a class="btn btn-primary" href="{esc(wa)}" target="_blank" rel="noopener">Demander ce profil</a>
          <a class="btn btn-ghost" href="/#consultation">Consultation gratuite</a>
        </div>
        <ul class="sp-facts"><li><b>24h</b>pour un profil</li><li><b>12 mois</b>de garantie</li><li><b>7j/7</b>service client</li></ul>
      </div>
      <figure class="sp-hero-img"><img width="{hw}" height="{hh}" src="/images/{sv['hero']}" alt="{esc(sv['alt'])}"><span class="sp-cat">{esc(sv['cat'])}</span></figure>
    </div>
  </section>

  <section class="sp-intro-sec">
    <div class="wrap sp-intro-grid">
      <div class="sp-intro">{intro}</div>
      <aside class="sp-incl">
        <h2>Nos services incluent</h2>
        <ul class="inc">{incl}</ul>
      </aside>
    </div>
  </section>

  <section class="sp-why-sec">
    <div class="wrap sp-why">
      <span class="eyebrow">Pourquoi MG Expert Service</span>
      <h2>Votre {esc(sv['short'].lower() if sv['short']!='Cuisinier(ère)' else 'cuisinier(ère)')} partout au Maroc, sans le casse-tête du recrutement</h2>
      <p>{esc(sv['why'])}</p>
      <p class="sp-cities">Nous intervenons à <a href="/personnel-de-maison/casablanca/">Casablanca</a>, <a href="/personnel-de-maison/rabat/">Rabat</a>, <a href="/personnel-de-maison/tanger/">Tanger</a>, <a href="/personnel-de-maison/agadir/">Agadir</a> et partout au Maroc.</p>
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
      <p>{esc(sv['integ'])}</p>
      <a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a>
    </div>
  </section>

  <section class="faq-cards">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">FAQ</span><h2>Vos questions sur notre service de {esc(sv['short'].lower() if sv['short']!='Cuisinier(ère)' else 'cuisinier(ère)')}</h2></div>
      <div class="qgrid q4">{faq_html}</div>
    </div>
  </section>

  <section class="oth-sec">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">Nos autres services</span><h2>Neuf métiers, un seul interlocuteur</h2></div>
      <div class="oth">{others}</div>
      <p class="oth-all"><a class="link-arrow" href="/services.html">Voir tous nos services →</a></p>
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

def stub(target_slug):
    u = f'{SITE}/service/{target_slug}/'
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8">
<title>Redirection – MG Expert Service</title>
<link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url=/service/{target_slug}/">
<script>location.replace("/service/{target_slug}/")</script>
</head><body><p><a href="/service/{target_slug}/">Continuer vers la page</a></p></body></html>
'''

if __name__ == '__main__':
    top, foot = chrome('services.html')
    for sv in S:
        d = f'service/{sv["slug"]}'; os.makedirs(d, exist_ok=True)
        open(f'{d}/index.html','w',encoding='utf-8').write(page(sv, top, foot))
        print('page', d)
    for old, new in OLD.items():
        d = f'service/{old}'; os.makedirs(d, exist_ok=True)
        open(f'{d}/index.html','w',encoding='utf-8').write(stub(new))
        print('redirect', d, '->', new)

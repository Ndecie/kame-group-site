# -*- coding: utf-8 -*-
"""Génère le site statique KAME GROUP (FR/EN) dans dist/.
Toutes les pages partagent le même en-tête, le même pied de page et le même style."""
import json
import math
import os
import re
import html as H

DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dist')

# Coordonnées : à compléter dès qu'elles sont connues (laisser vide pour masquer la ligne)
CONTACT_EMAIL = ''
CONTACT_PHONE = ''
CITY = 'Libreville, Gabon'

# Adresse définitive du site (Google, aperçus de partage, plan du site)
SITE_URL = 'https://kamegroupe.com'
UPDATED = '2026-11-21'
UPDATED_FR, UPDATED_EN = '21 novembre 2026', 'November 21, 2026'
OG_SIZE = (1200, 630)
# Pages à proposer à Google (merci.html et 404.html restent hors de l'index)
SITEMAP_PAGES = ['index.html', 'outils.html', 'services.html', 'experts.html', 'a-propos.html', 'processus.html', 'partenaires.html', 'valeurs.html', 'talent.html', 'contact.html', 'partenaire.html', 'commercant.html', 'entreprise.html', 'investisseur.html',
                 'formations.html', 'connexion.html', 'confidentialite.html', 'conditions-utilisation.html', 'cookies.html',
                 'mentions-legales.html', 'tarifs-remboursements.html', 'accessibilite.html', 'suppression-donnees.html',
                 'plan-du-site.html']
LEGAL_ENTITY = ''      # forme juridique, ex. « SARL au capital de … »
LEGAL_RCCM = ''        # numéro RCCM
LEGAL_NIF = ''         # numéro d'identification fiscale
LEGAL_ADDRESS = ''     # adresse postale complète
PUBLISHER = 'Ndecie Boulandi, fondatrice et présidente'
# Réseaux sociaux officiels (LinkedIn, Facebook, Instagram…) : ajouter les adresses dès qu'ils existent,
# Google les relie alors à KAME GROUP
SAME_AS = []

# Langue de la page en cours de génération :
# 'fr' et 'en' : pages publiques écrites dans une seule langue (la version anglaise est dans /en/), pour Google ;
# 'bi' : pages de l'application (connexion, espace membre, merci, 404) avec le bouton FR/EN qui bascule sur place.
MODE = 'bi'
CURRENT = 'index.html'
PUBLIC_PAGES = ['index.html', 'outils.html', 'services.html', 'experts.html', 'a-propos.html', 'processus.html', 'partenaires.html', 'valeurs.html', 'talent.html', 'contact.html', 'investisseur.html', 'entreprise.html', 'commercant.html', 'partenaire.html', 'formations.html',
                'confidentialite.html', 'conditions-utilisation.html', 'cookies.html', 'mentions-legales.html',
                'tarifs-remboursements.html', 'accessibilite.html', 'suppression-donnees.html', 'plan-du-site.html']

# Titres et descriptions affichés par Google, en français et en anglais (une seule source à modifier)
SEO = {
    'index.html': (
        'KAME GROUP | Fintech au Gabon : identité numérique, score et données',
        'KAME GROUP | Fintech in Gabon: digital identity, credit scoring and data',
        "KAME GROUP, fintech gabonaise basée à Libreville : identité numérique (KYC), KAME Score et données fiables pour investir au Gabon et financer les PME.",
        'KAME GROUP is a Gabonese fintech based in Libreville: digital identity (KYC), the KAME Score and reliable data to invest in Gabon and finance SMEs.'),
    'investisseur.html': (
        "Investir au Gabon : PME vérifiées, KAME Score et opportunités | KAME GROUP",
        'Invest in Gabon: verified SMEs, KAME Score and opportunities | KAME GROUP',
        "Investissez au Gabon en confiance : entreprises vérifiées, KAME Score de solvabilité, données KAME Data et opportunités d'investissement dans les PME gabonaises.",
        'Invest in Gabon with confidence: verified businesses, the KAME Score for creditworthiness, KAME Data insights and investment opportunities in Gabonese SMEs.'),
    'entreprise.html': (
        'PME au Gabon : identité, conformité, données et financement | KAME GROUP',
        'SMEs in Gabon: identity, compliance, data and funding | KAME GROUP',
        "Entreprises du Gabon : identifiez vos clients avec KAME ID, restez conformes, protégez vos données et prouvez votre fiabilité aux investisseurs avec le KAME Score.",
        'Businesses in Gabon: identify your customers with KAME ID, stay compliant, protect your data and prove your reliability to investors with the KAME Score.'),
    'commercant.html': (
        'Commerçants au Gabon : identité vérifiée, crédit et suivi des ventes | KAME GROUP',
        'Merchants in Gabon: verified identity, credit access and sales tracking | KAME GROUP',
        "Boutique, marché, artisanat ou commerce agricole au Gabon : une identité vérifiée, un dossier fiable pour accéder au financement et des outils simples pour suivre vos ventes.",
        'Shop, market stall, crafts or farm trade in Gabon: a verified identity, a reliable file to access financing and simple tools to track your sales.'),
    'partenaire.html': (
        "Devenir partenaire d'une fintech au Gabon | KAME GROUP",
        'Partner with a fintech in Gabon | KAME GROUP',
        "PayTech, entreprises technologiques, institutions et écoles : devenez partenaire de KAME GROUP pour bâtir des solutions numériques et financières au Gabon et en Afrique centrale.",
        'PayTechs, technology companies, institutions and schools: partner with KAME GROUP to build digital and financial solutions for Gabon and Central Africa.'),
    'formations.html': (
        'Formations numériques pour les entreprises au Gabon | KAME GROUP',
        'Digital skills training for businesses in Gabon | KAME GROUP',
        "Formations KAME GROUP pour les équipes des entreprises membres au Gabon : outils KAME, digitalisation des documents, paiements numériques et bonnes pratiques (bientôt).",
        "KAME GROUP training for member businesses' teams in Gabon: KAME tools, digitising documents, digital payments and good practices (coming soon)."),
    'confidentialite.html': (
        'Politique de confidentialité | KAME GROUP', 'Privacy policy | KAME GROUP',
        'Comment KAME GROUP collecte, utilise et protège vos informations : données collectées, utilisation, durée de conservation et vos droits.',
        'How KAME GROUP collects, uses and protects your information: data collected, use, retention period and your rights.'),
    'conditions-utilisation.html': (
        "Conditions d'utilisation | KAME GROUP", 'Terms of use | KAME GROUP',
        "Conditions d'utilisation du site et de l'espace membre KAME GROUP : accès, engagements, absence de conseil en investissement, données et droit applicable.",
        'Terms of use of the KAME GROUP website and member area: access, commitments, no investment advice, data and governing law.'),
    'cookies.html': (
        'Politique cookies | KAME GROUP', 'Cookie policy | KAME GROUP',
        'Politique cookies de KAME GROUP : aucun cookie publicitaire ni de pistage, seulement le strict nécessaire. Gérez vos préférences.',
        'KAME GROUP cookie policy: no advertising or tracking cookies, only what is strictly necessary. Manage your preferences.'),
    'mentions-legales.html': (
        'Mentions légales | KAME GROUP', 'Legal notice | KAME GROUP',
        'Mentions légales de KAME GROUP : éditeur, responsable de la publication, hébergeur et crédits.',
        'KAME GROUP legal notice: publisher, publication director, host and credits.'),
    'tarifs-remboursements.html': (
        'Tarifs et remboursements | KAME GROUP', 'Pricing and refunds | KAME GROUP',
        'Tarifs et remboursements KAME GROUP : accès gratuit au prototype, aucun frais caché, conditions publiées avant toute offre payante.',
        'KAME GROUP pricing and refunds: free access to the prototype, no hidden fees, terms published before any paid offer.'),
    'accessibilite.html': (
        'Accessibilité | KAME GROUP', 'Accessibility | KAME GROUP',
        "Déclaration d'accessibilité de KAME GROUP : navigation au clavier, textes alternatifs, contrastes et formulaires accessibles.",
        'KAME GROUP accessibility statement: keyboard navigation, text alternatives, contrast and accessible forms.'),
    'suppression-donnees.html': (
        'Supprimer mes données | KAME GROUP', 'Delete my data | KAME GROUP',
        "Demandez l'accès, la correction ou la suppression de vos données personnelles chez KAME GROUP, et la fermeture de votre compte.",
        'Ask KAME GROUP to access, correct or delete your personal data, or to close your account.'),
    'outils.html': (
        'Outils KAME : identité numérique, conformité, données et score | KAME GROUP',
        'KAME tools: digital identity, compliance, data and scoring | KAME GROUP',
        "Les outils KAME pour les entreprises et les investisseurs au Gabon : KAME ID, KAME Check, KAME Data, KAME Score, KAME Registre et KAME Agro.",
        'KAME tools for businesses and investors in Gabon: KAME ID, KAME Check, KAME Data, KAME Score, KAME Registre and KAME Agro.'),
    'services.html': (
        'Services numériques pour les entreprises : UX/UI, développement, IA | KAME GROUP',
        'Digital services for businesses: UX/UI, development, AI | KAME GROUP',
        "Services KAME GROUP pour les entreprises : design UX et UI, développement logiciel et intelligence artificielle, avec l'appui de nos experts.",
        'KAME GROUP services for businesses: UX and UI design, software development and artificial intelligence, backed by our experts.'),
    'experts.html': (
        'Nos experts : finance, conformité, données | KAME GROUP',
        'Our experts: finance, compliance, data | KAME GROUP',
        "Les experts du réseau KAME GROUP vous aident à lire les résultats de vos outils KAME et à décider : investissement, budget, organisation, conformité.",
        'Experts from the KAME GROUP network help you read the results of your KAME tools and decide: investment, budget, organisation, compliance.'),
    'a-propos.html': (
        'À propos de KAME GROUP, fintech gabonaise à Libreville | KAME GROUP',
        'About KAME GROUP, a Gabonese fintech in Libreville | KAME GROUP',
        "KAME GROUP, fintech gabonaise basée à Libreville, relie la confiance entre investisseurs et entreprises : notre mission, notre approche et nos engagements.",
        'KAME GROUP, a Gabonese fintech based in Libreville, connects trust between investors and businesses: our mission, our approach and our commitments.'),
    'processus.html': (
        'Notre processus : comment ça marche, paiements compris | KAME GROUP',
        'Our process: how it works, payments included | KAME GROUP',
        "Comment fonctionne KAME GROUP pour les investisseurs, les entreprises et les partenaires, et comment se passent les paiements : jamais par KAME.",
        'How KAME GROUP works for investors, businesses and partners, and how payments work: never through KAME.'),
    'partenaires.html': (
        'Nos partenaires : banques, fintechs, experts et institutions | KAME GROUP',
        'Our partners: banks, fintechs, experts and institutions | KAME GROUP',
        "Les partenaires de KAME GROUP apportent leurs solutions à nos membres au Gabon : paiements, conformité, expertise. Découvrez comment devenir partenaire.",
        'KAME GROUP partners bring their solutions to our members in Gabon: payments, compliance, expertise. Find out how to become a partner.'),
    'valeurs.html': (
        'Nos valeurs : confiance, innovation, intégrité, collaboration | KAME GROUP',
        'Our values: trust, innovation, integrity, collaboration | KAME GROUP',
        "Les valeurs de KAME GROUP : confiance, innovation, intégrité et collaboration, et ce qu'elles changent concrètement pour nos membres.",
        'The values of KAME GROUP: trust, innovation, integrity and collaboration, and what they change for our members.'),
    'talent.html': (
        'Talent : travailler chez KAME GROUP au Gabon | KAME GROUP',
        'Talent: working at KAME GROUP in Gabon | KAME GROUP',
        "Rejoindre KAME GROUP : candidatures spontanées pour les profils technologie, données, marketing, juridique et finance, et nos formations à venir.",
        'Join KAME GROUP: spontaneous applications for technology, data, marketing, legal and finance profiles, and our upcoming training.'),
    'contact.html': (
        'Contact us | KAME GROUP', 'Contact us | KAME GROUP',
        "Contactez KAME GROUP à Libreville : devenir membre, demander une démonstration, proposer un partenariat ou poser une question.",
        'Contact KAME GROUP in Libreville: become a member, request a demo, propose a partnership or ask a question.'),
    'plan-du-site.html': (
        'Plan du site | KAME GROUP', 'Site map | KAME GROUP',
        'Plan du site KAME GROUP : toutes les pages.', 'KAME GROUP site map: all pages.'),
}


def page_url(fname, lang='fr'):
    # Adresse retenue par Google : sans « .html », comme Netlify affiche les pages (Pretty URLs) ;
    # la version anglaise est dans /en/
    slug = '' if fname == 'index.html' else fname[:-5]
    return '%s%s/%s' % (SITE_URL, '/en' if lang == 'en' else '', slug)


def local_href(fname, lang):
    # Lien vers une page publique dans une langue donnée (Netlify retire « .html » à la publication)
    prefix = '/en/' if lang == 'en' else '/'
    return prefix if fname == 'index.html' else prefix + fname

GOLD, NAVY = '#F2B33D', '#12304A'


# ---------------------------------------------------------------- textes FR/EN
def fr_typo(s):
    for p in (' :', ' ?', ' !', ' ;'):
        s = s.replace(p, '&#8239;' + p[1])
    return s


def T(fr, en):
    # Page publique : une seule langue écrite dans la page ; application : les deux, la feuille de style affiche la bonne
    if MODE == 'fr':
        return fr_typo(fr)
    if MODE == 'en':
        return en
    return '<span class="t-fr">%s</span><span class="t-en" lang="en">%s</span>' % (fr_typo(fr), en)


def attr(s):
    return H.escape(s, quote=True)


def bi_attr(name, fr, en):
    if MODE in ('fr', 'en'):
        return '%s="%s"' % (name, attr(fr if MODE == 'fr' else en))
    return '%s="%s" data-%s-fr="%s" data-%s-en="%s"' % (name, attr(fr), name, attr(fr), name, attr(en))


def opt(value, fr, en):
    # Option de liste déroulante dans la langue de la page
    if MODE in ('fr', 'en'):
        return '<option value="%s">%s</option>' % (attr(value), fr if MODE == 'fr' else en)
    return '<option value="%s" data-text-fr="%s" data-text-en="%s">%s</option>' % (attr(value), attr(fr), attr(en), fr)


# ---------------------------------------------------------------- icônes (24 x 24, trait)
ICONS = {
    'home': '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h5v-6h4v6h5V9.5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    'bell': '<path d="M6 16v-5a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.2-4 4.3-6 8-6s6.8 2 8 6"/>',
    'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7v.5"/><path d="M12 17h.01"/>',
    'logout': '<path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3"/><path d="m10 17-5-5 5-5"/><path d="M5 12h11"/>',
    'chevron': '<path d="m6 9 6 6 6-6"/>',
    'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M3 12h18"/>',
    'building': '<rect x="4" y="3" width="10" height="18" rx="1"/><path d="M14 9h5a1 1 0 0 1 1 1v11h-6"/><path d="M7.5 7h3M7.5 11h3M7.5 15h3"/>',
    'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
    'trend': '<path d="m3 17 6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    'trenddown': '<path d="m3 7 6 6 4-4 8 8"/><path d="M15 17h6v-6"/>',
    'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
    'upload': '<path d="M12 16V4"/><path d="m7 9 5-5 5 5"/><path d="M5 20h14"/>',
    'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'shield': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    'heart': '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    'truck': '<path d="M3 6h11v10H3z"/><path d="M14 9h4l3 3v4h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
    'pie': '<path d="M12 3v9h9"/><path d="M20.5 15A9 9 0 1 1 9 3.5"/>',
    'bookmark': '<path d="M6 3h12v18l-6-4-6 4z"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><path d="M12 8h.01"/>',
    'ok': '<path d="m5 12.5 4.5 4.5L19 7"/>',
    'id': '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M5.8 16.2c.6-1.6 1.8-2.4 3.2-2.4s2.6.8 3.2 2.4"/><path d="M14.5 10h4"/><path d="M14.5 13.5h3"/>',
    'check': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="m9 14.5 2 2 4-4"/>',
    'garde': '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6z"/><rect x="9" y="11" width="6" height="5" rx="1"/><path d="M10 11V9.5a2 2 0 0 1 4 0V11"/>',
    'registre': '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h3.5a2 2 0 0 1 2 2V14"/><path d="M14 17.5h-3.5a2 2 0 0 1-2-2V10"/>',
    'data': '<path d="M4 20h16"/><rect x="6" y="11" width="3" height="7" rx=".5"/><rect x="11" y="7" width="3" height="11" rx=".5"/><rect x="16" y="13" width="3" height="5" rx=".5"/>',
    'score': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 4.5 4.5"/><path d="M8 13v-2.5"/><path d="M10.5 13V8"/><path d="M13 13v-3.5"/>',
    'agro': '<path d="M12 21v-9"/><path d="M12 12C12 7 8.5 4 4 4c0 5 3.5 8 8 8z"/><path d="M12 14c0-4 3-7 8-7 0 4-3 7-8 7z"/>',
    'design': '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/><rect x="7" y="8.5" width="7" height="4.5" rx=".8"/><path d="M7 10.5h7"/>',
    'partner': '<circle cx="8" cy="9" r="3"/><circle cx="16.5" cy="9" r="3"/><path d="M2.5 19c.8-2.6 2.9-4 5.5-4s4.7 1.4 5.5 4"/><path d="M13.5 15.3c.9-.2 1.9-.3 3-.3 2.6 0 4.7 1.4 5.5 4"/>',
    'merchant': '<path d="M4 9.5 5.5 4h13L20 9.5"/><path d="M4 9.5a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0 2.7 2.7 0 0 0 5.3 0"/><path d="M5.5 12v8h13v-8"/><path d="M10 20v-4.5h4V20"/>',
    'business': '<rect x="4" y="3" width="11" height="18" rx="1"/><path d="M15 9h4a1 1 0 0 1 1 1v11h-5"/><path d="M8 7h3"/><path d="M8 11h3"/><path d="M8 15h3"/><path d="M3 21h18"/>',
    'investor': '<path d="M4 20h16"/><path d="m5 15 4.5-4.5 3.5 3.5L19 8"/><path d="M15 8h4v4"/>',
    'pay': '<rect x="2.5" y="5.5" width="19" height="13" rx="2"/><path d="M2.5 10h19"/><path d="M6.5 15h4"/>',
    'book': '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
    'grid': '<rect x="3" y="3" width="7.5" height="7.5" rx="1.2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.2"/>',
    'single': '<rect x="5" y="5" width="14" height="14" rx="2"/><path d="M2 9v6"/><path d="M22 9v6"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    'phone': '<path d="M5 3h3.5l1.7 4.5-2.2 1.4a11 11 0 0 0 7.1 7.1l1.4-2.2L21 15.5V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    'arrow': '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    'left': '<path d="m15 5-7 7 7 7"/>',
    'right': '<path d="m9 5 7 7-7 7"/>',
    'menu': '<path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/>',
    'close': '<path d="M6 6l12 12"/><path d="M18 6 6 18"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
    # Espace entreprise et commerçant
    'plus': '<path d="M12 5v14"/><path d="M5 12h14"/>',
    'copy': '<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
    'receipt': '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6"/><path d="M9 12h6"/><path d="M9 16h3"/>',
    'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.4 3.4-5.5 6.5-5.5s5.7 2.1 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7"/><path d="M18 14.8c1.9.8 3.1 2.5 3.5 5.2"/>',
    'download': '<path d="M12 4v12"/><path d="m7 11 5 5 5-5"/><path d="M5 20h14"/>',
    'send': '<path d="M21 3 10 14"/><path d="M21 3l-7 18-4-7-7-4z"/>',
    'eye': '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    'edit': '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="m13.5 6.5 4 4"/>',
    'code': '<path d="m8 8-5 4 5 4"/><path d="m16 8 5 4-5 4"/><path d="m14 4-4 16"/>',
    'key': '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9"/><path d="m16 7 3 3"/><path d="m14 9 2 2"/>',
    'alert': '<path d="M12 3 2 20h20z"/><path d="M12 10v4"/><path d="M12 17h.01"/>',
    'calendar': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18"/><path d="M8 3v4"/><path d="M16 3v4"/>',
    'box': '<path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5 12 12l9-4.5"/><path d="M12 12v9"/>',
    'cart': '<circle cx="9" cy="20" r="1.5"/><circle cx="17" cy="20" r="1.5"/><path d="M3 4h2.5l2.2 11h10.6l2-8H6.6"/>',
    'link': '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    # Espace commerçant
    'cash': '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5h.01M18 14.5h.01"/>',
    'mobile': '<rect x="6.5" y="2.5" width="11" height="19" rx="2.2"/><path d="M11 18h2"/>',
    'wallet': '<path d="M19 8V6a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h14a1 1 0 0 0 1-1v-3"/><path d="M21 10h-5a2 2 0 0 0 0 4h5z"/>',
    'coins': '<ellipse cx="9" cy="6.5" rx="6" ry="2.5"/><path d="M3 6.5v4c0 1.4 2.7 2.5 6 2.5s6-1.1 6-2.5v-4"/><path d="M9 13v4c0 1.4 2.7 2.5 6 2.5s6-1.1 6-2.5v-4c0-1.4-2.7-2.5-6-2.5"/>',
    'minus': '<path d="M5 12h14"/>',
    'undo': '<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
    'eyeoff': '<path d="M3 3l18 18"/><path d="M10.6 5.1A10.6 10.6 0 0 1 12 5c6.5 0 10 7 10 7a17.6 17.6 0 0 1-3.1 4.1"/><path d="M6.6 6.6C3.9 8.4 2 12 2 12s3.5 7 10 7a9.7 9.7 0 0 0 5.4-1.6"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/>',
    'tag': '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
    'bulb': '<path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.6.5 1.1 1.3 1.1 2.2h5c0-.9.5-1.7 1.1-2.2A6 6 0 0 0 12 3z"/>',
    'list': '<path d="M8 6h13M8 12h13M8 18h13"/><path d="M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
    'backspace': '<path d="M21 5H9l-6 7 6 7h12a1 1 0 0 0 1-1V6a1 1 0 0 0-1-1z"/><path d="m12.5 9.5 5 5M17.5 9.5l-5 5"/>',
}


def icon(key, size=24, sw=1.75):
    return ('<svg aria-hidden="true" focusable="false" width="%d" height="%d" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
            % (size, size, sw, ICONS[key]))


# ---------------------------------------------------------------- bords en nid d'abeille
def edge_svg(s, direction='down', W=4200, o=1.0, phase=0.0):
    # phase : décalage des dents ; le pied de page est décalé d'une demi-période (1,5 × s) pour s'emboîter dans le bandeau
    a = math.sqrt(3) / 2 * s
    P = 3 * s
    Hh = o + a + 1
    pts = []
    k0 = -1 if phase else 0
    if direction == 'down':
        pts += [(0, 0), (0, o)]
        k = k0
        while phase + s / 2 + k * P <= W:
            x0 = phase + s / 2 + k * P
            pts += [(x0, o), (x0 + s / 2, o + a), (x0 + 1.5 * s, o + a), (x0 + 2 * s, o)]
            k += 1
        pts += [(W, o), (W, 0)]
        cls = 'edge edge-down'
    else:
        base = Hh - o
        pts += [(0, Hh), (0, base)]
        k = k0
        while phase + s / 2 + k * P <= W:
            x0 = phase + s / 2 + k * P
            pts += [(x0, base), (x0 + s / 2, base - a), (x0 + 1.5 * s, base - a), (x0 + 2 * s, base)]
            k += 1
        pts += [(W, base), (W, Hh)]
        cls = 'edge edge-up'
    d = 'M' + 'L'.join('%.2f %.2f' % p for p in pts) + 'Z'
    return '<svg class="%s" height="%.2f" aria-hidden="true" focusable="false"><path d="%s"/></svg>' % (cls, Hh, d)


def seam_svg(s, W=4200, o=1.0):
    a = math.sqrt(3) / 2 * s
    P = 3 * s
    pts = [(0, o)]
    k = 0
    while s / 2 + k * P <= W:
        x0 = s / 2 + k * P
        pts += [(x0, o), (x0 + s / 2, o + a), (x0 + 1.5 * s, o + a), (x0 + 2 * s, o)]
        k += 1
    pts.append((W, o))
    d = 'M' + 'L'.join('%.2f %.2f' % p for p in pts)
    return ('<svg class="edge-seam" height="%.2f" aria-hidden="true" focusable="false"><path d="%s" pathLength="100"/></svg>'
            % (o + a + 1, d))


def header_edge():
    # Bas du bandeau : la bande qui descend en fin de page, les dents et la jointure dorée
    return '<span class="seal-band" aria-hidden="true"></span>' + edge_svg(12, 'down') + seam_svg(12)


def hc_shape():
    return '<svg class="hc-shape" aria-hidden="true" focusable="false" preserveAspectRatio="none"><path d=""/></svg>'


# ---------------------------------------------------------------- abeilles
def bee_body(eyes='open', antennae=True, extra=''):
    wings = ('<g transform="translate(17 25) rotate(-28)"><ellipse class="wing" cx="0" cy="-9" rx="8.5" ry="13"/></g>'
             '<g transform="translate(43 25) rotate(28)"><ellipse class="wing" cx="0" cy="-9" rx="8.5" ry="13"/></g>')
    if eyes == 'open':
        e = ('<circle cx="26" cy="17" r="2.1" fill="%s"/><circle cx="34" cy="17" r="2.1" fill="%s"/>'
             '<circle cx="26.7" cy="16.3" r=".75" fill="#fff"/><circle cx="34.7" cy="16.3" r=".75" fill="#fff"/>' % (NAVY, NAVY))
    else:
        e = ('<path d="M24 17.5 Q26 19.2 28 17.5" stroke="%s" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
             '<path d="M32 17.5 Q34 19.2 36 17.5" stroke="%s" stroke-width="1.5" fill="none" stroke-linecap="round"/>' % (NAVY, NAVY))
    ant = ''
    if antennae:
        ant = ('<path d="M26 8.5 Q23 2 18.5 2.5" stroke="{n}" stroke-width="1.8" fill="none" stroke-linecap="round"/><circle cx="18.5" cy="2.5" r="2" fill="{n}"/>'
               '<path d="M34 8.5 Q37 2 41.5 2.5" stroke="{n}" stroke-width="1.8" fill="none" stroke-linecap="round"/><circle cx="41.5" cy="2.5" r="2" fill="{n}"/>').format(n=NAVY)
    return (wings +
            '<ellipse cx="30" cy="40" rx="12.5" ry="14.5" fill="{g}" stroke="{n}" stroke-width="2"/>'
            '<path d="M20 36 Q30 41 40 36" stroke="{n}" stroke-width="4.5" fill="none"/>'
            '<path d="M20.5 45 Q30 50 39.5 45" stroke="{n}" stroke-width="4.5" fill="none"/>'
            '<path d="M27.5 54 L30 59 L32.5 54 Z" fill="{n}"/>'
            '<path d="M19.5 35 L13 41" stroke="{n}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            '<circle cx="30" cy="18" r="10.5" fill="{g}" stroke="{n}" stroke-width="2"/>'.format(g=GOLD, n=NAVY)
            + e +
            '<path d="M26.5 22 Q30 25 33.5 22" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round"/>' % NAVY
            + ant + extra)


ARM = '<path d="M40.5 35 L%s" stroke="%s" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
HAT = ('<ellipse cx="30" cy="10" rx="15.5" ry="3.8" fill="#D9A15B" stroke="#9A5B3C" stroke-width="1"/>'
       '<path d="M21.5 10 Q22.5 1.8 30 1.8 Q37.5 1.8 38.5 10 Z" fill="#E7B66D" stroke="#9A5B3C" stroke-width="1"/>'
       '<path d="M22.2 8.3 Q30 6.6 37.8 8.3" stroke="#B8734F" stroke-width="2" fill="none"/>')
GLASSES = '<g fill="none" stroke="%s" stroke-width="1.3"><circle cx="26" cy="17" r="3.4"/><circle cx="34" cy="17" r="3.4"/><path d="M29.4 17 H30.6"/></g>' % NAVY

HIVE_ROLES = {
    'garde': dict(
        prop='<rect x="44" y="47" width="25" height="3.6" rx="1.2" fill="#DCE8E8"/>'
             '<rect x="47" y="31" width="19" height="16.5" rx="1.6" fill="#0B2A31" stroke="#9FE1DA" stroke-width="1"/>'
             '<path class="screen-glow" d="M56.5 34 l4 1.5 v3 c0 2.4 -1.7 4.1 -4 4.7 c-2.3 -.6 -4 -2.3 -4 -4.7 v-3 z" fill="#159E96"/>',
        arm='<path class="arm-type" d="M40.5 35 L47 45" stroke="%s" stroke-width="2.6" stroke-linecap="round" fill="none"/>' % NAVY,
        extra='', antennae=True),
    'agro': dict(
        prop='<path d="M50 49 L63 49 L61 58 L52 58 Z" fill="#B8734F"/><rect x="49" y="47.5" width="15" height="3" rx="1" fill="#9A5B3C"/>'
             '<g class="sway"><path d="M56.5 48 V40" stroke="#159E96" stroke-width="2" fill="none"/>'
             '<path d="M56.5 42 Q50.5 38.5 49.5 33.5 Q55.5 34.5 56.5 40 Z" fill="#159E96"/>'
             '<path d="M56.5 40.5 Q61.5 35.5 66 35.5 Q64 41 56.5 42 Z" fill="#9FE1DA"/></g>',
        arm='<g class="pour"><path d="M40.5 35 L45.5 40" stroke="{n}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            '<rect x="44.5" y="37" width="8" height="6.5" rx="1.4" fill="#9FE1DA" stroke="{n}" stroke-width="1"/>'
            '<path d="M52.5 39 L56.5 36" stroke="{n}" stroke-width="1.6" stroke-linecap="round"/>'
            '<circle class="water" cx="57" cy="38.5" r=".9" fill="#9FE1DA"/><circle class="water w2" cx="58" cy="38" r=".9" fill="#9FE1DA"/></g>'.format(n=NAVY),
        extra=HAT, antennae=False),
    'score': dict(
        prop='<rect x="45" y="29" width="21" height="23" rx="2" fill="#FFFFFF" stroke="#D6E5E5"/>'
             '<rect x="48.5" y="43" width="3.2" height="6" fill="#159E96"/><rect x="53.6" y="39" width="3.2" height="10" fill="#159E96"/>'
             '<rect x="58.7" y="35" width="3.2" height="14" fill="#B8734F"/><path d="M48 49.8 H63" stroke="#B5CBCB" stroke-width="1"/>',
        arm='<g class="scan"><path d="M40.5 35 L45 44" stroke="{n}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            '<path d="M45 44 L47.8 41.2" stroke="{n}" stroke-width="2.2" stroke-linecap="round"/>'
            '<circle cx="51" cy="38" r="4.6" fill="#9FE1DA" fill-opacity=".4" stroke="{n}" stroke-width="1.8"/></g>'.format(n=NAVY),
        extra=GLASSES, antennae=True),
    'id': dict(
        prop='',
        arm=(ARM % ('45 41', NAVY)) +
            '<g class="flip"><rect x="43" y="33" width="20" height="14" rx="2" fill="#FFFFFF" stroke="#D6E5E5"/>'
            '<circle cx="48" cy="39" r="2.6" fill="#159E96"/><rect x="52" y="36.5" width="8" height="1.7" rx=".8" fill="#B5CBCB"/>'
            '<rect x="52" y="40" width="6" height="1.7" rx=".8" fill="#B5CBCB"/><rect x="45.5" y="43.3" width="14" height="1.5" rx=".7" fill="#DCE8E8"/></g>'
            '<g class="check-pop"><circle cx="62" cy="33" r="3.4" fill="#0E7C75"/>'
            '<path d="M60.4 33 l1.2 1.2 l2.2 -2.4" stroke="#fff" stroke-width="1.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>',
        extra='', antennae=True),
    'data': dict(
        prop='<rect x="44.5" y="30" width="22" height="17.5" rx="2.6" fill="#0B2A31" stroke="#9FE1DA" stroke-width="1"/>'
             '<rect class="grow" x="48.5" y="35.5" width="3.2" height="9" fill="#159E96"/>'
             '<rect class="grow g2" x="53.7" y="33" width="3.2" height="11.5" fill="#9FE1DA"/>'
             '<rect class="grow g3" x="58.9" y="37.5" width="3.2" height="7" fill="#E8A93A"/>',
        arm=ARM % ('45.5 37.5', NAVY), extra='', antennae=True),
    'design': dict(
        prop='<rect x="45" y="27" width="21" height="22" rx="2" fill="#FFFFFF" stroke="#D6E5E5"/>'
             '<polygon class="draw" points="61.5,38 58.5,43.2 52.5,43.2 49.5,38 52.5,32.8 58.5,32.8" fill="none" stroke="#159E96" stroke-width="1.6" stroke-linejoin="round"/>',
        arm='<g class="pencil"><path d="M40.5 35 L47 42" stroke="{n}" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            '<path d="M47 42 l6 -6 l2.2 2.2 l-6 6 z" fill="#E8A93A" stroke="{n}" stroke-width=".8"/>'
            '<path d="M47 42 l-1.2 3.4 l3.4 -1.2 z" fill="{n}"/></g>'.format(n=NAVY),
        extra='', antennae=True),
}


def hive_bee(role, x, y, start, dx, dy, rot, scale=0.92):
    r = HIVE_ROLES[role]
    return ('<g class="hive-bee" data-start="%s" data-dx="%s" data-dy="%s" data-rot="%s" transform="translate(%s %s) scale(%s)">'
            '<g class="work">%s</g><g class="bee-fly"><g class="bob">%s%s</g></g></g>'
            % (start, dx, dy, rot, x, y, scale, r['prop'], bee_body('open', r['antennae'], r['extra']), r['arm']))


def leaf(x, y, ang, L, color, vein='#0B4F4A'):
    return ('<g transform="translate(%s %s) rotate(%s)"><path d="M0 0 C%.1f %.1f %.1f %.1f %.1f 0 C%.1f %.1f %.1f %.1f 0 0 Z" fill="%s"/>'
            '<path d="M2 0 L%.1f 0" stroke="%s" stroke-width="1.4" stroke-opacity=".55"/></g>'
            % (x, y, ang, L * .25, -L * .3, L * .75, -L * .3, L, L * .75, L * .3, L * .25, L * .3, color, L * .9, vein))


def hex_points(cx, cy, s):
    h = math.sqrt(3) / 2 * s
    return ' '.join('%.1f,%.1f' % p for p in [(cx + s, cy), (cx + s / 2, cy + h), (cx - s / 2, cy + h), (cx - s, cy), (cx - s / 2, cy - h), (cx + s / 2, cy - h)])


def hive_scene():
    hive = 'M260 88 C300 88 330 100 352 122 C395 165 410 225 405 285 C399 355 350 425 260 430 C170 425 121 355 115 285 C110 225 125 165 168 122 C190 100 220 88 260 88 Z'
    parts = []
    # feuillages de la forêt gabonaise
    for (x, y, a, L, c) in [(18, 500, -68, 165, '#0E7C75'), (500, 505, -112, 160, '#159E96'), (60, 505, -95, 120, '#159E96'),
                            (462, 500, -80, 120, '#0E7C75')]:
        parts.append(leaf(x, y, a, L, c))
    parts.append('<path d="M-30 74 C110 52 220 82 300 68 C380 54 460 42 560 50" stroke="#0B3A40" stroke-width="15" fill="none" stroke-linecap="round"/>')
    parts.append('<path d="M-30 69 C110 47 220 77 300 63 C380 49 460 37 560 45" stroke="#1E6E77" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"/>')
    for (x, y, a, L, c) in [(36, 68, 104, 92, '#159E96'), (88, 62, 70, 78, '#0E7C75'), (150, 68, 118, 66, '#9FE1DA'),
                            (372, 58, 62, 84, '#0E7C75'), (430, 52, 108, 96, '#159E96'), (488, 49, 74, 70, '#0E7C75')]:
        parts.append(leaf(x, y, a, L, c))
    parts.append('<path d="M244 64 Q260 58 276 64 L272 92 Q260 97 248 92 Z" fill="#9A5B3C"/>')
    parts.append('<defs><clipPath id="hiveClip"><path d="%s"/></clipPath></defs>' % hive)
    parts.append('<path d="%s" fill="#C98157" stroke="#9A5B3C" stroke-width="3"/>' % hive)
    bands = ''.join('<path d="M100 %d Q260 %d 420 %d" stroke="#9A5B3C" stroke-width="3.2" fill="none" opacity=".6"/>' % (y, y + 16, y) for y in (142, 204, 266, 330, 394))
    parts.append('<g clip-path="url(#hiveClip)">%s<path d="M150 130 Q130 250 168 400" stroke="#E2A07A" stroke-width="5" fill="none" opacity=".45" stroke-linecap="round"/></g>' % bands)
    doors = [(195, 185), (325, 185), (260, 250), (175, 318), (345, 318), (260, 382)]
    for (cx, cy) in doors:
        parts.append('<polygon points="%s" fill="#9A5B3C"/>' % hex_points(cx, cy, 33))
        parts.append('<polygon points="%s" fill="#0C333A"/>' % hex_points(cx, cy, 28.5))
        parts.append('<polygon points="%s" fill="#E8A93A" opacity=".18"/>' % hex_points(cx, cy + 9, 14))
    roles = [('garde', 0.0, -270, -380, -25), ('agro', 0.08, 250, -400, 22), ('score', 0.16, -70, -470, -10),
             ('id', 0.24, -340, -300, -30), ('data', 0.32, 330, -320, 28), ('design', 0.40, 130, -480, 14)]
    for (cx, cy), (role, st, dx, dy, rot) in zip(doors, roles):
        parts.append(hive_bee(role, cx - 33, cy - 24, st, dx, dy, rot))
    # abeille qui se repose sur la branche
    parts.append('<g class="hive-bee" data-start="0.48" data-dx="-210" data-dy="-210" data-rot="-18" transform="translate(70 4) scale(.86)">'
                 '<g class="work"><text class="zz" x="48" y="10" font-size="11" font-weight="700" fill="#9FE1DA" font-family="Lato, sans-serif">z</text>'
                 '<text class="zz z2" x="54" y="3" font-size="8" font-weight="700" fill="#9FE1DA" font-family="Lato, sans-serif">z</text></g>'
                 '<g class="bee-fly"><g>%s<path d="M25 53 L23 61 M35 53 L37 61" stroke="%s" stroke-width="2" stroke-linecap="round"/></g></g></g>'
                 % (bee_body('closed'), NAVY))
    # deux abeilles qui butinent autour de la ruche
    parts.append('<g class="ambient-bee"><g class="orbit-a"><g transform="translate(86 196) scale(.5)"><g class="bob">%s</g></g></g></g>' % bee_body())
    parts.append('<g class="ambient-bee"><g class="orbit-b"><g transform="translate(408 150) scale(.46)"><g class="bob">%s</g></g></g></g>' % bee_body())
    return ('<svg class="hive-scene" viewBox="0 0 520 500" role="img" %s>%s</svg>'
            % (bi_attr('aria-label', "La ruche KAME : des abeilles au travail devant chaque porte, une pour chaque outil",
                       'The KAME hive: bees at work in front of each door, one for each tool'), ''.join(parts)))


def presenter_bee(icon_key, extra='', antennae=True, cls='bee-presenter'):
    ant = ''
    if antennae:
        ant = ('<path d="M52 18 Q46 6 37 7" stroke="{n}" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="37" cy="7" r="3.6" fill="{n}"/>'
               '<path d="M68 18 Q74 6 83 7" stroke="{n}" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="83" cy="7" r="3.6" fill="{n}"/>').format(n=NAVY)
    return ('<svg class="%s" viewBox="0 0 120 150" aria-hidden="true" focusable="false"><g class="bob">'
            '<g transform="translate(36 56) rotate(-30)"><ellipse class="wing" cx="0" cy="-20" rx="17" ry="27"/></g>'
            '<g transform="translate(84 56) rotate(30)"><ellipse class="wing" cx="0" cy="-20" rx="17" ry="27"/></g>'
            '<ellipse cx="60" cy="92" rx="26" ry="31" fill="{g}" stroke="{n}" stroke-width="3"/>'
            '<path d="M38 84 Q60 94 82 84" stroke="{n}" stroke-width="9" fill="none"/>'
            '<path d="M40 104 Q60 114 80 104" stroke="{n}" stroke-width="9" fill="none"/>'
            '<path d="M55 121 L60 132 L65 121 Z" fill="{n}"/>'
            '<g class="arm arm-l"><path d="M38 80 L22 94" stroke="{n}" stroke-width="5" stroke-linecap="round"/><circle cx="22" cy="94" r="3.6" fill="{n}"/></g>'
            '<g class="arm arm-r"><path d="M82 80 L101 66" stroke="{n}" stroke-width="5" stroke-linecap="round"/><circle cx="101" cy="66" r="3.6" fill="{n}"/></g>'
            '<polygon points="69,70 64.5,77.8 55.5,77.8 51,70 55.5,62.2 64.5,62.2" fill="#FFFFFF" stroke="{n}" stroke-width="1.5"/>'
            '<g transform="translate(54 64) scale(.5)" fill="none" stroke="#0E7C75" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{icon}</g>'
            '<circle cx="60" cy="38" r="21" fill="{g}" stroke="{n}" stroke-width="3"/>'
            '<circle cx="52" cy="36" r="4" fill="{n}"/><circle cx="53.4" cy="34.6" r="1.3" fill="#fff"/>'
            '<circle cx="68" cy="36" r="4" fill="{n}"/><circle cx="69.4" cy="34.6" r="1.3" fill="#fff"/>'
            '<path d="M52 46 Q60 52 68 46" stroke="{n}" stroke-width="3" fill="none" stroke-linecap="round"/>'
            '{ant}{extra}</g></svg>').format(g=GOLD, n=NAVY, icon=ICONS[icon_key], ant=ant, extra=extra).replace('<svg class="%s"', '<svg class="%s"') % cls


P_HAT = ('<ellipse cx="60" cy="20" rx="31" ry="7.5" fill="#D9A15B" stroke="#9A5B3C" stroke-width="2"/>'
         '<path d="M43 20 Q45 3 60 3 Q75 3 77 20 Z" fill="#E7B66D" stroke="#9A5B3C" stroke-width="2"/>'
         '<path d="M44.5 16.5 Q60 13 75.5 16.5" stroke="#B8734F" stroke-width="4" fill="none"/>')
P_GLASSES = '<g fill="none" stroke="%s" stroke-width="2.4"><circle cx="52" cy="36" r="7"/><circle cx="68" cy="36" r="7"/><path d="M59 36 H61"/></g>' % NAVY
P_HEADSET = ('<path d="M40 38 Q40 15 60 15 Q80 15 80 38" stroke="{n}" stroke-width="3.5" fill="none"/>'
             '<rect x="35" y="33" width="8" height="12" rx="3" fill="#159E96" stroke="{n}" stroke-width="2"/>'
             '<rect x="77" y="33" width="8" height="12" rx="3" fill="#159E96" stroke="{n}" stroke-width="2"/>'
             '<path d="M39 45 Q42 54 52 53" stroke="{n}" stroke-width="2" fill="none"/>').format(n=NAVY)
P_BERET = ('<path d="M41 23 Q44 7 61 8 Q81 9 81 20 Q70 26 41 23 Z" fill="#B8734F" stroke="#9A5B3C" stroke-width="2"/>'
           '<circle cx="64" cy="7" r="2.6" fill="#9A5B3C"/>')
P_CAP = ('<path d="M38 18 L60 8 L82 18 L60 28 Z" fill="%s"/><path d="M47 22 V30 Q60 37 73 30 V22" fill="%s"/>'
         '<path d="M82 18 V31" stroke="#E8A93A" stroke-width="2"/><circle cx="82" cy="32" r="2.6" fill="#E8A93A"/>' % (NAVY, NAVY))
P_BOOK = ('<g transform="translate(103 58) rotate(-14)"><rect x="-11" y="-8" width="22" height="16" rx="2" fill="#FFFFFF" stroke="%s" stroke-width="2"/>'
          '<path d="M0 -8 V8" stroke="%s" stroke-width="1.6"/></g>' % (NAVY, NAVY))


# ---------------------------------------------------------------- données
TOOLS = [
    dict(key='id', name='KAME ID', kind=('Outil · ID numérique', 'Tool · Digital ID'),
         desc=("Notre outil d'<strong>ID numérique</strong> vérifie l'identité de vos clients en ligne, avec leur pièce d'identité et un selfie, sans qu'ils aient à se déplacer. Il est proposé aux entreprises membres pour identifier leurs propres clients.",
               "Our <strong>digital ID</strong> tool verifies your customers' identity online, using their ID document and a selfie, without them having to travel. Member businesses can use it to identify their own customers."),
         extra='', antennae=True),
    dict(key='check', name='KAME Check', kind=('Outil · RegTech', 'Tool · RegTech'),
         desc=("Notre outil <strong>RegTech</strong> contrôle la conformité de vos clients et de vos opérations : vérification d'identité (KYC) et lutte contre le blanchiment.",
               "Our <strong>RegTech</strong> tool checks the compliance of your customers and operations: identity verification (KYC) and anti-money laundering."),
         extra='', antennae=True),
    dict(key='garde', name='KAME Garde', kind=('Outil · Cybersécurité', 'Tool · Cybersecurity'),
         desc=("Notre outil de <strong>cybersécurité</strong> protège vos systèmes, vos données et vos transactions contre la fraude et le piratage.",
               "Our <strong>cybersecurity</strong> tool protects your systems, data and transactions against fraud and hacking."),
         extra=P_HEADSET, antennae=True),
    dict(key='registre', name='KAME Registre', kind=('Outil · Blockchain', 'Tool · Blockchain'),
         desc=("Grâce à la <strong>blockchain</strong>, vos dossiers et vos échanges restent traçables et vérifiables par chaque partie.",
               "Thanks to <strong>blockchain</strong>, your records and exchanges remain traceable and verifiable by every party."),
         extra='', antennae=True),
    dict(key='data', name='KAME Data', kind=('Outil · Data & Analytics', 'Tool · Data & Analytics'),
         desc=("Notre outil de <strong>Data &amp; Analytics</strong> vous donne des tableaux de bord clairs pour suivre votre activité et mieux décider.",
               "Our <strong>Data &amp; Analytics</strong> tool gives you clear dashboards to track your activity and make better decisions."),
         extra='', antennae=True),
    dict(key='score', name='KAME Score', kind=('Outil · Analyse de solvabilité', 'Tool · Creditworthiness analysis'),
         desc=("Notre outil d'<strong>analyse de solvabilité</strong> évalue la fiabilité d'une entreprise ou d'un commerçant à partir de ses documents et de son activité. Il est utile à une banque avant un prêt, ou à un investisseur avant d'investir.",
               "Our <strong>creditworthiness analysis</strong> tool assesses how reliable a business or merchant is, based on its documents and activity. It helps a bank before granting a loan, or an investor before investing."),
         extra=P_GLASSES, antennae=True),
    dict(key='agro', name='KAME Agro', kind=('Outil · AgriTech', 'Tool · AgriTech'),
         desc=("Notre outil <strong>AgriTech</strong> accompagne les entreprises et les commerçants du secteur agricole avec des outils numériques adaptés à leur activité.",
               "Our <strong>AgriTech</strong> tool supports businesses and merchants in the agricultural sector with digital tools suited to their activity."),
         extra=P_HAT, antennae=False),
    dict(key='design', name='KAME Design', kind=('Service · UX/UI', 'Service · UX/UI'),
         desc=("Notre service <strong>UX/UI</strong> aide les PayTech à rendre leurs plateformes plus simples, plus claires et plus agréables à utiliser.",
               "Our <strong>UX/UI</strong> service helps PayTechs make their platforms simpler, clearer and more pleasant to use."),
         extra=P_BERET, antennae=False),
]

PROFILES = [
    dict(key='partner', page='partenaire.html', name=('Partenaire', 'Partner'),
         short=('Vous travaillez avec nous pour créer, distribuer ou déployer des solutions.', 'You work with us to build, distribute or deploy solutions.')),
    dict(key='merchant', page='commercant.html', name=('Commerçant', 'Merchant'),
         short=('Vous vendez des produits ou des services : boutique, marché, artisanat.', 'You sell products or services: shop, market stall, crafts.')),
    dict(key='business', page='entreprise.html', name=('Entreprise', 'Business'),
         short=('Votre organisation utilise ou souhaite utiliser nos outils.', 'Your organisation uses or wants to use our tools.')),
    dict(key='investor', page='investisseur.html', name=('Investisseur', 'Investor'),
         short=('Vous souhaitez financer KAME GROUP ou l\'un de ses projets.', 'You want to fund KAME GROUP or one of its projects.')),
]

VALUES = [
    (('Confiance', 'Trust'), ('Construire des relations fiables et durables.', 'Building reliable, lasting relationships.')),
    (('Innovation', 'Innovation'), ('Créer des réponses utiles aux besoins réels.', 'Creating useful answers to real needs.')),
    (('Intégrité', 'Integrity'), ('Agir avec honnêteté et responsabilité.', 'Acting with honesty and responsibility.')),
    (('Collaboration', 'Collaboration'), ('Faire progresser les idées et les équipes ensemble.', 'Moving ideas and teams forward together.')),
]

# Menus de l'en-tête (mêmes liens dans le menu mobile et le pied de page)
NAV_TOOLS = [
    ('outils.html', 'grid', ('Outils KAME', 'KAME tools'), ('Identité, conformité, données, solvabilité', 'Identity, compliance, data, creditworthiness')),
    ('services.html', 'design', ('Services', 'Services'), ('Design, développement, intelligence artificielle', 'Design, development, artificial intelligence')),
    ('experts.html', 'users', ('Nos experts', 'Our experts'), ('Pour lire vos résultats et décider', 'To read your results and decide')),
]
NAV_GROUP = [
    ('a-propos.html', 'building', ('À propos', 'About us'), ('Qui nous sommes et ce qui nous anime', 'Who we are and what drives us')),
    ('processus.html', 'list', ('Notre processus', 'Our process'), ('Comment ça marche, paiements compris', 'How it works, payments included')),
    ('partenaires.html', 'partner', ('Nos partenaires', 'Our partners'), ('Banques, fintechs, experts et institutions', 'Banks, fintechs, experts and institutions')),
]


# ---------------------------------------------------------------- morceaux communs
def structured_data(lang):
    # « Carte d'identité » lue par Google : qui est KAME GROUP, où, son logo et son site
    en = lang == 'en'
    org = {
        '@type': 'Organization', '@id': SITE_URL + '/#organization', 'name': 'KAME GROUP',
        'alternateName': ['KAME', 'KAME GROUP Gabon', 'KAME GROUP Libreville'],
        'url': SITE_URL + '/',
        'logo': {'@type': 'ImageObject', 'url': SITE_URL + '/assets/img/apple-touch-icon.png', 'width': 180, 'height': 180},
        'image': SITE_URL + '/assets/img/og-image.jpg',
        'description': SEO['index.html'][3 if en else 2],
        'slogan': 'Secure and insightful solutions.' if en else 'Des solutions sûres et éclairées.',
        'foundingLocation': {'@type': 'Place', 'name': 'Libreville, Gabon'},
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Libreville', 'addressCountry': 'GA'},
        'areaServed': [{'@type': 'Country', 'name': 'Gabon'},
                       {'@type': 'Place', 'name': 'Central Africa (CEMAC)' if en else 'Afrique centrale (CEMAC)'}],
        'founder': {'@type': 'Person', 'name': 'Ndecie Boulandi', 'jobTitle': 'Founder and President' if en else 'Fondatrice et présidente'},
        'knowsAbout': (['Fintech', 'Digital identity (KYC)', 'Credit scoring', 'Business data', 'Blockchain', 'Cybersecurity', 'Investing in Gabon']
                       if en else ['Fintech', "Identité numérique (KYC)", 'Score de crédit', "Données d'entreprises", 'Blockchain',
                                   'Cybersécurité', 'Investir au Gabon']),
    }
    if SAME_AS:
        org['sameAs'] = SAME_AS
    if CONTACT_EMAIL:
        org['email'] = CONTACT_EMAIL
    graph = [org]
    if not en:
        # Nom du site affiché dans les résultats : à placer sur la page d'accueil principale
        graph.append({'@type': 'WebSite', '@id': SITE_URL + '/#website', 'name': 'KAME GROUP', 'alternateName': ['KAME', 'kamegroupe.com'],
                      'url': SITE_URL + '/', 'inLanguage': ['fr', 'en'], 'publisher': {'@id': SITE_URL + '/#organization'}})
    data = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1).replace('</', '<\\/')
    return '<script type="application/ld+json">\n%s\n</script>\n' % data


# Image d'aperçu propre à chaque page : titre de la page sur fond KAME (sinon l'image générale)
OG_CARDS = {
    'index.html': (('Relier la confiance entre investisseurs et entreprises', 'Connecting trust between investors and businesses'),
                   ('Fintech gabonaise : identité numérique, conformité, données et score de solvabilité.', 'Gabonese fintech: digital identity, compliance, data and creditworthiness scoring.')),
    'outils.html': (('Les outils KAME', 'The KAME tools'),
                    ('KAME ID, KAME Check, KAME Data, KAME Score, KAME Registre et KAME Agro.', 'KAME ID, KAME Check, KAME Data, KAME Score, KAME Registre and KAME Agro.')),
    'services.html': (('Nos services pour les entreprises', 'Our services for businesses'),
                      ('Design UX et UI, développement logiciel et intelligence artificielle.', 'UX and UI design, software development and artificial intelligence.')),
    'experts.html': (('Des experts pour lire vos résultats', 'Experts to read your results'),
                     ('Investissement, budget, organisation et conformité.', 'Investment, budget, organisation and compliance.')),
    'a-propos.html': (('À propos de KAME GROUP', 'About KAME GROUP'),
                      ('Une fintech gabonaise, basée à Libreville, qui relie investisseurs et entreprises.', 'A Gabonese fintech, based in Libreville, connecting investors and businesses.')),
    'processus.html': (('Notre processus', 'Our process'),
                       ('Comment ça marche, étape par étape, paiements compris.', 'How it works, step by step, payments included.')),
    'partenaires.html': (('Nos partenaires', 'Our partners'),
                         ('Banques, fintechs, experts et institutions au service de nos membres.', 'Banks, fintechs, experts and institutions serving our members.')),
    'valeurs.html': (('Nos valeurs', 'Our values'), ('Confiance, innovation, intégrité, collaboration.', 'Trust, innovation, integrity, collaboration.')),
    'talent.html': (('Travaillez avec nous', 'Work with us'),
                    ('Technologie, données, marketing, juridique et finance : envoyez-nous votre profil.', 'Technology, data, marketing, legal and finance: send us your profile.')),
    'contact.html': (('Contact us', 'Contact us'),
                     ('Devenir membre, demander une démonstration ou proposer un partenariat.', 'Become a member, request a demo or propose a partnership.')),
    'investisseur.html': (('Investir au Gabon en confiance', 'Invest in Gabon with confidence'),
                          ('Entreprises vérifiées, KAME Score et suivi clair de vos investissements.', 'Verified businesses, KAME Score and clear follow-up of your investments.')),
    'entreprise.html': (('Faites grandir votre entreprise', 'Grow your business'),
                        ('Des outils, des experts et des documents à jour pour rassurer vos financeurs.', 'Tools, experts and up-to-date documents to reassure your funders.')),
    'commercant.html': (('Espace commerçant', 'Merchant space'),
                        ('Vos ventes, vos crédits clients et votre identité numérique, au même endroit.', 'Your sales, customer credit and digital identity, in one place.')),
    'partenaire.html': (('Devenir partenaire', 'Become a partner'),
                        ('Proposez vos solutions aux membres de KAME GROUP.', 'Offer your solutions to KAME GROUP members.')),
    'formations.html': (('Former les talents de demain', "Training tomorrow's talent"),
                        ('Les formations KAME pour les équipes des entreprises membres.', "KAME training for member businesses' teams.")),
}


def og_path(fname, lang):
    if fname not in OG_CARDS:
        return 'assets/img/og-image.jpg'
    return 'assets/img/og/%s%s.jpg' % ('en-' if lang == 'en' else '', fname[:-5])


def build_og_images():
    # Une image 1200 × 630 par page et par langue, avec les polices et les couleurs du site
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import numpy as np
    fdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_assets', 'fonts')
    W, H = OG_SIZE
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip((xx / W) * 0.62 + (yy / H) * 0.38, 0, 1)
    t = t * t * (3 - 2 * t)  # dégradé adouci (et non linéaire)
    c0, c1 = np.array([11, 58, 64], np.float32), np.array([21, 158, 150], np.float32)
    bg = (c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None])
    glow = np.exp(-(((xx - W * 0.92) / 360) ** 2 + ((yy - H * 1.05) / 300) ** 2))[..., None]
    bg = bg * (1 - 0.35 * glow) + np.array([232, 169, 58], np.float32) * 0.35 * glow
    base = Image.fromarray(np.clip(bg, 0, 255).astype('uint8'), 'RGB')
    sym = Image.open(os.path.join(DIST, 'assets', 'img', 'kame-symbole.png')).convert('RGBA')
    def font(name, size):
        return ImageFont.truetype(os.path.join(fdir, name), size)
    def greedy(draw, text, fnt, width):
        # « KAME » reste collé au nom de l'outil qui suit (KAME Score, KAME ID…)
        words, lines, cur = [w.replace('\u00a0', ' ') for w in re.sub(r'KAME (?=[A-Z])', 'KAME\u00a0', text).split(' ') if w], [], ''
        for w in words:
            test = (cur + ' ' + w).strip()
            if draw.textlength(test, font=fnt) <= width:
                cur = test
            else:
                lines.append(cur); cur = w
        lines.append(cur)
        return lines
    def wrap(draw, text, fnt, width):
        # Lignes équilibrées : pas de mot seul sur la dernière ligne
        lines = greedy(draw, text, fnt, width)
        if len(lines) < 2:
            return lines
        lo, hi = width * 0.45, width
        while hi - lo > 4:
            mid = (lo + hi) / 2
            if len(greedy(draw, text, fnt, mid)) > len(lines): lo = mid
            else: hi = mid
        return greedy(draw, text, fnt, hi)
    os.makedirs(os.path.join(DIST, 'assets', 'img', 'og'), exist_ok=True)
    for fname, (title, sub) in OG_CARDS.items():
        for li, lang in enumerate(('fr', 'en')):
            im = base.copy(); d = ImageDraw.Draw(im)
            # Logo : symbole sur un carré blanc arrondi, puis le nom
            badge = Image.new('RGBA', (92, 92), (0, 0, 0, 0)); bd = ImageDraw.Draw(badge)
            bd.rounded_rectangle((0, 0, 91, 91), radius=22, fill=(255, 255, 255, 255))
            s_h = 64; s_w = int(sym.width * s_h / sym.height); sm = sym.resize((s_w, s_h), Image.LANCZOS)
            badge.alpha_composite(sm, ((92 - s_w) // 2, 14))
            im.paste(badge, (80, 72), badge)
            d.text((196, 98), 'KAME GROUP', font=font('cinzel-latin-700-normal.ttf', 36), fill=(255, 255, 255))
            # Titre (2 lignes au plus, la taille s'adapte)
            txt = title[li]
            for size in (70, 64, 58, 52, 46):
                ft = font('cinzel-latin-600-normal.ttf', size)
                lines = wrap(d, txt, ft, 1020)
                if len(lines) <= 2:
                    break
            y = 236 if len(lines) == 2 else 270
            for ln in lines:
                d.text((80, y), ln, font=ft, fill=(255, 255, 255)); y += int(size * 1.16)
            fs = font('lato-latin-400-normal.ttf', 30)
            for ln in wrap(d, sub[li], fs, 1000)[:2]:
                d.text((80, y + 14), ln, font=fs, fill=(214, 238, 235)); y += 42
            d.rectangle((80, 540, 160, 543), fill=(232, 169, 58))
            d.text((80, 556), 'kamegroupe.com', font=font('lato-latin-700-normal.ttf', 26), fill=(232, 169, 58))
            out = os.path.join(DIST, og_path(fname, lang))
            im.save(out, 'JPEG', quality=86, optimize=False, progressive=False)


def head(title_fr, title_en, desc_fr, fname='index.html', noindex=False, base=None):
    desc_en = desc_fr
    if fname in SEO:
        title_fr, title_en, desc_fr, desc_en = SEO[fname]
    lang = 'en' if MODE == 'en' else 'fr'
    title, desc = (title_en, desc_en) if lang == 'en' else (title_fr, desc_fr)
    url = page_url(fname, lang)
    extra = ''
    if base:
        extra += '<base href="%s">\n' % base
    if noindex:
        extra += '<meta name="robots" content="noindex">\n'
    else:
        extra += '<link rel="canonical" href="%s">\n' % url
        if MODE != 'bi':
            # La même page dans l'autre langue (hreflang)
            extra += ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (hl, page_url(fname, l))
                             for hl, l in (('fr', 'fr'), ('en', 'en'), ('x-default', 'fr')))
    if MODE == 'bi':
        extra += '<meta name="title-fr" content="%s">\n<meta name="title-en" content="%s">\n' % (attr(title_fr), attr(title_en))
    if fname == 'index.html' and MODE != 'bi':
        extra += structured_data(lang)
    tpl = ('<!DOCTYPE html>\n<html lang="{lang}"{fixed}>\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1">\n{extra}'
           '<title>{title}</title>\n'
           '<meta name="description" content="{desc}">\n<meta name="theme-color" content="#145B63">\n'
           '<meta property="og:type" content="website">\n<meta property="og:site_name" content="KAME GROUP">\n'
           '<meta property="og:locale" content="{loc}">\n<meta property="og:locale:alternate" content="{loc2}">\n'
           '<meta property="og:url" content="{url}">\n<meta property="og:title" content="{title}">\n'
           '<meta property="og:description" content="{desc}">\n'
           '<meta property="og:image" content="{site}/{ogimg}">\n<meta property="og:image:alt" content="{title}">\n'
           '<meta name="twitter:image" content="{site}/{ogimg}">\n'
           '<meta property="og:image:width" content="{ogw}">\n<meta property="og:image:height" content="{ogh}">\n'
           '<meta name="twitter:card" content="summary_large_image">\n'
           '<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">\n'
           '<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">\n'
           '<link rel="preload" href="assets/fonts/lato-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
           '<link rel="stylesheet" href="assets/css/style.css">\n'
           '<script src="assets/js/lang.js"></script>\n'
           '</head>\n')
    return tpl.format(lang=lang, fixed=' data-lang-fixed' if MODE != 'bi' else '', extra=extra, title=attr(title), desc=attr(desc),
                      url=url, site=SITE_URL, ogw=OG_SIZE[0], ogh=OG_SIZE[1], ogimg=og_path(fname, lang),
                      loc='en_US' if lang == 'en' else 'fr_FR', loc2='fr_FR' if lang == 'en' else 'en_US')


def brand(href):
    space = href.startswith('espace-membre')
    label = (bi_attr('aria-label', 'KAME GROUP, mon espace', 'KAME GROUP, my space') if space
             else bi_attr('aria-label', 'KAME GROUP, accueil', 'KAME GROUP, home'))
    return ('<a class="brand" href="%s" %s><span class="hex-badge"><img src="assets/img/kame-symbole.png" alt="" width="28" height="36"></span>'
            '<span class="brand-name">KAME GROUP</span></a>' % (href, label))


def lang_switch():
    # Plus de sélecteur FR/EN : la langue suit celle du navigateur (règle Netlify + lang.js)
    return ''
    if MODE in ('fr', 'en'):
        # Page publique : FR et EN mènent à la même page dans l'autre langue
        return ('<div class="lang-switch" role="group" aria-label="Langue / Language">'
                '<a href="%s" hreflang="fr" lang="fr"%s>FR</a><a href="%s" hreflang="en" lang="en"%s>EN</a></div>'
                % (local_href(CURRENT, 'fr'), ' aria-current="true"' if MODE == 'fr' else '',
                   local_href(CURRENT, 'en'), ' aria-current="true"' if MODE == 'en' else ''))
    return ('<div class="lang-switch" role="group" aria-label="Langue / Language">'
            '<button type="button" data-set-lang="fr" aria-pressed="true" lang="fr">FR</button>'
            '<button type="button" data-set-lang="en" aria-pressed="false" lang="en">EN</button></div>')


def nav_drop(uid, label, items):
    # Menu déroulant : chaque entrée a son icône, son titre, une ligne d'explication et une flèche
    links = ''.join(
        '<a class="np-link" href="%s"%s style="--i:%d"><span class="np-ic">%s</span><span class="np-txt"><strong>%s</strong><small>%s</small></span>'
        '<span class="np-chev">%s</span></a>'
        % (u, ' aria-current="page"' if u == CURRENT else '', i, icon(ic, 20, 1.9), T(*t), T(*d), icon('right', 16, 2.2))
        for i, (u, ic, t, d) in enumerate(items))
    active = ' is-active' if any(u == CURRENT for u, _, _, _ in items) else ''
    return ('<div class="nav-item" data-drop><button class="nav-link nav-trigger%s" type="button" aria-expanded="false" aria-controls="drop-%s">'
            '<span>%s</span><span class="chev">%s</span></button>'
            '<div class="nav-panel" id="drop-%s"><div class="np-inner">%s</div></div></div>'
            % (active, uid, T(*label), icon('chevron', 16, 2.2), uid, links))


def header(home, brand_href=None):
    h = home
    def link(href, fr, en, fname):
        return '<a class="nav-link" href="%s"%s>%s</a>' % (href, ' aria-current="page"' if CURRENT == fname else '', T(fr, en))
    nav = (link('%s#accueil' % h, 'Accueil', 'Home', 'index.html') +
           nav_drop('outils', ('Outils &amp; services', 'Tools &amp; services'), NAV_TOOLS) +
           nav_drop('groupe', ('Le groupe', 'The group'), NAV_GROUP) +
           link('valeurs.html', 'Nos valeurs', 'Our values', 'valeurs.html') +
           link('talent.html', 'Talent', 'Talent', 'talent.html'))
    return ('<header class="site-header"><div class="container header-inner">%s<div class="header-spacer"></div>'
            '<nav class="main-nav" %s>%s</nav>'
            '<div class="header-actions"><a class="link-login" href="connexion.html" data-guest>%s</a>'
            '<a class="link-login" href="espace-membre.html" data-member>%s</a>'
            '<a class="btn btn-header" href="contact.html">%s</a>'
            '<button class="menu-toggle" type="button" aria-controls="drawer" aria-expanded="false" %s>%s</button></div></div>'
            '<span class="scroll-progress" aria-hidden="true"></span></header>'
            % (brand(brand_href or h or '#accueil'), bi_attr('aria-label', 'Navigation principale', 'Main navigation'), nav,
               T('Se connecter', 'Log in'), T('Mon espace', 'My space'), T('Contact us', 'Contact us'),
               bi_attr('aria-label', 'Ouvrir le menu', 'Open the menu'), icon('menu', 24, 2)))


def member_header():
    # Banderole de l'espace membre : logo, recherche, notifications, langue et compte
    links = [
        ('#profil', 'user', 'Mon profil', 'My profile', ' data-inv-only'),
        ('#portefeuille', 'briefcase', 'Mon portefeuille', 'My portfolio', ' data-inv-only'),
        ('#e-entreprise', 'building', 'Mon entreprise', 'My business', ' data-biz-only data-biz-menu-label'),
        ('#e-garde', 'garde', 'Sécurité et équipe', 'Security and team', ' data-biz-only'),
        ('#c-vitrine', 'merchant', 'Ma vitrine', 'My shop window', ' data-com-only'),
        ('#c-securite', 'garde', 'Sécurité et aides', 'Security and helpers', ' data-com-only'),
        ('contact.html', 'help', 'Aide et support', 'Help &amp; support', ''),
        ('index.html', 'home', 'Voir le site KAME GROUP', 'Visit the KAME GROUP site', ''),
    ]
    menu = ('<div class="mh-menu-head"><span class="mh-avatar" data-initial>K</span><div><strong data-first-name></strong>'
            '<small data-email></small></div></div>'
            + ''.join('<a href="%s"%s>%s<span>%s</span></a>' % (u, extra, icon(ic, 19, 1.9), T(fr, en)) for u, ic, fr, en, extra in links)
            + '<div class="mh-spaces" data-other-spaces hidden></div>'
            + '<div class="mh-lang">%s</div>' % lang_switch()
            + '<button type="button" class="mh-logout" data-logout>%s<span>%s</span></button>' % (icon('logout', 19, 1.9), T('Se déconnecter', 'Log out')))
    return ('<header class="site-header member-header"><div class="container container-wide header-inner">%s'
            '<form class="mh-search" role="search" data-inv-only><label class="sr-only" for="mh-q">%s</label>%s'
            '<input id="mh-q" type="search" autocomplete="off" %s></form>'
            '<div class="mh-actions"><div class="mh-lang-top">%s</div>'
            '<div class="mh-pop" data-space-only><button type="button" class="mh-icon-btn mh-bell" aria-expanded="false" aria-controls="mh-notifs" %s>'
            '%s<span class="mh-count" data-notif-count hidden></span></button><div class="mh-panel mh-notifs" id="mh-notifs" hidden></div></div>'
            '<div class="mh-pop"><button type="button" class="mh-me" aria-expanded="false" aria-controls="mh-menu">'
            '<span class="mh-avatar" data-initial>K</span><span class="mh-who"><strong data-first-name></strong><small data-role-label></small></span>%s</button>'
            '<div class="mh-panel mh-menu" id="mh-menu" hidden>%s</div></div></div></div>%s</header>'
            % (brand('espace-membre.html'), T('Rechercher', 'Search'), icon('search', 20, 2),
               bi_attr('placeholder', 'Rechercher une entreprise, un secteur, une ville…', 'Search a company, a sector, a city…'),
               lang_switch(), bi_attr('aria-label', 'Notifications', 'Notifications'), icon('bell', 22, 1.9),
               icon('chevron', 18, 2), menu, header_edge()))


def drawer(home, brand_href=None):
    h = home
    def a(u, ic, t, extra=''):
        return '<a href="%s"%s%s>%s<span>%s</span></a>' % (u, ' aria-current="page"' if u == CURRENT else '', extra, icon(ic, 20, 1.9), T(*t))
    groups = [
        ('', a('%s#accueil' % h, 'home', ('Accueil', 'Home'))),
        (T('Outils &amp; services', 'Tools &amp; services'), ''.join(a(u, ic, t) for u, ic, t, _ in NAV_TOOLS)),
        (T('Le groupe', 'The group'), ''.join(a(u, ic, t) for u, ic, t, _ in NAV_GROUP)
         + a('valeurs.html', 'heart', ('Nos valeurs', 'Our values')) + a('talent.html', 'star', ('Talent', 'Talent'))
         + a('formations.html', 'book', ('Formations', 'Training'))),
    ]
    nav = ''.join('<div class="drawer-group">%s%s</div>' % (('<p class="drawer-title">%s</p>' % g) if g else '', links) for g, links in groups)
    nav += ('<div class="drawer-group" data-guest><p class="drawer-title">%s</p>%s</div>'
            % (T('Devenir membre', 'Become a member'), ''.join(a(p['page'], p['key'], p['name']) for p in PROFILES)))
    return ('<div class="drawer-backdrop"></div><aside id="drawer" class="drawer" aria-hidden="true" %s>'
            '<div class="drawer-head">%s<button class="drawer-close" type="button" %s>%s</button></div>'
            '<nav %s>%s</nav><div class="drawer-foot">%s<a class="btn btn-outline" href="connexion.html" data-guest>%s</a>'
            '<a class="btn btn-outline" href="espace-membre.html" data-member>%s</a>'
            '<a class="btn btn-primary" href="contact.html">%s</a></div></aside>'
            % (bi_attr('aria-label', 'Menu', 'Menu'), brand(brand_href or h or '#accueil'), bi_attr('aria-label', 'Fermer le menu', 'Close the menu'),
               icon('close', 24, 2), bi_attr('aria-label', 'Menu du site', 'Site menu'), nav, lang_switch(),
               T('Se connecter', 'Log in'), T('Mon espace', 'My space'), T('Contact us', 'Contact us')))


def honey():
    left = [(4, 5, .92), (13, 3.5, .58), (21, 3, .32)]
    right = [(5, 4.5, .78), (14, 3, .45), (22, 3.5, .64)]
    def side(cls, drips):
        return '<div class="honey %s" aria-hidden="true">%s</div>' % (cls, ''.join(
            '<span class="drip" style="--x:%spx;--w:%spx;--len:%s"></span>' % d for d in drips))
    return side('honey-left', left) + side('honey-right', right)


def contact_lines(cls='info-line'):
    out = ['<p class="%s">%s<span>%s</span></p>' % (cls, icon('pin', 22), CITY)]
    if CONTACT_EMAIL:
        out.append('<p class="%s">%s<a href="mailto:%s">%s</a></p>' % (cls, icon('mail', 22), CONTACT_EMAIL, CONTACT_EMAIL))
    if CONTACT_PHONE:
        out.append('<p class="%s">%s<a href="tel:%s">%s</a></p>' % (cls, icon('phone', 22), CONTACT_PHONE.replace(' ', ''), CONTACT_PHONE))
    return ''.join(out)


def footer(home, brand_href=None):
    h = home
    def col(title, links):
        return '<nav class="footer-links" %s><p class="footer-title">%s</p>%s</nav>' % (
            bi_attr('aria-label', title[0], title[1]), T(*title), ''.join('<a href="%s"%s>%s</a>' % (u, extra, T(*t)) for u, t, extra in links))
    tools = [(u, t, '') for u, _, t, _ in NAV_TOOLS] + [('formations.html', ('Formations', 'Training'), '')]
    group = [(u, t, '') for u, _, t, _ in NAV_GROUP] + [('valeurs.html', ('Nos valeurs', 'Our values'), ''), ('talent.html', ('Talent', 'Talent'), '')]
    members = [(p['page'], p['name'], '') for p in PROFILES] + [('connexion.html', ('Se connecter', 'Log in'), ' data-guest'),
                                                               ('espace-membre.html', ('Mon espace', 'My space'), ' data-member')]
    contact = '<span>%s</span>' % CITY
    if CONTACT_EMAIL:
        contact += '<a href="mailto:%s">%s</a>' % (CONTACT_EMAIL, CONTACT_EMAIL)
    if CONTACT_PHONE:
        contact += '<a href="tel:%s">%s</a>' % (CONTACT_PHONE.replace(' ', ''), CONTACT_PHONE)
    contact += '<a class="footer-cta" href="contact.html">%s %s</a>' % (T('Contact us', 'Contact us'), icon('arrow', 16, 2))
    return ('<footer class="site-footer"><div class="footer-glow" aria-hidden="true"></div><div class="container footer-inner"><div class="footer-grid">'
            '<div class="footer-brand">%s<p class="slogan">%s</p><p class="small">%s</p></div>%s%s%s'
            '<div class="footer-links"><p class="footer-title">Contact</p>%s</div></div>'
            '<div class="footer-bottom"><span>%s</span>%s</div></div></footer>'
            % (brand(brand_href or h or '#accueil'), T('Des solutions sûres et éclairées.', 'Secure and insightful solutions.'),
               T('Fintech gabonaise qui relie la confiance entre investisseurs et entreprises.', 'Gabonese fintech connecting trust between investors and businesses.'),
               col(('Outils &amp; services', 'Tools &amp; services'), tools), col(('Le groupe', 'The group'), group),
               col(('Espace membre', 'Member area'), members), contact,
               T('© 2026 KAME GROUP. Tous droits réservés.', '© 2026 KAME GROUP. All rights reserved.'), legal_links()))


def localize_en(html):
    # Version anglaise (dossier /en/) : les fichiers communs et les pages de l'application restent à la racine du site
    html = re.sub(r'(\s(?:href|src|action|srcset)=")(?=assets/|connexion\.html|espace-membre\.html|merci\.html)', r'\1/', html)
    return html.replace('url(assets/', 'url(/assets/')


def page(fname, title_fr, title_en, desc_fr, main, home='index.html', noindex=False, base=None, brand_href=None, member=False, scripts=''):
    global CURRENT
    CURRENT = fname
    body = ('<body%s>\n<a class="skip-link" href="#contenu">%s</a>\n%s\n%s\n%s\n<main id="contenu">\n%s\n</main>\n%s\n'
            '%s<script src="assets/js/auth.js" defer></script>\n<script src="assets/js/main.js" defer></script>\n'
            '<script src="assets/js/fx.js" defer></script>\n<script src="assets/js/consent.js" defer></script>\n</body>\n</html>\n'
            % ('' if member else ' class="pub"', T('Aller au contenu', 'Skip to content'), member_header() if member else header(home, brand_href),
               '' if member else drawer(home, brand_href), honey() if member else '', main, footer(home, brand_href), scripts))
    html = head(title_fr, title_en, desc_fr, fname, noindex, base) + body
    out = DIST
    if MODE == 'en':
        html = localize_en(html)
        out = os.path.join(DIST, 'en')
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, fname), 'w', encoding='utf-8') as f:
        f.write(html)


def section_head(title, lead=None, eyebrow=None, h='h2'):
    out = '<div class="section-head" data-reveal>'
    if eyebrow:
        out += '<p class="eyebrow">%s</p>' % T(*eyebrow)
    out += '<%s class="title h2">%s</%s><span class="bar" aria-hidden="true"></span>' % (h, T(*title), h)
    if lead:
        out += '<p class="lead">%s</p>' % T(*lead)
    return out + '</div>'


def profile_card(p, delay=0):
    return ('<a class="profile-card hc" data-hc="8" href="%s" data-reveal data-delay="%d">%s<div class="hc-content">'
            '<span class="hex-icon">%s</span><h3>%s</h3><p>%s</p><span class="card-link">%s %s</span></div></a>'
            % (p['page'], delay, hc_shape(), icon(p['key'], 26), T(*p['name']), T(*p['short']), T('Découvrir', 'Learn more'), icon('arrow', 18, 2)))


# ---------------------------------------------------------------- formulaires (Netlify Forms)
class Form:
    def __init__(self, name):
        self.name = name

    def fid(self, n):
        return 'f-%s-%s' % (self.name, n)

    def inp(self, n, fr, en, typ='text', req=False, ac=None, ph=None):
        a = ' autocomplete="%s"' % ac if ac else ''
        p = ' ' + bi_attr('placeholder', ph[0], ph[1]) if ph else ''
        return ('<div class="field"><label for="%s">%s%s</label><input id="%s" type="%s" name="%s"%s%s%s></div>'
                % (self.fid(n), T(fr, en), ' <span class="req" aria-hidden="true">*</span>' if req else '', self.fid(n), typ, n,
                   ' required' if req else '', a, p))

    def area(self, n, fr, en, req=False, ph=None):
        p = ' ' + bi_attr('placeholder', ph[0], ph[1]) if ph else ''
        return ('<div class="field"><label for="%s">%s%s</label><textarea id="%s" name="%s"%s%s></textarea></div>'
                % (self.fid(n), T(fr, en), ' <span class="req" aria-hidden="true">*</span>' if req else '', self.fid(n), n, ' required' if req else '', p))

    def sel(self, n, fr, en, options, req=False, show_when=None):
        opts = opt('', 'Choisir…', 'Choose…') + ''.join(opt(v, ofr, oen) for v, ofr, oen in options)
        sw = ' data-show-when="%s"' % show_when if show_when else ''
        return ('<div class="field"%s><label for="%s">%s%s</label><select id="%s" name="%s"%s>%s</select></div>'
                % (sw, self.fid(n), T(fr, en), ' <span class="req" aria-hidden="true">*</span>' if req else '', self.fid(n), n, ' required' if req else '', opts))

    def group(self, n, fr, en, options, typ='radio', req=False):
        items = ''
        for i, (v, ofr, oen) in enumerate(options):
            r = ' required' if (req and typ == 'radio' and i == 0) else ''
            items += '<label class="check"><input type="%s" name="%s" value="%s"%s> <span>%s</span></label>' % (typ, n, attr(v), r, T(ofr, oen))
        return ('<fieldset class="field"><legend>%s%s</legend><div class="choices">%s</div></fieldset>'
                % (T(fr, en), ' <span class="req" aria-hidden="true">*</span>' if req else '', items))

    def check(self, n, fr, en):
        return '<label class="check"><input type="checkbox" name="%s" value="oui"> <span>%s</span></label>' % (n, T(fr, en))

    def row(self, *fields):
        return '<div class="form-row">%s</div>' % ''.join(fields)

    def wrap(self, inner, submit=('Envoyer ma demande', 'Send my request'), note=None):
        n = '<p class="form-note">%s</p>' % T(*note) if note else ''
        return ('<form class="form" name="{name}" method="POST" action="merci.html" data-netlify="true" netlify-honeypot="bot-field" data-form>'
                '<input type="hidden" name="form-name" value="{name}"><input type="hidden" name="langue" value="{lang}">'
                '<p class="hp" aria-hidden="true"><label>Ne pas remplir <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
                '<p class="form-req">{req}</p>{inner}{note}<label class="check"><input type="checkbox" name="consentement" value="oui" required> <span>{consent}</span></label>'
                '<div><button class="btn btn-primary" type="submit">{submit}</button></div>'
                '<p class="form-status" role="status" tabindex="-1">{status}</p></form>').format(
            name=self.name, inner=inner, note=n, lang='en' if MODE == 'en' else 'fr',
            req=T('Les champs marqués <span class="req">*</span> sont obligatoires.', 'Fields marked <span class="req">*</span> are required.'),
            consent=T("J'accepte que KAME GROUP utilise ces informations pour répondre à ma demande, comme l'explique sa "
                      '<a href="confidentialite.html" target="_blank" rel="noopener">politique de confidentialité</a>.',
                      'I agree that KAME GROUP may use this information to respond to my request, as explained in its '
                      '<a href="confidentialite.html" target="_blank" rel="noopener">privacy policy</a>.'),
            submit=T(*submit),
            status=T("Aperçu : l'envoi fonctionnera une fois le site en ligne sur Netlify.", 'Preview: sending will work once the site is live on Netlify.'))


DOCS_NOTE = ("Les justificatifs (pièce d'identité, documents de l'entreprise) vous seront demandés plus tard, de façon sécurisée. N'envoyez aucun document par ce formulaire.",
             'Supporting documents (ID, company documents) will be requested later, securely. Please do not send any document through this form.')

AGRI_CHOICES = [('oui', 'Oui', 'Yes'), ('non', 'Non', 'No')]
AGRI_TYPES = [('culture', 'Culture', 'Crop farming'), ('elevage', 'Élevage', 'Livestock'), ('transformation', 'Transformation', 'Processing'),
              ('vente', 'Vente de produits agricoles', 'Selling farm products'), ('autre', 'Autre', 'Other')]


# ---------------------------------------------------------------- page d'accueil
def kinetic(fr, en):
    # Titre qui se dévoile mot par mot au chargement (le texte reste lisible sans animation)
    def wrap(txt):
        return ' '.join('<span class="kw"><span style="--i:%d">%s</span></span>' % (i, w) for i, w in enumerate(txt.split(' ')))
    return T(wrap(fr), wrap(en)) if MODE != 'fr' else wrap(fr_typo(fr))


# Notre constat (accueil) : le problème raconté sans écrire « Problématique »
CONSTAT_HOME = dict(
    eyebrow=('Notre constat', 'What we have seen'),
    statement=('Nous avons constaté que la confiance manque entre ceux qui financent et ceux qui entreprennent.',
               'We have seen that trust is missing between those who fund and those who build.'),
    text=("C'est pour rétablir cette confiance que nous avons créé KAME GROUP.", 'We created KAME GROUP to restore that trust.'),
    items=[
        ('eye', ('Des entreprises difficiles à évaluer', 'Businesses that are hard to assess'),
         ("Une grande partie de l'économie gabonaise fonctionne hors des circuits formels. Les entreprises y créent l'emploi, mais restent difficiles à évaluer de l'extérieur.",
          'A large part of the Gabonese economy works outside formal channels. Businesses there create jobs, yet they are hard to assess from the outside.')),
        ('shield', ('Des financeurs qui hésitent', 'Funders who hesitate'),
         ("Sans informations fiables, les investisseurs, d'ici ou d'ailleurs, ne savent pas à qui faire confiance, et les banques hésitent à financer.",
          'Without reliable information, investors, local or foreign, do not know whom to trust, and banks hesitate to lend.')),
        ('agro', ('Des acteurs peu accompagnés', 'Players left without support'),
         ("Agriculteurs, commerçants et petites entreprises manquent d'outils et d'experts pour structurer leur activité et la faire grandir.",
          'Farmers, merchants and small businesses lack the tools and experts to structure their activity and grow it.')),
    ])

AUDIENCES = [
    dict(key='investor', href='investisseur.html', who=('Investisseurs', 'Investors'), title=('Investissez en confiance', 'Invest with confidence'),
         text=('Consultez des entreprises évaluées avec KAME Score et KAME Check, puis suivez leur évolution depuis votre espace.',
               'Review businesses assessed with KAME Score and KAME Check, then follow how they grow from your space.')),
    dict(key='business', href='entreprise.html', who=('Entreprises', 'Businesses'), title=('Devenez finançable', 'Become fundable'),
         text=("Mettez de l'ordre dans vos finances, vos documents et votre conformité avec nos outils et nos experts, puis présentez-vous aux bons financeurs.",
               'Get your finances, documents and compliance in order with our tools and experts, then meet the right funders.')),
    dict(key='merchant', href='commercant.html', who=('Commerçants et particuliers', 'Merchants and individuals'), title=('Simplifiez votre quotidien', 'Simplify your day-to-day'),
         text=('Vos ventes, vos crédits clients et votre identité numérique, réunis dans un espace simple.',
               'Your sales, customer credit and digital identity, together in one simple space.')),
    dict(key='agro', href='outils.html#kame-agro', who=('Agriculteurs', 'Farmers'), title=('Faites grandir votre exploitation', 'Grow your farm'),
         text=("KAME Agro vous aide à suivre votre production, vos stocks et vos ventes, même si vous êtes peu à l'aise avec la technologie.",
               'KAME Agro helps you track your production, stock and sales, even if you are not comfortable with technology.')),
    dict(key='partner', href='partenaires.html', who=('Partenaires et experts', 'Partners and experts'), title=('Rejoignez notre réseau', 'Join our network'),
         text=('Banques, fintechs, experts et institutions : proposez vos solutions à nos membres.',
               'Banks, fintechs, experts and institutions: offer your solutions to our members.')),
]


def constat_section(c, sid='constat'):
    items = ''.join('<li class="cs-item" data-reveal><span class="cs-ic">%s</span><div><h3>%s</h3><p>%s</p></div></li>'
                    % (icon(ic, 24), T(*t), T(*d)) for ic, t, d in c['items'])
    return ('<section class="section constat" id="%s"><div class="container cs-grid">'
            '<div class="cs-left"><div class="cs-sticky" data-reveal><p class="eyebrow">%s</p><h2 class="cs-statement" data-lit>%s</h2>'
            '<span class="bar" aria-hidden="true"></span><p class="cs-text">%s</p></div></div>'
            '<ol class="cs-list" data-progress>%s</ol></div></section>'
            % (sid, T(*c['eyebrow']), T(*c['statement']), T(*c['text']), items))


def solutions_section():
    cards = ''.join(
        '<a class="sol-card sol-%s spot" href="%s" data-reveal data-delay="%d"><span class="sol-ic">%s</span><span class="sol-who">%s</span>'
        '<h3>%s</h3><p>%s</p><span class="sol-link">%s %s</span></a>'
        % (a['key'], a['href'], i % 3, icon(a['key'], 26), T(*a['who']), T(*a['title']), T(*a['text']), T('Découvrir', 'Learn more'), icon('arrow', 18, 2))
        for i, a in enumerate(AUDIENCES))
    return ('<section class="section solutions" id="solutions"><div class="container">%s<div class="sol-grid">%s</div>'
            '<p class="sol-note" data-reveal>%s<span data-guest> %s <a href="connexion.html">%s</a></span></p></div></section>'
            % (section_head(('Une solution pour chacun', 'A solution for everyone'),
                            ("KAME GROUP rétablit cette confiance en donnant à chacun les outils et l'accompagnement dont il a besoin. Choisissez votre profil.",
                             'KAME GROUP restores that trust by giving everyone the tools and support they need. Choose your profile.'),
                            ('Notre réponse', 'Our answer')),
               cards, T("Notre équipe vérifie chaque inscription avant d'ouvrir votre espace.", 'Our team reviews every registration before opening your space.'),
               T('Déjà membre ?', 'Already a member?'), T('Se connecter', 'Log in')))


def cta_band(title, lead, buttons):
    return ('<section class="cta-band"><div class="cta-glow" aria-hidden="true"></div><div class="container cta-inner"><div data-reveal>'
            '<h2 class="title h2">%s</h2><p>%s</p></div><div class="cta-actions" data-reveal data-delay="1">%s</div></div></section>'
            % (T(*title), T(*lead), buttons))


def tools_switch():
    # Liste des outils à gauche, détail à droite ; sur téléphone, la liste devient une rangée d'onglets
    by_key = {t['key']: t for t in TOOL_PAGE}
    tabs_html, panels = '', ''
    for i, t in enumerate(TOOLS):
        page_t = by_key.get(t['key'])
        kind_short = tuple(k.split(' · ', 1)[-1] for k in t['kind'])
        sel = 'true' if i == 0 else 'false'
        tabs_html += ('<button class="tsw-tab" role="tab" type="button" id="tool-tab-%s" aria-controls="tool-panel-%s" aria-selected="%s" tabindex="%s">'
                      '<span class="tsw-ic">%s</span><span class="tsw-txt"><strong>%s</strong><small>%s</small></span></button>'
                      % (t['key'], t['key'], sel, '0' if i == 0 else '-1', icon(t['key'], 20, 1.9), t['name'], T(*kind_short)))
        pts = ''
        if page_t:
            pts = '<ul class="tsw-points">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (icon('check', 18, 2.2), T(*pt)) for pt in page_t['points'][:3])
        if t['key'] == 'design':
            actions = ('<a class="btn btn-primary" href="services.html#ux-ui">%s</a><a class="btn btn-outline" href="contact.html">%s</a>'
                       % (T('Voir nos services', 'See our services'), T('Parlons de votre plateforme', "Let's talk about your platform")))
        else:
            actions = (('<a class="btn btn-primary" href="outils.html#%s">%s</a>' % (page_t['anchor'], T('Voir le détail', 'See details')) if page_t else '') +
                       '<a class="btn btn-outline" href="entreprise.html#demande">%s</a>' % T('Demander une démonstration', 'Request a demo'))
        status = ('<span class="pill-soon">%s</span>' % T(*page_t['status'])) if page_t and page_t.get('status') else ''
        panels += ('<div class="tsw-panel" role="tabpanel" id="tool-panel-%s" aria-labelledby="tool-tab-%s" tabindex="0">'
                   '<div class="tsw-head"><span class="tsw-big">%s</span><div><p class="tsw-kind">%s</p><h3 class="tsw-name">%s</h3></div>%s</div>'
                   '<p class="tsw-desc">%s</p>%s<div class="tsw-actions">%s</div></div>'
                   % (t['key'], t['key'], icon(t['key'], 30), T(*t['kind']), t['name'], status, T(*t['desc']), pts, actions))
    return ('<div class="tsw" data-tabs><div class="tsw-list" role="tablist" aria-orientation="vertical" %s>'
            '<span class="tab-ink" aria-hidden="true"></span>%s</div><div class="tsw-panels">%s</div></div>'
            % (bi_attr('aria-label', 'Nos outils et services', 'Our tools and services'), tabs_html, panels))


def index_page():
    main = '''
<section class="hero" id="accueil">
  <div class="container hero-inner">
    <div class="hero-text">
      <h1 class="hero-title"><span class="hero-kicker">%(kicker)s</span><span class="hero-slogan">%(h1)s</span></h1>
      <p class="lead">%(lead)s</p>
      <div class="hero-actions"><a class="btn btn-light" href="#solutions" data-guest>%(cta1)s</a><a class="btn btn-outline-light" href="entreprise.html#demande">%(cta2)s</a></div>
    </div>
  </div>
  <a class="scroll-cue" href="#constat" %(cue)s><span></span></a>
</section>

%(constat)s
%(solutions)s
<section class="section tools" id="outils">
  <div class="container">
    %(tools_head)s
    %(switch)s
  </div>
</section>

%(band)s
''' % dict(
        kicker=T('KAME GROUP, la fintech gabonaise qui rend les entreprises fiables et finançables',
                 'KAME GROUP, the Gabonese fintech making businesses trustworthy and fundable'),
        h1=kinetic('Relier la confiance entre investisseurs et entreprises.', 'Connecting trust between investors and businesses.'),
        lead=T('KAME GROUP aide chaque entreprise, au Gabon comme ailleurs, à grandir avec des outils fiables, des experts et des documents à jour. Et il ouvre aux investisseurs de tous pays un cadre clair pour investir dans les entreprises qui en ont besoin.',
               'KAME GROUP helps every business, in Gabon and beyond, grow with reliable tools, experts and up-to-date documents. It also gives investors from any country a clear framework to invest in the businesses that need them.'),
        cta1=T('Devenir membre', 'Become a member'), cta2=T('Demander une démonstration', 'Request a demo'),
        cue=bi_attr('aria-label', 'Découvrir la suite', 'Scroll to discover more'),
        constat=constat_section(CONSTAT_HOME), solutions=solutions_section(),
        tools_head=section_head(('Nos outils et services', 'Our tools &amp; services'),
                                ('Des outils pour identifier, vérifier, sécuriser et faire grandir les activités de nos membres. Certains sont encore en construction : chaque lancement sera annoncé.',
                                 "Tools to identify, verify, secure and grow our members' activities. Some are still under construction: each launch will be announced."),
                                ('Ce que nous proposons', 'What we offer')),
        switch=tools_switch(),
        band=cta_band(('Prêt à grandir avec KAME GROUP ?', 'Ready to grow with KAME GROUP?'),
                      ('Rejoignez la communauté, ou demandez une démonstration pour votre entreprise.', 'Join the community, or request a demo for your business.'),
                      '<a class="btn btn-light" href="#solutions" data-guest>%s</a><a class="btn btn-honey" href="entreprise.html#demande">%s</a>'
                      % (T('Devenir membre', 'Become a member'), T('Demander une démonstration', 'Request a demo'))),
    )
    page('index.html', 'KAME GROUP | Des solutions sûres et éclairées', 'KAME GROUP | Secure and insightful solutions',
         'KAME GROUP relie investisseurs et entreprises au Gabon et ailleurs. Outils de données, d\'identité numérique, de conformité et d\'analyse de solvabilité pour investir et grandir en confiance.',
         main, home='')


# ---------------------------------------------------------------- pages intérieures
ORBIT = {
    'grid': ('grid', ['id', 'score', 'data']), 'design': ('design', ['code', 'mobile', 'bulb']),
    'partner': ('partner', ['link', 'shield', 'users']), 'investor': ('investor', ['score', 'trend', 'shield']),
    'business': ('business', ['file', 'check', 'data']), 'merchant': ('merchant', ['cart', 'receipt', 'mobile']),
    'book': ('book', ['star', 'users', 'check']), 'check': ('check', ['shield', 'star', 'ok']),
    'garde': ('garde', ['lock', 'shield', 'eye']), 'pay': ('pay', ['coins', 'receipt', 'shield']),
    'file': ('file', ['check', 'lock', 'info']), 'users': ('users', ['chat', 'star', 'link']),
    'list': ('list', ['investor', 'business', 'pay']), 'chat': ('chat', ['mail', 'phone', 'pin']),
    'heart': ('heart', ['shield', 'star', 'partner']), 'talent': ('users', ['bulb', 'code', 'star']),
    'experts': ('users', ['data', 'pie', 'check']), 'brand': ('brand', ['shield', 'data', 'partner']),
}


def profile_visual(icon_key, bee_icon=None, extra='', antennae=True):
    core, sats = ORBIT.get(icon_key, (icon_key if icon_key in ICONS else 'star', ['shield', 'data', 'star']))
    core_html = ('<img src="assets/img/kame-symbole.png" alt="" width="64" height="82">' if core == 'brand' else icon(core, 48, 1.6))
    return ('<div class="gv" aria-hidden="true"><span class="gv-halo"></span><span class="gv-ring"></span><span class="gv-ring r2"></span>'
            '<div class="gv-orbit">%s</div><div class="gv-core">%s</div></div>'
            % (''.join('<span class="gv-sat s%d">%s</span>' % (i + 1, icon(k, 22, 1.9)) for i, k in enumerate(sats)), core_html))


def presenter_inner(icon_key, extra='', antennae=True):
    s = presenter_bee(icon_key, extra, antennae)
    start = s.index('>') + 1
    return s[start:-len('</svg>')]


def page_hero(crumb, eyebrow, h1, lead, cta, visual):
    return ('<section class="page-hero" id="accueil"><div class="ph-deco" aria-hidden="true"><span class="ph-orb o1"></span>'
            '<span class="ph-orb o2"></span><span class="ph-grid"></span></div>'
            '<div class="container page-hero-inner"><div class="page-hero-text">'
            '<p class="breadcrumb"><a href="index.html">%s</a><span class="sep" aria-hidden="true">/</span><span>%s</span></p>'
            '<p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p>%s</div>'
            '<div class="page-hero-visual">%s</div></div></section>'
            % (T('Accueil', 'Home'), crumb, eyebrow, h1, lead, ('<div class="hero-actions">%s</div>' % cta) if cta else '', visual))


def compact_hero(eyebrow, h1):
    # Bandeau fin (espace membre) : le tableau de bord apparaît tout de suite
    return ('<section class="page-hero page-hero-compact" id="accueil"><div class="hex-pattern" aria-hidden="true"></div>'
            '<div class="container page-hero-inner"><div class="page-hero-text"><p class="eyebrow">%s</p><h1>%s</h1></div></div>%s</section>'
            % (eyebrow, h1, edge_svg(20, 'down')))


def features(items, s=10):
    return '<div class="features">%s</div>' % ''.join(
        '<div class="feature hc" data-hc="%d" data-reveal data-delay="%d">%s<div class="hc-content"><span class="hex-icon">%s</span><h3>%s</h3><p>%s</p></div></div>'
        % (s, i % 4, hc_shape(), icon(k, 26), T(*t), T(*d)) for i, (k, t, d) in enumerate(items))


def steps(items):
    return '<div class="steps">%s</div>' % ''.join(
        '<div class="step" data-reveal data-delay="%d"><span class="step-num">%d</span><h3>%s</h3><p>%s</p></div>'
        % (i % 4, i + 1, T(*t), T(*d)) for i, (t, d) in enumerate(items))


def other_profiles(current):
    return ('<div class="other-profiles">%s</div>' % ''.join(
        '<a class="btn btn-outline btn-sm" href="%s">%s</a>' % (p['page'], T(*p['name'])) for p in PROFILES if p['page'] != current))


def form_section(form_html, title=('Faire ma demande', 'Send my request'), lead=None, eyebrow=('Devenir membre', 'Become a member')):
    return ('<section class="section bg-tint" id="demande"><div class="container"><div class="two-col">'
            '<div data-reveal><p class="eyebrow">%s</p><h2 class="title h2">%s</h2><span class="bar" aria-hidden="true" style="margin:18px 0"></span><p class="lead">%s</p></div>'
            '<div class="form-card" data-reveal data-delay="1">%s</div></div></div></section>'
            % (T(*eyebrow), T(*title), T(*(lead or ("Remplissez ce formulaire : notre équipe vérifie chaque demande et vous recontacte rapidement.",
                                                                                   'Fill in this form: our team reviews every request and will get back to you soon.'))), form_html))


ROLE_OF = {'partner': 'partenaire', 'merchant': 'commercant', 'business': 'entreprise', 'investor': 'investisseur'}
ACCOUNT_STEP = (('Votre compte', 'Your account'),
                ('Vous créez votre compte, avec votre e-mail ou votre compte Google.', 'You create your account, by email or with your Google account.'))


def profile_by_key(key):
    return next(p for p in PROFILES if p['key'] == key)


def account_section(key):
    p = profile_by_key(key)
    points = [
        ('check', ('Avec votre e-mail ou votre compte Google', 'With your email or your Google account')),
        ('garde', ("Chaque compte est vérifié par l'équipe KAME", 'Every account is checked by the KAME team')),
        ('id', ('Votre identifiant KAME et vos outils, dans votre espace', 'Your KAME member ID and your tools, in your space')),
    ]
    li = ''.join('<li><span class="hex-icon">%s</span><span>%s</span></li>' % (icon(k, 22), T(*t)) for k, t in points)
    return ('<section class="section bg-tint" id="demande" data-guest><div class="container"><div class="account-cta" data-reveal>'
            '<div class="account-cta-text"><p class="eyebrow">%s</p><h2 class="title h2">%s</h2><span class="bar" aria-hidden="true"></span>'
            '<p class="lead">%s</p><div class="hero-actions"><a class="btn btn-primary" href="connexion.html?profil=%s#inscription">%s</a>'
            '<a class="btn btn-outline" href="connexion.html">%s</a></div></div><ul class="account-points">%s</ul></div></div></section>'
            % (T('Devenir membre', 'Become a member'),
               T('Créer mon compte %s' % p['name'][0], 'Create my %s account' % p['name'][1].lower()),
               T("Créez votre compte en une minute. Notre équipe vérifie chaque nouveau membre avant d'ouvrir son accès à la plateforme.",
                 'Create your account in a minute. Our team checks every new member before opening their access to the platform.'),
               ROLE_OF[key], T('Créer mon compte', 'Create my account'), T("J'ai déjà un compte", 'I already have an account'), li))


CONSTAT_BY_PAGE = {
    'investisseur.html': dict(
        eyebrow=('Notre constat', 'What we have seen'),
        statement=("Nous avons constaté qu'investir au Gabon reste difficile, faute d'informations fiables sur les entreprises.",
                   'We have seen that investing in Gabon remains difficult, for lack of reliable information on businesses.'),
        text=('Voici ce que KAME GROUP change pour vous.', 'Here is what KAME GROUP changes for you.'),
        items=[
            ('eye', ('Peu d’informations fiables', 'Little reliable information'),
             ("Beaucoup d'entreprises se développent hors des circuits habituels : de l'extérieur, leur sérieux est difficile à mesurer.",
              'Many businesses grow outside the usual channels: from the outside, how reliable they are is hard to measure.')),
            ('shield', ('Pas de moyen simple de vérifier', 'No simple way to check'),
             ("Un investisseur, gabonais ou étranger, n'a pas d'outil simple pour vérifier la fiabilité d'une entreprise.",
              'An investor, Gabonese or foreign, has no simple tool to check how reliable a business is.')),
            ('trend', ('Un suivi difficile dans le temps', 'Hard to follow over time'),
             ("Une fois l'argent investi, suivre l'activité de l'entreprise reste compliqué.",
              "Once the money is invested, following the business's activity remains complicated.")),
        ]),
}

def profile_page(fname, key, title, lead, eyebrow_sec, feat, extra_sections, step_items, form_html, title_meta, desc_meta, bee_icon, bee_extra='', bee_ant=True, h1=None):
    # form_html : ancien formulaire de demande, remplacé par la création de compte (gardé pour mémoire)
    hero = page_hero(T(*title), T('Devenir membre', 'Become a member'), T(*(h1 or title)), T(*lead),
                     '<a class="btn btn-light" href="connexion.html?profil=%s#inscription" data-guest>%s</a>'
                     '<a class="btn btn-outline-light" href="index.html#solutions" data-guest>%s</a>'
                     % (ROLE_OF[key], T('Créer mon compte', 'Create my account'), T('Tous les profils', 'All profiles')),
                     profile_visual(key, bee_icon, bee_extra, bee_ant))
    step_items = [ACCOUNT_STEP] + list(step_items[1:])
    narr = constat_section(CONSTAT_BY_PAGE[fname]) if fname in CONSTAT_BY_PAGE else ''
    main = (hero + narr +
            '<section class="section"><div class="container">%s%s</div></section>' % (section_head(eyebrow_sec), feat) +
            extra_sections +
            '<section class="section"><div class="container">%s%s</div></section>' % (section_head(('Comment ça se passe', 'How it works')), steps(step_items)) +
            account_section(key) +
            '<section class="section"><div class="container center-block" data-reveal><h2 class="title h2">%s</h2>%s</div></section>'
            % (T('Les autres profils', 'Other profiles'), other_profiles(fname)))
    page(fname, title_meta[0], title_meta[1], desc_meta, main)


def callout(eyebrow, title, text, cta_html='', anchor=''):
    a = ' id="%s"' % anchor if anchor else ''
    return ('<section class="section callout-sec"%s><div class="container"><div class="callout hc hc-dark" data-hc="16" data-reveal>%s<div class="hc-content">'
            '<p class="eyebrow" style="color:#9FE1DA">%s</p><h2 class="title h2">%s</h2><p class="lead" style="color:rgba(255,255,255,.9)">%s</p>%s</div></div></div></section>'
            % (a, hc_shape(), T(*eyebrow), T(*title), T(*text), cta_html))


def faq_section(title, items):
    qa = ''.join('<details class="faq-item"><summary>%s</summary><div class="faq-a"><p>%s</p></div></details>' % (T(*q), T(*a))
                 for q, a in items)
    return ('<section class="section faq-sec"><div class="container">%s<div class="faq" data-reveal>%s</div></div></section>'
            % (section_head(title), qa))


INVESTOR_FAQ = [
    (("Comment investir dans une PME au Gabon avec KAME GROUP ?", 'How do I invest in a Gabonese SME with KAME GROUP?'),
     ("Créez votre compte investisseur. Notre équipe vérifie votre profil, puis vous accédez à votre espace : entreprises vérifiées, KAME Score, données et opportunités. Quand un projet vous intéresse, vous manifestez votre intérêt et KAME GROUP vous met en relation avec l'entreprise.",
      'Create your investor account. Our team checks your profile, then you access your space: verified businesses, KAME Score, data and opportunities. When a project interests you, you express your interest and KAME GROUP puts you in touch with the business.')),
    (("Qu'est-ce que le KAME Score ?", 'What is the KAME Score?'),
     ("Une note de fiabilité sur 100, classée de A à E. Elle combine la régularité des revenus, l'historique de paiement, le niveau d'endettement, l'ancienneté, la conformité et la transparence de l'entreprise (ses réponses aux demandes des investisseurs), à partir des données qu'elle partage avec son accord. Le calcul est le même pour toutes les entreprises.",
      'A reliability rating out of 100, graded from A to E. It combines revenue regularity, payment history, debt level, track record, compliance and transparency (how the business answers investor requests), based on data the business shares with its consent. The calculation is the same for every business.')),
    (("Puis-je demander un document précis à une entreprise ?", 'Can I ask a business for a specific document?'),
     ("Oui. Sur la fiche de l'entreprise, cliquez sur « Demander une information ». KAME vérifie la demande, puis la transmet à l'entreprise, qui peut accepter ou refuser. Les documents reçus sont vérifiés par KAME avant d'apparaître, et vous suivez chaque demande dans « Mes demandes ».",
      "Yes. On the business's page, click \"Request information\". KAME checks the request, then passes it on to the business, which can accept or decline. Documents received are verified by KAME before they appear, and you follow each request in \"My requests\".")),
    (("Comment KAME GROUP vérifie-t-il les entreprises ?", 'How does KAME GROUP check businesses?'),
     ("Avec KAME ID : nous vérifions l'identité des dirigeants et les documents officiels de l'entreprise (RCCM, NIF) avant qu'elle n'apparaisse dans l'annuaire.",
      "With KAME ID: we check the directors' identity and the company's official documents (RCCM, NIF) before it appears in the directory.")),
    (("L'argent passe-t-il par KAME GROUP ?", 'Does the money go through KAME GROUP?'),
     ("Non. KAME GROUP met en relation les investisseurs et les entreprises. Les paiements passent par la PayTech ou la banque que vous choisissez.",
      'No. KAME GROUP connects investors and businesses. Payments go through the PayTech or bank you choose.')),
    (("Puis-je investir directement dans KAME GROUP ?", 'Can I invest in KAME GROUP itself?'),
     ("Oui. Après la vérification de votre profil et la signature d'un accord de confidentialité, vous recevez notre présentation investisseurs et rencontrez la direction.",
      'Yes. Once your profile has been checked and a confidentiality agreement signed, you receive our investor presentation and meet management.')),
    (("Les informations de KAME GROUP sont-elles un conseil en investissement ?", "Is KAME GROUP's information investment advice?"),
     ("Non. Les indicateurs sont fournis à titre d'information. Investir comporte des risques et KAME GROUP ne promet aucun rendement.",
      'No. Indicators are provided for information only. Investing involves risk and KAME GROUP does not promise any return.')),
]


def note_section(html_note):
    return '<section class="section note-sec"><div class="container" data-reveal>%s</div></section>' % html_note


def build_profiles():
    # Partenaire
    f = Form('inscription-partenaire')
    form = f.wrap(
        f.row(f.inp('structure', 'Nom de la structure', 'Organisation name', req=True, ac='organization'),
              f.sel('type_partenariat', 'Type de partenariat', 'Type of partnership',
                    [('paytech', 'PayTech et paiements', 'PayTech & payments'), ('technologie', 'Technologie', 'Technology'),
                     ('commercial', 'Commercial', 'Commercial'), ('institution-formation', 'Institution ou formation', 'Institution or training'),
                     ('autre', 'Autre', 'Other')], req=True)) +
        f.row(f.inp('pays', 'Pays', 'Country', req=True, ac='country-name'), f.inp('site_web', 'Site web', 'Website', 'url', ac='url')) +
        f.row(f.inp('contact_nom', 'Nom et prénom du contact', 'Contact full name', req=True, ac='name'), f.inp('fonction', 'Fonction', 'Job title', ac='organization-title')) +
        f.row(f.inp('email', 'E-mail professionnel', 'Business email', 'email', req=True, ac='email'), f.inp('telephone', 'Téléphone', 'Phone', 'tel', req=True, ac='tel')) +
        f.check('aussi_client', 'Nous souhaitons aussi utiliser les outils KAME (double profil Entreprise et Partenaire).',
                'We also want to use KAME tools (double profile: Business and Partner).') +
        f.area('message', 'Présentez votre structure et votre projet', 'Tell us about your organisation and your project', req=True))
    profile_page(
        'partenaire.html', 'partner', ('Partenaire', 'Partner'),
        ('PayTech, entreprise technologique, institution, école ou organisation : construisons ensemble des solutions utiles au Gabon et en Afrique centrale.',
         "PayTech, technology company, institution, school or organisation: let's build useful solutions together for Gabon and Central Africa."),
        ('Les partenariats possibles', 'Partnership options'),
        features([
            ('pay', ('PayTech et paiements', 'PayTech &amp; payments'),
             ("Intégrez votre solution de paiement à notre plateforme : nos membres pourront vous choisir pour payer et envoyer de l'argent.",
              'Connect your payment solution to our platform: our members will be able to choose you to pay and send money.')),
            ('registre', ('Technologie', 'Technology'),
             ('Intégrez nos outils (KAME ID, KAME Check, KAME Garde…) à vos services, ou développons-en de nouveaux ensemble.',
              "Integrate our tools (KAME ID, KAME Check, KAME Garde…) into your services, or let's build new ones together.")),
            ('partner', ('Commercial', 'Commercial'),
             ('Faites découvrir nos outils à vos clients et construisons ensemble de nouvelles offres.',
              "Introduce our tools to your customers and let's build new offers together.")),
            ('book', ('Institutions et formation', 'Institutions &amp; training'),
             ('Programmes publics, écoles, centres de formation : accompagnons ensemble la transition numérique.',
              "Public programmes, schools, training centres: let's support the digital transition together.")),
        ]),
        callout(('Partenaires PayTech recherchés', 'PayTech partners wanted'), ('Vous êtes une PayTech au Gabon ?', 'Are you a PayTech in Gabon?'),
                ("KAME GROUP n'aura pas sa propre PayTech. Nous voulons travailler avec plusieurs PayTech gabonaises, pour que chaque membre choisisse la sienne au moment de payer ou d'envoyer de l'argent.",
                 'KAME GROUP will not run its own PayTech. We want to work with several Gabonese PayTechs, so that each member can choose theirs when paying or sending money.'),
                '<div><a class="btn btn-light" href="#demande">%s</a></div>' % T('Devenir partenaire PayTech', 'Become a PayTech partner'), anchor='paytech') +
        note_section('<p class="notice">%s</p>' % T('<strong>Bon à savoir :</strong> une entreprise peut être à la fois cliente et partenaire. Indiquez-le dans votre demande.',
                                                   '<strong>Good to know:</strong> a business can be both a client and a partner. Just say so in your request.')),
        [(('Votre demande', 'Your request'), ('Vous remplissez le formulaire ci-dessous.', 'You fill in the form below.')),
         (('Un premier échange', 'A first meeting'), ('Notre équipe vous contacte pour comprendre votre projet.', 'Our team contacts you to understand your project.')),
         (("L'accord", 'The agreement'), ('Nous définissons ensemble le cadre du partenariat.', 'Together we define the partnership framework.')),
         (('Le lancement', 'The launch'), ('Vous recevez votre identifiant membre (KG-PAR-…) et votre espace partenaire.', 'You receive your member ID (KG-PAR-…) and your partner space.'))],
        form, ('Partenaire | KAME GROUP', 'Partner | KAME GROUP'),
        'Devenez partenaire de KAME GROUP : PayTech, technologie, commercial, institutions et formation.', 'partner')

    # Commerçant
    f = Form('inscription-commercant')
    form = f.wrap(
        f.row(f.inp('nom', 'Nom et prénom', 'Full name', req=True, ac='name'), f.inp('commerce', 'Nom du commerce', 'Business name', req=True, ac='organization')) +
        f.row(f.inp('activite', 'Activité', 'Activity', req=True, ph=('Ex. : boutique de vêtements', 'E.g. clothing shop')), f.inp('ville', 'Ville', 'City', req=True, ac='address-level2')) +
        f.row(f.inp('telephone', 'Téléphone', 'Phone', 'tel', req=True, ac='tel'), f.inp('email', 'E-mail', 'Email', 'email', ac='email')) +
        f.inp('rccm', 'Numéro RCCM (si vous en avez un)', 'RCCM number (if you have one)') +
        f.group('agriculture', "Votre activité est-elle dans l'agriculture ?", 'Is your business in agriculture?', AGRI_CHOICES, req=True) +
        f.sel('type_agricole', "Type d'activité agricole", 'Type of farming activity', AGRI_TYPES, show_when='agriculture=oui') +
        f.area('message', 'Un message (facultatif)', 'A message (optional)'), note=DOCS_NOTE)
    profile_page(
        'commercant.html', 'merchant', ('Commerçant', 'Merchant'),
        ('Boutique, marché, artisanat ou commerce agricole : KAME GROUP vous aide à sécuriser et à développer votre activité avec des outils simples.',
         'Shop, market stall, crafts or farm trade: KAME GROUP helps you secure and grow your business with simple tools.'),
        ('Ce que nous faisons ensemble', 'What we do together'),
        features([
            ('data', ('Vos ventes en 2 touches', 'Sales in 2 taps'),
             ("Le montant, puis espèces, Airtel Money, Moov Money ou à crédit. KAME Data calcule votre bénéfice et ce qu'il doit y avoir dans la caisse.",
              'The amount, then cash, Airtel Money, Moov Money or credit. KAME Data works out your profit and what should be in the till.')),
            ('users', ('Un carnet de crédits', 'A credit book'),
             ('Qui vous doit, combien, depuis quand. Vos clients confirment leur dette par un lien : fini les disputes.',
              'Who owes you, how much, since when. Your customers confirm their debt by link: no more disputes.')),
            ('box', ('Du gros au détail', 'From bulk to retail'),
             ('Achetez au sac ou au carton, revendez au kilo ou à l\'unité : KAME calcule le bénéfice par carton et vous prévient avant la rupture.',
              'Buy by the bag or box, resell by the kilo or unit: KAME works out the profit per box and warns you before you run out.')),
            ('home', ('L\'argent de la maison à part', 'Home money kept apart'),
             ('Notez ce que vous prenez pour la maison et fixez-vous un salaire : vous savez enfin ce que votre commerce gagne vraiment.',
              'Record what you take for home and pay yourself a salary: you finally know what your shop really earns.')),
            ('id', ('Une identité vérifiée avec KAME ID', 'A verified identity with KAME ID'),
             ('Votre commerce vérifié, et une vitrine pour vendre sur WhatsApp en rassurant vos acheteurs.', 'Your business verified, and a shop window to sell on WhatsApp while reassuring your buyers.')),
            ('score', ('Un dossier fiable avec KAME Score', 'A reliable file with KAME Score'),
             ('Ce que vous notez chaque jour forme votre score et votre dossier, envoyé avec votre accord à nos partenaires de financement.',
              'What you record every day builds your score and your file, sent with your consent to our funding partners.')),
            ('coins', ('Épargne et tontine', 'Savings and tontine'),
             ('Mettez de côté pour le stock des fêtes ou la rentrée, et suivez votre tontine. Votre argent reste chez vous.',
              'Put money aside for holiday stock or back to school, and track your tontine. Your money stays with you.')),
            ('agro', ("Dans l'agriculture ? KAME Agro", 'In agriculture? KAME Agro'),
             ('Pour les produits frais : les pertes, les prix du marché et vos producteurs.', 'For fresh produce: losses, market prices and your producers.')),
        ]),
        note_section('<p class="notice">%s</p>' % T('<strong>Paiements :</strong> pour vos transactions, vous choisirez la PayTech gabonaise partenaire qui vous convient (partenaires à venir).',
                                                   '<strong>Payments:</strong> for your transactions, you will choose the partner Gabonese PayTech that suits you (partners coming soon).')),
        [(('Votre demande', 'Your request'), ('Vous remplissez le formulaire ci-dessous.', 'You fill in the form below.')),
         (('La vérification', 'Verification'), ('Notre équipe vérifie votre identité et votre activité.', 'Our team checks your identity and your business.')),
         (('Votre identifiant', 'Your member ID'), ('Vous recevez votre identifiant KAME (KG-COM-…) et l\'accès à votre espace.', 'You receive your KAME ID (KG-COM-…) and access to your space.')),
         (('Vos outils', 'Your tools'), ('Vous utilisez les outils adaptés à votre commerce.', 'You use the tools that suit your business.'))],
        form, ('Commerçant | KAME GROUP', 'Merchant | KAME GROUP'),
        'Commerçants : sécurisez et développez votre activité avec les outils KAME GROUP.', 'merchant')

    # Entreprise
    f = Form('inscription-entreprise')
    tool_opts = [(t['name'], t['name'], t['name']) for t in TOOLS]
    form = f.wrap(
        f.row(f.inp('raison_sociale', 'Raison sociale', 'Company name', req=True, ac='organization'), f.inp('secteur', "Secteur d'activité", 'Industry', req=True)) +
        f.row(f.inp('rccm', 'Numéro RCCM', 'RCCM number'), f.inp('nif', 'NIF', 'Tax ID (NIF)')) +
        f.row(f.sel('taille', "Taille de l'entreprise", 'Company size', [('1-10', '1 à 10 personnes', '1 to 10 people'), ('11-50', '11 à 50 personnes', '11 to 50 people'),
                                                                        ('51-250', '51 à 250 personnes', '51 to 250 people'), ('250+', 'Plus de 250 personnes', 'More than 250 people')]),
              f.inp('ville', 'Ville et pays', 'City and country', req=True)) +
        f.group('outils', 'Les outils qui vous intéressent', 'Tools you are interested in', tool_opts, typ='checkbox') +
        f.group('agriculture', "Votre activité est-elle dans l'agriculture ?", 'Is your business in agriculture?', AGRI_CHOICES, req=True) +
        f.sel('type_agricole', "Type d'activité agricole", 'Type of farming activity', AGRI_TYPES, show_when='agriculture=oui') +
        f.check('aussi_partenaire', 'Nous souhaitons aussi devenir partenaire (double profil).', 'We also want to become a partner (double profile).') +
        f.row(f.inp('contact_nom', 'Nom et prénom du contact', 'Contact full name', req=True, ac='name'), f.inp('fonction', 'Fonction', 'Job title', ac='organization-title')) +
        f.row(f.inp('email', 'E-mail professionnel', 'Business email', 'email', req=True, ac='email'), f.inp('telephone', 'Téléphone', 'Phone', 'tel', req=True, ac='tel')) +
        f.area('message', 'Votre besoin', 'Your needs'), note=DOCS_NOTE)
    profile_page(
        'entreprise.html', 'business', ('Entreprise', 'Business'),
        ('PME, grande entreprise ou administration : utilisez les outils KAME pour identifier vos clients, vérifier la conformité, protéger vos données et suivre votre activité.',
         'SME, large company or public body: use KAME tools to identify your customers, check compliance, protect your data and track your activity.'),
        ('Ce que nous faisons ensemble', 'What we do together'),
        features([
            ('id', ('Identifiez vos clients avec KAME ID', 'Identify your customers with KAME ID'),
             ("Nous mettons notre outil d'ID numérique à votre disposition pour identifier vos propres clients, gérés ensuite avec nos outils.",
              'We provide our digital ID tool so you can identify your own customers, then manage them with our tools.')),
            ('check', ('Restez conforme avec KAME Check', 'Stay compliant with KAME Check'),
             ('Contrôle KYC et lutte contre le blanchiment pour vos clients et vos opérations.', 'KYC checks and anti-money laundering for your customers and operations.')),
            ('garde', ('Protégez-vous avec KAME Garde', 'Stay protected with KAME Garde'),
             ('La protection de vos systèmes, de vos données et de vos transactions.', 'Protection for your systems, data and transactions.')),
            ('registre', ('Tracez vos échanges avec KAME Registre', 'Trace your exchanges with KAME Registre'),
             ('Des dossiers et des échanges vérifiables par chaque partie, grâce à la blockchain.', 'Records and exchanges every party can verify, thanks to blockchain.')),
            ('data', ('Pilotez avec KAME Data', 'Steer with KAME Data'),
             ('Des tableaux de bord clairs, adaptés aux données de votre entreprise.', "Clear dashboards suited to your company's data.")),
            ('score', ('Évaluez avec KAME Score', 'Assess with KAME Score'),
             ('La fiabilité de vos partenaires et de vos clients, à partir de leurs documents et de leur activité.', 'How reliable your partners and customers are, based on their documents and activity.')),
        ]),
        callout(('Talent', 'Talent'), ('Former vos équipes', 'Train your teams'),
                ('Bientôt : des formations pour aider vos employés à utiliser nos outils, à digitaliser vos documents et à travailler avec les plateformes de paiement.',
                 'Coming soon: training to help your employees use our tools, digitise your documents and work with payment platforms.'),
                '<div><a class="btn btn-light" href="formations.html">%s</a></div>' % T('Voir les formations', 'See the training')) +
        note_section('<p class="notice">%s</p>' % T('<strong>Bon à savoir :</strong> votre entreprise peut aussi devenir partenaire. Cochez la case dans le formulaire.',
                                                   '<strong>Good to know:</strong> your company can also become a partner. Just tick the box in the form.')),
        [(('Votre demande', 'Your request'), ('Vous remplissez le formulaire ci-dessous.', 'You fill in the form below.')),
         (('La vérification', 'Verification'), ('Nous vérifions les informations de votre entreprise (RCCM, NIF).', "We check your company's details (RCCM, NIF).")),
         (('Votre identifiant', 'Your member ID'), ('Vous recevez votre identifiant KAME (KG-ENT-…) et l\'accès à votre espace.', 'You receive your KAME ID (KG-ENT-…) and access to your space.')),
         (('La mise en place', 'Set-up'), ('Nous mettons en place les outils choisis avec vos équipes.', 'We set up the chosen tools with your teams.'))],
        form, ('Entreprise | KAME GROUP', 'Business | KAME GROUP'),
        "Entreprises : identité numérique, conformité, cybersécurité, blockchain, données et analyse de solvabilité avec KAME GROUP.", 'business',
        h1=('Faites grandir votre entreprise au Gabon', 'Grow your business in Gabon'))

    # Investisseur
    f = Form('inscription-investisseur')
    form = f.wrap(
        f.group('type_investisseur', 'Vous êtes', 'You are', [('personne-physique', 'Une personne', 'An individual'), ('personne-morale', 'Une structure (société, fonds…)', 'An organisation (company, fund…)')], req=True) +
        f.row(f.inp('nom', 'Nom ou structure', 'Name or organisation', req=True, ac='name'), f.inp('pays', 'Pays', 'Country', req=True, ac='country-name')) +
        f.sel('montant', 'Montant envisagé', 'Intended amount', [('moins-5M', 'Moins de 5 millions FCFA', 'Less than 5 million FCFA'), ('5-25M', '5 à 25 millions FCFA', '5 to 25 million FCFA'),
                                                                 ('25-100M', '25 à 100 millions FCFA', '25 to 100 million FCFA'), ('plus-100M', 'Plus de 100 millions FCFA', 'More than 100 million FCFA'),
                                                                 ('a-discuter', 'Je préfère en parler', "I'd rather discuss it")]) +
        f.group('interets', 'Ce qui vous intéresse', 'What interests you', [('groupe', 'Le groupe KAME GROUP', 'KAME GROUP as a whole')] + [(t['name'], t['name'], t['name']) for t in TOOLS[:7]], typ='checkbox') +
        f.row(f.inp('contact_nom', 'Nom et prénom du contact', 'Contact full name', req=True, ac='name'), f.inp('email', 'E-mail', 'Email', 'email', req=True, ac='email')) +
        f.inp('telephone', 'Téléphone', 'Phone', 'tel', req=True, ac='tel') +
        f.area('message', 'Un message (facultatif)', 'A message (optional)'), note=DOCS_NOTE)
    profile_page(
        'investisseur.html', 'investor', ('Investisseur', 'Investor'),
        ("Découvrez des entreprises gabonaises vérifiées et notées par KAME, ou financez directement KAME GROUP et ses projets. Voici comment nous travaillons avec les investisseurs.",
         'Discover Gabonese businesses verified and rated by KAME, or fund KAME GROUP and its projects directly. Here is how we work with investors.'),
        ('Ce que nous vous proposons', 'What we offer you'),
        features([
            ('investor', ('La présentation investisseurs', 'The investor presentation'),
             ('Notre vision, nos outils et nos projets, présentés en détail.', 'Our vision, our tools and our projects, presented in detail.')),
            ('check', ('Les documents financiers', 'Financial documents'),
             ("Accessibles après la signature d'un accord de confidentialité.", 'Available once a confidentiality agreement has been signed.')),
            ('chat', ('Un contact direct', 'Direct contact'),
             ('Des rendez-vous avec la direction pour répondre à vos questions.', 'Meetings with management to answer your questions.')),
            ('score', ('Des outils utiles', 'Useful tools'),
             ("KAME Score pour évaluer la fiabilité d'une entreprise, KAME Registre pour suivre les échanges de façon traçable.",
              'KAME Score to assess how reliable a business is, KAME Registre to follow exchanges in a traceable way.')),
        ]),
        '<section class="section invest-sec"><div class="container">%s%s</div></section>' % (
            section_head(('Investir dans les PME du Gabon', 'Investing in Gabonese SMEs'),
                         ("Votre espace investisseur, en cours de lancement, réunit ce qu'il faut pour choisir en confiance.",
                          'Your investor space, now launching, brings together what you need to choose with confidence.')),
            features([
                ('id', ('Des entreprises vérifiées', 'Verified businesses'),
                 ("Chaque entreprise est vérifiée avec KAME ID : identité des dirigeants et documents officiels (RCCM, NIF).",
                  "Every business is checked with KAME ID: directors' identity and official documents (RCCM, NIF).")),
                ('score', ('Le KAME Score', 'The KAME Score'),
                 ("Une note de fiabilité sur 100, de A à E, calculée à partir des données que l'entreprise partage avec son accord.",
                  'A reliability rating out of 100, from A to E, based on data the business shares with its consent.')),
                ('data', ('KAME Data', 'KAME Data'),
                 ("L'évolution de l'activité de chaque entreprise, comparée à son secteur.", "Each business's activity over time, compared with its sector.")),
                ('registre', ('KAME Registre', 'KAME Registre'),
                 ('Les opérations clés enregistrées de façon infalsifiable, et la vérification des documents.',
                  'Key operations recorded in a tamper-proof way, and document verification.')),
                ('investor', ("Des opportunités d'investissement", 'Investment opportunities'),
                 ('Les projets des entreprises qui cherchent un financement : prêt ou prise de participation.',
                  'Projects from businesses seeking funding: loans or equity stakes.')),
            ])) +
        callout(('Paiements', 'Payments'), ('Payez avec la PayTech de votre choix', 'Pay with the PayTech of your choice'),
                ("Pour vos opérations avec les entreprises du réseau, vous choisirez parmi nos PayTech gabonaises partenaires (partenaires à venir). Les paiements passent par la PayTech que vous choisissez.",
                 'For your transactions with businesses in the network, you will choose among our partner Gabonese PayTechs (partners coming soon). Payments go through the PayTech you choose.')) +
        note_section('<p class="notice">%s</p>' % T("<strong>Important :</strong> investir comporte des risques. KAME GROUP ne promet aucun rendement. L'accès aux opportunités se fait après vérification de votre profil, dans le respect de la réglementation en vigueur.",
                                                   '<strong>Important:</strong> investing involves risk. KAME GROUP does not promise any return. Access to opportunities is granted after your profile has been checked, in line with applicable regulations.')) +
        faq_section(('Questions fréquentes', 'Frequently asked questions'), INVESTOR_FAQ),
        [(('Votre demande', 'Your request'), ('Vous remplissez le formulaire ci-dessous.', 'You fill in the form below.')),
         (('La vérification', 'Verification'), ('Notre équipe vérifie votre profil.', 'Our team checks your profile.')),
         (('La confidentialité', 'Confidentiality'), ('Nous signons ensemble un accord de confidentialité.', 'We sign a confidentiality agreement together.')),
         (('Les échanges', 'Next steps'), ('Vous accédez aux documents et rencontrez la direction. Identifiant : KG-INV-…', 'You access the documents and meet management. Member ID: KG-INV-…'))],
        form, ('Investisseur | KAME GROUP', 'Investor | KAME GROUP'),
        "Investisseurs : découvrez comment KAME GROUP travaille avec ses investisseurs.", 'investor', P_GLASSES,
        h1=('Investir au Gabon en toute confiance', 'Invest in Gabon with confidence'))


def build_other_pages():
    # Formations
    f = Form('interet-formations')
    form = f.wrap(
        f.row(f.inp('entreprise', 'Entreprise', 'Company', req=True, ac='organization'), f.inp('nom', 'Nom et prénom', 'Full name', req=True, ac='name')) +
        f.row(f.inp('email', 'E-mail', 'Email', 'email', req=True, ac='email'), f.inp('telephone', 'Téléphone', 'Phone', 'tel', ac='tel')) +
        f.sel('effectif', "Nombre d'employés à former", 'Number of employees to train',
              [('1-5', '1 à 5', '1 to 5'), ('6-20', '6 à 20', '6 to 20'), ('21-50', '21 à 50', '21 to 50'), ('50+', 'Plus de 50', 'More than 50')]) +
        f.group('themes', 'Les thèmes qui vous intéressent', 'Topics you are interested in',
                [('outils-kame', 'Prise en main des outils KAME', 'Getting started with KAME tools'), ('digitalisation', 'Digitalisation des documents', 'Digitising documents'),
                 ('paiements', 'Plateformes de paiement et outils numériques', 'Payment platforms and digital tools'), ('ethique', 'Éthique et bonnes pratiques au travail', 'Ethics and good workplace practices')],
                typ='checkbox') +
        f.area('message', 'Un message (facultatif)', 'A message (optional)'),
        submit=('M’informer du lancement', 'Keep me informed'))
    hero = page_hero(T('Formations', 'Training'), T('Talent', 'Talent'), T('Former les talents de demain', "Training tomorrow's talent"),
                     T('Des formations pour aider les entreprises membres à former leurs employés aux outils et aux pratiques dont elles ont besoin au quotidien.',
                       'Training to help member businesses prepare their employees for the tools and practices they need every day.'),
                     '<span class="badge-soon">%s</span>' % T('Projet à venir', 'Coming soon'),
                     profile_visual('book', 'book', P_CAP, False))
    main = (hero +
            '<section class="section"><div class="container">%s%s</div></section>' % (
                section_head(('Ce que nous préparons', 'What we are preparing')),
                features([
                    ('grid', ('Prise en main des outils KAME', 'Getting started with KAME tools'),
                     ("Apprendre à utiliser, au quotidien, les outils KAME choisis par l'entreprise.", 'Learning to use the KAME tools chosen by the company, day to day.')),
                    ('check', ('Digitalisation des documents', 'Digitising documents'),
                     ('Passer du papier au numérique : classer, partager et protéger les documents.', 'Moving from paper to digital: filing, sharing and protecting documents.')),
                    ('pay', ('Paiements et outils numériques', 'Payments and digital tools'),
                     ("Utiliser les plateformes de paiement et les outils numériques de l'entreprise.", "Using payment platforms and the company's digital tools.")),
                    ('partner', ('Éthique et bonnes pratiques', 'Ethics and good practices'),
                     ('Travailler avec le numérique en toute confiance et en toute responsabilité.', 'Working with digital tools with confidence and responsibility.')),
                ])) +
            note_section('<p class="notice">%s</p>' % T("<strong>Pour qui ?</strong> Les équipes des entreprises membres. Nos formations ne remplacent pas un cursus spécialisé (cybersécurité, analyse de données…) : elles apprennent à vos équipes à utiliser nos outils dans leur travail.",
                                                       '<strong>Who is it for?</strong> The teams of member businesses. Our training does not replace a specialist course (cybersecurity, data analysis…): it teaches your teams to use our tools in their work.')) +
            form_section(form, ('M’informer du lancement', 'Be told when we launch'),
                         ('Laissez-nous vos coordonnées : nous vous préviendrons dès l\'ouverture des premières formations.', 'Leave us your details: we will let you know as soon as the first sessions open.'),
                         eyebrow=('Formations', 'Training')))
    page('formations.html', 'Formations | KAME GROUP', 'Training | KAME GROUP', 'Formations KAME GROUP pour les équipes des entreprises membres (projet à venir).', main)


def svc_cards(items):
    return '<div class="svc-grid n%d">%s</div>' % (len(items), ''.join(
        '<article class="svc-card spot" id="%s" data-reveal data-delay="%d"><span class="svc-icon">%s</span><h3>%s</h3><p>%s</p>%s</article>'
        % (anchor, i % 3, icon(k, 26), T(*t), T(*d), ('<a class="svc-link" href="%s">%s %s</a>' % (link, T(*lk), icon('arrow', 16, 2)) if link else ''))
        for i, (anchor, k, t, d, link, lk) in enumerate(items)))


def timeline(items):
    # Étapes reliées par une ligne qui se remplit au défilement
    return '<ol class="timeline" data-progress style="--n:%d">%s</ol>' % (len(items), ''.join(
        '<li class="tl-step" data-reveal data-delay="%d"><span class="tl-num">%d</span><div><h3>%s</h3><p>%s</p></div></li>'
        % (i % 3, i + 1, T(*t), T(*d)) for i, (t, d) in enumerate(items)))


def cta_strip(title, lead, href, label):
    return cta_band(title, lead, '<a class="btn btn-honey" href="%s">%s</a>' % (href, T(*label)))


# Outils KAME : chaque outil se déploie dans un panneau de détail (lien direct possible : outils.html#kame-agro)
TOOL_PAGE = [
    dict(anchor='kame-id', key='id', name='KAME ID', kind=('Identité numérique', 'Digital identity'),
         short=('Identité numérique sécurisée pour les personnes et les entreprises.', 'Secure digital identity for people and businesses.'),
         lead=("Notre outil d'ID numérique vérifie l'identité de vos clients en ligne, avec leur pièce d'identité et un selfie, sans qu'ils aient à se déplacer. Il est proposé aux entreprises membres pour identifier leurs propres clients.",
               "Our digital ID tool verifies your customers' identity online, using their ID document and a selfie, without them having to travel. Member businesses can use it to identify their own customers."),
         points=[("Vérification à distance, avec la pièce d'identité et un selfie.", 'Remote verification, with an ID document and a selfie.'),
                 ('Sans développeur : envoyez un lien ou un QR code, par exemple par WhatsApp, ou vérifiez vos clients au guichet.', 'No developer needed: send a link or a QR code, for example by WhatsApp, or verify customers at the counter.'),
                 ('Avec un développeur : intégrez KAME ID à votre plateforme, avec un bouton « Vérifier mon identité ».', 'With a developer: build KAME ID into your platform, with a “Verify my identity” button.'),
                 ('KAME l’utilise aussi pour vérifier chacun de ses membres.', 'KAME also uses it to verify each of its members.')],
         who=('Les entreprises membres qui doivent identifier leurs clients : commerces, institutions financières, plateformes en ligne.',
              'Member businesses that need to identify their customers: shops, financial institutions, online platforms.'), status=None),
    dict(anchor='kame-check', key='check', name='KAME Check', kind=('RegTech et conformité', 'RegTech and compliance'),
         short=('Vérification des informations et conformité réglementaire.', 'Verification of information and regulatory compliance.'),
         lead=("Notre outil RegTech contrôle la conformité de vos clients et de vos opérations : vérification d'identité (KYC) et lutte contre le blanchiment.",
               'Our RegTech tool checks the compliance of your customers and operations: identity verification (KYC) and anti-money laundering.'),
         points=[("Contrôle de l'identité de vos clients (KYC).", "Checks on your customers' identity (KYC)."),
                 ('Vérification des informations et des documents fournis.', 'Verification of the information and documents provided.'),
                 ('Aide à la lutte contre le blanchiment d’argent.', 'Support for the fight against money laundering.')],
         who=('Les entreprises et les institutions qui ont des obligations de conformité.', 'Businesses and institutions with compliance obligations.'), status=None),
    dict(anchor='kame-data', key='data', name='KAME Data', kind=('Données et analyse', 'Data and analytics'),
         short=('Analyse et exploitation des données de vos activités.', 'Analysis and use of your business data.'),
         lead=('Notre outil de Data &amp; Analytics vous donne des tableaux de bord clairs pour suivre votre activité et mieux décider.',
               'Our Data &amp; Analytics tool gives you clear dashboards to track your activity and make better decisions.'),
         points=[('Des tableaux de bord clairs sur vos ventes, vos dépenses et votre activité.', 'Clear dashboards on your sales, spending and activity.'),
                 ('Des indicateurs compréhensibles par tous, pour mieux décider.', 'Indicators everyone can understand, to decide better.'),
                 ('Pour les investisseurs : suivre l’évolution des entreprises qu’ils accompagnent.', 'For investors: follow how the businesses they back are doing.'),
                 ('À venir : connecter vos propres données à la plateforme.', 'Coming soon: connect your own data to the platform.')],
         who=('Les entreprises qui veulent piloter leur activité, et les investisseurs qui suivent leurs entreprises.',
              'Businesses that want to steer their activity, and investors who follow their businesses.'), status=None),
    dict(anchor='kame-score', key='score', name='KAME Score', kind=('Analyse de solvabilité', 'Creditworthiness analysis'),
         short=('Analyse de fiabilité des entreprises, pour investir et prêter en confiance.', 'Reliability analysis of businesses, to invest and lend with confidence.'),
         lead=("Notre outil d'analyse de solvabilité évalue la fiabilité d'une entreprise ou d'un commerçant à partir de ses documents et de son activité.",
               'Our creditworthiness analysis tool assesses how reliable a business or merchant is, based on its documents and activity.'),
         points=[('Une évaluation de la fiabilité à partir des documents et de l’activité.', 'A reliability assessment based on documents and activity.'),
                 ('Un critère « Transparence » calculé de la même façon pour toutes les entreprises.', 'A “Transparency” criterion calculated the same way for every business.'),
                 ('Un investisseur peut demander, par KAME, un document ou une information qui manque.', 'An investor can ask, through KAME, for a missing document or piece of information.'),
                 ('Utile à une banque avant un prêt, et à un investisseur avant d’investir.', 'Useful to a bank before a loan, and to an investor before investing.')],
         who=('Les banques, les investisseurs, et les entreprises qui veulent prouver leur sérieux.',
              'Banks, investors, and businesses that want to prove they are reliable.'), status=None),
    dict(anchor='kame-registre', key='registre', name='KAME Registre', kind=('Blockchain', 'Blockchain'),
         short=("Registre des entreprises et des acteurs de l'écosystème.", 'Register of businesses and ecosystem players.'),
         lead=('Grâce à la blockchain, vos dossiers et vos échanges restent traçables et vérifiables par chaque partie.',
               'Thanks to blockchain, your records and exchanges remain traceable and verifiable by every party.'),
         points=[('Un registre des entreprises et des acteurs de l’écosystème.', 'A register of businesses and ecosystem players.'),
                 ('Un historique des dossiers et des échanges qui ne peut pas être modifié en secret.', 'A history of records and exchanges that cannot be changed in secret.'),
                 ('Chaque partie peut vérifier les informations partagées.', 'Every party can check the information shared.')],
         who=('Les entreprises, les investisseurs et les partenaires qui partagent des dossiers.', 'Businesses, investors and partners who share records.'),
         status=('En construction', 'Under construction')),
    dict(anchor='kame-agro', key='agro', name='KAME Agro', kind=('AgriTech', 'AgriTech'),
         short=('Solutions pour une agriculture connectée, qui relie les agriculteurs aux services dont ils ont besoin.', 'Solutions for connected agriculture, linking farmers to the services they need.'),
         lead=('Notre outil AgriTech accompagne les agriculteurs, les entreprises et les commerçants du secteur agricole avec des outils numériques adaptés à leur activité.',
               'Our AgriTech tool supports farmers, businesses and merchants in the agricultural sector with digital tools suited to their activity.'),
         points=[('Suivi de la production, des stocks et des ventes.', 'Tracking of production, stock and sales.'),
                 ('Pensé pour les personnes peu à l’aise avec la technologie.', 'Designed for people who are not comfortable with technology.'),
                 ('Un lien vers les services dont les agriculteurs ont besoin.', 'A link to the services farmers need.')],
         who=('Les agriculteurs, les coopératives, et les entreprises et commerçants du secteur agricole.',
              'Farmers, cooperatives, and businesses and merchants in the agricultural sector.'), status=None),
]


def tool_card(t, i):
    status = ('<span class="pill-soon">%s</span>' % T(*t['status'])) if t['status'] else ''
    pts = ''.join('<li>%s<span>%s</span></li>' % (icon('check', 18, 2.2), T(*pt)) for pt in t['points'])
    detail = ('<div class="tc-detail"><div class="td-head"><span class="td-ic">%s</span><div><p class="td-kind">%s</p><h2 class="td-name">%s</h2></div>%s</div>'
              '<p class="td-lead">%s</p><h3 class="td-sub">%s</h3><ul class="td-points">%s</ul>'
              '<h3 class="td-sub">%s</h3><p class="td-who">%s</p>'
              '<p class="td-expert">%s<span>%s <a href="experts.html">%s</a></span></p>'
              '<div class="td-actions"><a class="btn btn-primary" href="entreprise.html#demande">%s</a><a class="btn btn-outline" href="contact.html">%s</a></div></div>'
              % (icon(t['key'], 30), T(*t['kind']), t['name'], status, T(*t['lead']),
                 T('Ce que fait %s' % t['name'], 'What %s does' % t['name']), pts, T('Pour qui ?', 'Who is it for?'), T(*t['who']),
                 icon('users', 20, 2), T('Une fois l’outil en place, nos experts vous aident à lire vos résultats et à décider de la suite.',
                                         'Once the tool is in place, our experts help you read your results and decide what comes next.'),
                 T('Nos experts', 'Our experts'), T('Demander une démonstration', 'Request a demo'), T('Contactez-nous', 'Contact us')))
    return ('<article class="tool-card spot" id="%s" data-reveal data-delay="%d"><div class="tc-top"><span class="tc-ic">%s</span>%s</div>'
            '<p class="tc-kind">%s</p><h3 class="tc-name">%s</h3><p class="tc-desc">%s</p>'
            '<details class="tc-more"><summary class="tc-open"><span>%s</span>%s</summary>%s</details></article>'
            % (t['anchor'], i % 3, icon(t['key'], 26), status, T(*t['kind']), t['name'], T(*t['short']),
               T('Voir le détail', 'See details'), icon('arrow', 18, 2), detail))


def tool_sheet():
    return ('<dialog class="tool-sheet" id="tool-sheet"><div class="ts-inner">'
            '<button class="ts-close" type="button" data-sheet-close %s>%s</button>'
            '<div class="ts-body" data-sheet-body></div>'
            '<div class="ts-nav"><button type="button" class="ts-btn" data-sheet-prev>%s<span>%s</span></button>'
            '<button type="button" class="ts-btn" data-sheet-next><span>%s</span>%s</button></div></div></dialog>'
            % (bi_attr('aria-label', 'Fermer', 'Close'), icon('close', 22, 2), icon('left', 18, 2.2), T('Outil précédent', 'Previous tool'),
               T('Outil suivant', 'Next tool'), icon('right', 18, 2.2)))


def build_service_pages():
    # 1. Outils KAME
    hero = page_hero(T('Outils KAME', 'KAME tools'), T('Outils & services', 'Tools & services'),
                     T('Les outils KAME', 'The KAME tools'),
                     T('Des outils pour identifier, vérifier, analyser et faire grandir les activités de nos membres. Certains sont encore en construction : chaque lancement sera annoncé.',
                       "Tools to identify, verify, analyse and grow our members' activities. Some are still under construction: each launch will be announced."),
                     '<a class="btn btn-light" href="entreprise.html#demande">%s</a><a class="btn btn-outline-light" href="#outils-liste">%s</a>'
                     % (T('Demander une démonstration', 'Request a demo'), T('Découvrir les outils', 'Explore the tools')),
                     profile_visual('grid'))
    main = (hero + '<section class="section" id="outils-liste"><div class="container">%s<div class="tool-grid">%s</div></div></section>' % (
        section_head(('Nos outils', 'Our tools'), ('Cliquez sur un outil pour voir le détail : ce qu’il fait, pour qui, et comment l’essayer.',
                                                   'Click a tool to see the details: what it does, who it is for, and how to try it.')),
        ''.join(tool_card(t, i) for i, t in enumerate(TOOL_PAGE))) +
        tool_sheet() +
        cta_strip(('Quels sont les outils qui vous conviennent ?', 'Which tools suit you?'),
                  ('Dites-nous votre activité : nous vous indiquerons les outils utiles.', 'Tell us about your activity: we will tell you which tools are useful.'),
                  'contact.html', ('Contactez-nous', 'Contact us')))
    page('outils.html', 'Outils KAME | KAME GROUP', 'KAME tools | KAME GROUP',
         'Les outils KAME : identité numérique, vérification, analyse de données, score de fiabilité, registre et agriculture connectée.', main)

    # 2. Services
    services = [
        ('ux-ui', 'design', ('Design UX et UI', 'UX and UI design'),
         ('Des interfaces claires et agréables pour vos clients, vos équipes et vos partenaires.', 'Clear, pleasant interfaces for your customers, teams and partners.'), None, None),
        ('developpement', 'code', ('Développement logiciel', 'Software development'),
         ('Applications web et mobiles sur mesure, reliées à vos outils existants.', 'Custom web and mobile applications, connected to your existing tools.'), None, None),
        ('intelligence-artificielle', 'bulb', ('Intelligence artificielle', 'Artificial intelligence'),
         ('Assistants, analyses automatiques et aide à la décision, adaptés à votre activité.', 'Assistants, automatic analysis and decision support, tailored to your business.'), None, None),
        ('nos-experts', 'users', ('Nos experts', 'Our experts'),
         ('Une fois vos outils en place, des spécialistes vous aident à lire vos résultats et à décider de la suite.', 'Once your tools are in place, specialists help you read your results and decide what comes next.'),
         'experts.html', ('Découvrir nos experts', 'Discover our experts')),
    ]
    hero = page_hero(T('Services', 'Services'), T('Outils & services', 'Tools & services'),
                     T('Nos services pour les entreprises', 'Our services for businesses'),
                     T('Au-delà de nos outils, nous concevons et accompagnons vos projets numériques : design, développement et intelligence artificielle.',
                       'Beyond our tools, we design and support your digital projects: design, development and artificial intelligence.'),
                     '<a class="btn btn-light" href="contact.html">%s</a>' % T('Contactez-nous', 'Contact us'),
                     profile_visual('design'))
    main = (hero + '<section class="section"><div class="container">%s%s</div></section>' % (
        section_head(('Ce que nous faisons pour vous', 'What we do for you')),
        svc_cards(services)) +
        cta_strip(('Un projet à lancer ?', 'A project to start?'),
                  ('Décrivez-nous votre besoin, nous revenons vers vous rapidement.', 'Describe your need, we will get back to you quickly.'),
                  'contact.html', ('Contactez-nous', 'Contact us')))
    page('services.html', 'Services | KAME GROUP', 'Services | KAME GROUP',
         'Services KAME GROUP pour les entreprises : design UX et UI, développement logiciel, intelligence artificielle et accompagnement par nos experts.', main)

    # 3. Nos experts : ils interviennent une fois les outils en place, pour expliquer les résultats
    areas = [
        ('plan-investissement', 'trend', ("Plan d'investissement", 'Investment plan'),
         ('Structurer un projet, chiffrer ses besoins et préparer les dossiers pour les investisseurs et les banques.', 'Structure a project, cost its needs and prepare files for investors and banks.'), None, None),
        ('plan-budgetaire', 'pie', ('Plan budgétaire', 'Budget plan'),
         ('Construire un budget réaliste, suivre les dépenses et les recettes, anticiper la trésorerie.', 'Build a realistic budget, track spending and income, plan cash flow.'), None, None),
        ('organisation', 'briefcase', ('Organisation et processus', 'Organisation and processes'),
         ('Mettre en place des méthodes de travail simples, des documents à jour et des rôles clairs.', 'Set up simple working methods, up-to-date documents and clear roles.'), None, None),
        ('conformite', 'shield', ('Conformité et réformes', 'Compliance and reforms'),
         ('Suivre les réformes qui vous concernent, préparer vos documents et vos déclarations.', 'Follow the reforms that concern you, prepare your documents and filings.'), None, None),
        ('donnees', 'data', ('Données et analyse', 'Data and analysis'),
         ('Exploiter vos données pour mieux décider, avec des indicateurs compréhensibles par tous.', 'Use your data to decide better, with indicators everyone can understand.'), None, None),
        ('partenariats', 'partner', ('Partenariats', 'Partnerships'),
         ('Vous relier aux bons partenaires, banques, fintechs et institutions, selon votre projet.', 'Connect you with the right partners, banks, fintechs and institutions, for your project.'), None, None),
    ]
    how = [(('Vous utilisez les outils KAME', 'You use the KAME tools'),
            ('KAME Data, KAME Score, KAME Check… vos résultats apparaissent dans votre espace.', 'KAME Data, KAME Score, KAME Check… your results appear in your space.')),
           (('Un expert lit les résultats avec vous', 'An expert reads the results with you'),
            ('Il vous explique ce que disent vos chiffres et vous aide à choisir les fonctions utiles à votre activité.', 'They explain what your figures say and help you choose the features that matter for your business.')),
           (('Vous repartez avec un plan clair', 'You leave with a clear plan'),
            ("Investissement, budget, organisation ou conformité : vous savez quoi faire ensuite.", 'Investment, budget, organisation or compliance: you know what to do next.'))]
    f = Form('demande-expert')
    form = f.wrap(
        f.row(f.inp('entreprise', 'Entreprise', 'Company', req=True, ac='organization'), f.inp('nom', 'Nom et prénom', 'Full name', req=True, ac='name')) +
        f.row(f.inp('email', 'E-mail', 'Email', 'email', req=True, ac='email'), f.inp('telephone', 'Téléphone', 'Phone', 'tel', req=True, ac='tel')) +
        f.sel('besoin', 'Votre besoin', 'Your need', [('investissement', "Plan d'investissement", 'Investment plan'), ('budget', 'Plan budgétaire', 'Budget plan'),
              ('organisation', 'Organisation et processus', 'Organisation and processes'), ('conformite', 'Conformité et réformes', 'Compliance and reforms'),
              ('donnees', 'Données et analyse', 'Data and analysis'), ('partenariat', 'Partenariats', 'Partnerships')], req=True) +
        f.area('message', 'Décrivez votre projet (facultatif)', 'Describe your project (optional)'),
        submit=('Contacter un expert', 'Contact an expert'))
    hero = page_hero(T('Nos experts', 'Our experts'), T('Outils & services', 'Tools & services'),
                     T('Des experts pour lire vos résultats', 'Experts to read your results'),
                     T('Une fois vos outils KAME en place, nos experts vous aident à comprendre vos résultats, à choisir ce dont vous avez besoin et à décider de la suite. Ce sont des professionnels de notre réseau de partenaires.',
                       'Once your KAME tools are in place, our experts help you understand your results, choose what you need and decide what comes next. They are professionals from our partner network.'),
                     '<a class="btn btn-light" href="#demande">%s</a>' % T('Être mis en relation', 'Get connected'),
                     profile_visual('experts'))
    main = (hero +
            '<section class="section"><div class="container">%s%s</div></section>' % (
                section_head(('Comment nos experts vous accompagnent', 'How our experts support you')), timeline(how)) +
            '<section class="section bg-soft"><div class="container">%s%s</div></section>' % (
                section_head(('Ce que nos experts peuvent faire', 'What our experts can do')), svc_cards(areas)) +
            form_section(form, ('Demander une mise en relation', 'Request an introduction'),
                         ('Laissez vos coordonnées et votre besoin : un expert vous contacte.', 'Leave your details and your need: an expert will contact you.'),
                         eyebrow=('Nos experts', 'Our experts')))
    page('experts.html', 'Nos experts | KAME GROUP', 'Our experts | KAME GROUP',
         "Nos experts KAME GROUP : plan d'investissement, plan budgétaire, organisation, conformité, données et partenariats.", main)


def narrative_block(items, title, lead):
    # Contexte / Problématique / Solution, réutilisable sur les pages publiques
    cards = ''.join('<article class="narr-card" data-reveal data-delay="%d"><span class="narr-num">%s</span><h3>%s</h3><p>%s</p></article>'
                    % (i % 4, n, T(*t), T(*d)) for i, (n, t, d) in enumerate(items))
    return ('<section class="section" id="contexte"><div class="container">%s<div class="narr-grid">%s</div></div></section>'
            % (section_head(title, lead), cards))


def tabs(label, items):
    # Onglets (un par public) ; sans JavaScript, tous les contenus restent visibles les uns sous les autres
    tl = ''.join('<button class="tab" role="tab" type="button" id="tab-%s" aria-controls="panel-%s" aria-selected="%s" tabindex="%s">%s<span>%s</span></button>'
                 % (tid, tid, 'true' if i == 0 else 'false', '0' if i == 0 else '-1', icon(ic, 20, 1.9), T(*lab)) for i, (tid, ic, lab, _) in enumerate(items))
    panels = ''.join('<div class="tab-panel" role="tabpanel" id="panel-%s" aria-labelledby="tab-%s" tabindex="0">%s</div>' % (tid, tid, html)
                     for tid, ic, lab, html in items)
    return ('<div class="tabs" data-tabs><div class="tab-list" role="tablist" %s><span class="tab-ink" aria-hidden="true"></span>%s</div>'
            '<div class="tab-panels">%s</div></div>' % (bi_attr('aria-label', label[0], label[1]), tl, panels))


def pillars(items):
    return '<div class="pillars">%s</div>' % ''.join(
        '<a class="pillar spot" href="%s" data-reveal data-delay="%d"><span class="svc-icon">%s</span><h3>%s</h3><p>%s</p><span class="svc-link">%s %s</span></a>'
        % (href, i % 3, icon(ic, 26), T(*t), T(*d), T(*lk), icon('arrow', 16, 2)) for i, (href, ic, t, d, lk) in enumerate(items))


def build_more_pages():
    # ---- Notre processus : un onglet par public, puis les paiements (jamais par KAME)
    inv = [(('Créez votre compte', 'Create your account'), ('Vous vous inscrivez par e-mail ou avec votre compte Google. Notre équipe vérifie votre inscription.', 'You sign up by email or with your Google account. Our team reviews your registration.')),
           (('Choisissez une entreprise', 'Choose a business'), ('Vous consultez les entreprises évaluées avec KAME Score et KAME Check, et vous demandez les documents qui manquent.', 'You review businesses assessed with KAME Score and KAME Check, and ask for any missing documents.')),
           (('Investissez par un prestataire agréé', 'Invest through a licensed provider'), ("Vous investissez par une banque ou un opérateur de paiement partenaire. Les fonds ne passent jamais par KAME.", 'You invest through a partner bank or payment operator. Funds never pass through KAME.')),
           (('Suivez votre investissement', 'Follow your investment'), ("Votre espace vous montre l'évolution des entreprises que vous accompagnez.", 'Your space shows how the businesses you back are doing.'))]
    ent = [(('Créez votre compte', 'Create your account'), ('Vous décrivez votre activité ; notre équipe vérifie votre inscription avant d’ouvrir votre espace.', 'You describe your business; our team reviews your registration before opening your space.')),
           (('Faites le point avec nos outils', 'Take stock with our tools'), ('KAME Data, KAME Check et KAME Score analysent vos finances, vos documents et votre conformité.', 'KAME Data, KAME Check and KAME Score analyse your finances, documents and compliance.')),
           (('Construisez votre plan avec un expert', 'Build your plan with an expert'), ("Un expert lit vos résultats avec vous : plan d'investissement, budget, organisation.", 'An expert reads your results with you: investment plan, budget, organisation.')),
           (('Rencontrez vos financeurs', 'Meet your funders'), ('Votre dossier à jour est visible des investisseurs et des partenaires adaptés.', 'Your up-to-date file is visible to the right investors and partners.'))]
    par = [(('Présentez votre structure', 'Present your organisation'), ('Vous nous décrivez votre activité et les services que vous proposez.', 'You describe your activity and the services you offer.')),
           (('Définissons l’intégration', 'Define the integration'), ("Nous choisissons ensemble le mode d'échange : rapport, accès ou connexion technique.", 'Together we choose how we exchange: reports, access or a technical connection.')),
           (('Lancez un projet pilote', 'Run a pilot project'), ('Nous testons ensemble sur un périmètre limité, avant tout engagement large.', 'We test together on a limited scope before any wide commitment.')),
           (('Déployez auprès des membres', 'Roll out to members'), ('Vos solutions sont proposées à nos membres, qui choisissent librement avec qui travailler.', 'Your solutions are offered to our members, who freely choose whom to work with.'))]
    tab_html = tabs(('Le processus selon votre profil', 'The process for your profile'), [
        ('investisseurs', 'investor', ('Investisseurs', 'Investors'), timeline(inv)),
        ('entreprises', 'business', ('Entreprises', 'Businesses'), timeline(ent)),
        ('partenaires', 'partner', ('Partenaires', 'Partners'), timeline(par)),
    ])
    payflow = ('<div class="pay-wrap"><div class="payflow" data-reveal>'
               '<div class="pf-node"><span class="pf-ic">%s</span><strong>%s</strong><small>%s</small></div>'
               '<div class="pf-link" aria-hidden="true"><span></span></div>'
               '<div class="pf-node pf-main"><span class="pf-ic">%s</span><strong>%s</strong><small>%s</small></div>'
               '<div class="pf-link" aria-hidden="true"><span></span></div>'
               '<div class="pf-node"><span class="pf-ic">%s</span><strong>%s</strong><small>%s</small></div></div>'
               '<div class="pf-kame" data-reveal><img src="assets/img/kame-symbole.png" alt="" width="34" height="44"><p>%s</p></div></div>'
               % (icon('investor', 26), T('Vous', 'You'), T('Investisseur ou client', 'Investor or customer'),
                  icon('shield', 26), T('Prestataire agréé', 'Licensed provider'), T('Banque ou opérateur de paiement', 'Bank or payment operator'),
                  icon('business', 26), T("L'entreprise", 'The business'), T('Qui reçoit les fonds', 'Which receives the funds'),
                  T("<strong>KAME GROUP</strong> fournit les informations et les outils (KAME Score, KAME Check, suivi), <strong>jamais les fonds</strong>. KAME ne détient ni ne gère l'argent de ses membres. Nos partenaires de paiement seront bientôt annoncés.",
                    '<strong>KAME GROUP</strong> provides the information and the tools (KAME Score, KAME Check, follow-up), <strong>never the funds</strong>. KAME neither holds nor manages its members\' money. Our payment partners will be announced soon.')))
    main = (page_hero(T('Notre processus', 'Our process'), T('Le groupe', 'The group'), T('Notre processus', 'Our process'),
                      T('Comment ça marche, étape par étape, selon votre profil : investisseur, entreprise ou partenaire. Et comment se passent les paiements.',
                        'How it works, step by step, for your profile: investor, business or partner. And how payments work.'),
                      '<a class="btn btn-light" href="#etapes">%s</a><a class="btn btn-outline-light" href="#paiements">%s</a>'
                      % (T('Voir les étapes', 'See the steps'), T('Les paiements', 'Payments')),
                      profile_visual('list')) +
            '<section class="section" id="etapes"><div class="container">%s%s</div></section>' % (
                section_head(('Comment ça marche', 'How it works'), ('Choisissez votre profil pour voir les étapes.', 'Choose your profile to see the steps.')), tab_html) +
            '<section class="section bg-soft" id="paiements"><div class="container">%s%s</div></section>' % (
                section_head(('Comment se passent les paiements ?', 'How do payments work?'),
                             ('Les paiements ne passent jamais par KAME GROUP : ils sont traités par des prestataires tiers agréés.',
                              'Payments never pass through KAME GROUP: they are processed by licensed third-party providers.')), payflow) +
            cta_strip(('Une question sur le processus ?', 'A question about the process?'),
                      ('Notre équipe vous explique chaque étape.', 'Our team will walk you through each step.'), 'contact.html', ('Contactez-nous', 'Contact us')))
    page('processus.html', 'Notre processus | KAME GROUP', 'Our process | KAME GROUP',
         'Comment ça marche chez KAME GROUP : le parcours pour les investisseurs, les entreprises et les partenaires, et qui traite les paiements.', main)

    # ---- Nos valeurs : quatre valeurs, et ce qu'elles changent concrètement
    vals = [('shield', 'Confiance', 'Trust', 'Construire des relations fiables et durables.', 'Building reliable, lasting relationships.',
             'Chaque entreprise présentée est évaluée avec les mêmes règles, et chaque investisseur sait sur quoi il s’engage.',
             'Every business presented is assessed under the same rules, and every investor knows what they are committing to.'),
            ('bulb', 'Innovation', 'Innovation', 'Créer des réponses utiles aux besoins réels.', 'Creating useful answers to real needs.',
             'Nous construisons des outils simples, pensés pour les réalités du Gabon : commerçants, agriculteurs, PME.',
             'We build simple tools designed for the realities of Gabon: merchants, farmers, SMEs.'),
            ('check', 'Intégrité', 'Integrity', 'Agir avec honnêteté et responsabilité.', 'Acting with honesty and responsibility.',
             "Nous ne détenons jamais l'argent de nos membres et nous ne promettons aucun rendement.",
             "We never hold our members' money and we promise no returns."),
            ('partner', 'Collaboration', 'Collaboration', 'Faire progresser les idées et les équipes ensemble.', 'Moving ideas and teams forward together.',
             'Comme les abeilles d’une ruche, investisseurs, entreprises, partenaires et experts avancent ensemble.',
             'Like bees in a hive, investors, businesses, partners and experts move forward together.')]
    cards = ''.join('<article class="value-card spot" data-reveal data-delay="%d"><span class="vc-num">0%d</span><span class="svc-icon">%s</span>'
                    '<h3>%s</h3><p class="vc-tag">%s</p><p>%s</p></article>'
                    % (i % 2, i + 1, icon(ic, 26), T(fr, en), T(tfr, ten), T(cfr, cen)) for i, (ic, fr, en, tfr, ten, cfr, cen) in enumerate(vals))
    hero = page_hero(T('Nos valeurs', 'Our values'), T('Qui nous sommes', 'Who we are'), T('Nos valeurs', 'Our values'),
                     T('Ce qui guide chacune de nos décisions, des outils que nous construisons aux partenaires que nous choisissons.',
                       'What guides each of our decisions, from the tools we build to the partners we choose.'),
                     '<a class="btn btn-light" href="processus.html">%s</a>' % T('Notre processus', 'Our process'),
                     profile_visual('heart'))
    main = (hero + '<section class="section"><div class="container">%s<div class="value-grid">%s</div></div></section>' % (
        section_head(('Ce qui nous guide', 'What guides us')), cards) +
        '<section class="section bg-soft"><div class="container">%s%s</div></section>' % (
            section_head(('Nos engagements', 'Our commitments')),
            svc_cards([('engagement-fonds', 'lock', ('Les fonds ne passent jamais par KAME', 'Funds never pass through KAME'),
                        ('Les paiements sont traités par des prestataires tiers agréés.', 'Payments are processed by licensed third-party providers.'), 'processus.html#paiements', ('Les paiements', 'Payments')),
                       ('engagement-rendement', 'info', ('Aucun rendement garanti', 'No guaranteed returns'),
                        ("Nous donnons des informations fiables ; la décision d'investir vous appartient.", 'We provide reliable information; the decision to invest is yours.'), None, None),
                       ('engagement-regles', 'check', ('Les mêmes règles pour tous', 'The same rules for everyone'),
                        ('Chaque entreprise est évaluée selon les mêmes critères.', 'Every business is assessed against the same criteria.'), None, None),
                       ('engagement-donnees', 'shield', ('Vos données protégées', 'Your data protected'),
                        ('Aucun cookie publicitaire, et vos droits respectés.', 'No advertising cookies, and your rights respected.'), 'confidentialite.html', ('Confidentialité', 'Privacy'))])) +
        cta_strip(('Vous partagez nos valeurs ?', 'Do you share our values?'),
                  ('Rejoignez KAME GROUP, comme membre, partenaire ou membre de l’équipe.', 'Join KAME GROUP as a member, partner or team member.'),
                  'talent.html', ('Travailler avec nous', 'Work with us')))
    page('valeurs.html', 'Nos valeurs | KAME GROUP', 'Our values | KAME GROUP',
         'Les valeurs de KAME GROUP : confiance, innovation, intégrité et collaboration.', main)

    # ---- Talent : candidatures spontanées, et lien vers les formations
    f = Form('candidature-talent')
    form = f.wrap(
        f.row(f.inp('nom', 'Nom et prénom', 'Full name', req=True, ac='name'), f.inp('email', 'E-mail', 'Email', 'email', req=True, ac='email')) +
        f.row(f.inp('telephone', 'Téléphone', 'Phone', 'tel', ac='tel'), f.inp('ville', 'Ville', 'City', ac='address-level2')) +
        f.sel('domaine', 'Votre domaine', 'Your field', [('tech', 'Technologie et développement', 'Technology and development'), ('data', 'Données et analyse', 'Data and analysis'),
              ('marketing', 'Marketing et communication', 'Marketing and communication'), ('juridique', 'Juridique et conformité', 'Legal and compliance'),
              ('finance', 'Finance et comptabilité', 'Finance and accounting'), ('autre', 'Autre', 'Other')]) +
        f.area('message', 'Présentez-vous en quelques lignes (facultatif)', 'Introduce yourself in a few lines (optional)'),
        submit=('Envoyer ma candidature', 'Send my application'))
    hero = page_hero(T('Talent', 'Talent'), T('Rejoindre KAME', 'Join KAME'), T('Travaillez avec nous', 'Work with us'),
                     T('Nous cherchons des personnes curieuses, rigoureuses et qui aiment construire des outils utiles. Envoyez-nous votre profil, même sans offre précise.',
                       'We look for curious, rigorous people who enjoy building useful tools. Send us your profile, even without a specific job.'),
                     '<a class="btn btn-light" href="#demande">%s</a><a class="btn btn-outline-light" href="formations.html">%s</a>'
                     % (T('Envoyer ma candidature', 'Send my application'), T('Nos formations', 'Our training')),
                     profile_visual('talent'))
    main = (hero +
            '<section class="section"><div class="container">%s%s</div></section>' % (
                section_head(('Les profils que nous recherchons', 'The profiles we are looking for'),
                             ('Nous n’avons pas d’offre ouverte pour le moment, mais nous étudions chaque candidature.', 'We have no open position at the moment, but we review every application.')),
                svc_cards([('profil-tech', 'code', ('Technologie et développement', 'Technology and development'), ('Construire et sécuriser la plateforme KAME.', 'Build and secure the KAME platform.'), None, None),
                           ('profil-data', 'data', ('Données et analyse', 'Data and analysis'), ('Donner du sens aux chiffres des entreprises.', "Make sense of businesses' figures."), None, None),
                           ('profil-marketing', 'chat', ('Marketing et communication', 'Marketing and communication'), ('Faire connaître KAME auprès de nos publics.', 'Make KAME known to our audiences.'), None, None),
                           ('profil-juridique', 'shield', ('Juridique, conformité et finance', 'Legal, compliance and finance'), ('Garder KAME fiable et conforme.', 'Keep KAME reliable and compliant.'), None, None)])) +
            '<section class="section bg-soft"><div class="container"><div class="feature-band spot" data-reveal><span class="svc-icon">%s</span><div><p class="eyebrow">%s</p>'
            '<h2 class="title h2">%s</h2><p class="lead">%s</p></div><a class="btn btn-outline" href="formations.html">%s %s</a></div></div></section>' % (
                icon('book', 26), T('Formations', 'Training'), T('Former les talents de demain', "Training tomorrow's talent"),
                T('Nous préparons des formations pour les équipes de nos entreprises membres : outils KAME, digitalisation des documents, paiements numériques.',
                  "We are preparing training for our member businesses' teams: KAME tools, digitising documents, digital payments."),
                T('Découvrir', 'Learn more'), icon('arrow', 16, 2)) +
            form_section(form, ('Candidature spontanée', 'Spontaneous application'),
                         ('Nous étudions chaque profil et revenons vers les candidats retenus.', 'We review every profile and get back to shortlisted candidates.'),
                         eyebrow=('Rejoindre l’équipe', 'Join the team')))
    page('talent.html', 'Talent | KAME GROUP', 'Talent | KAME GROUP',
         'Rejoindre KAME GROUP : candidatures spontanées pour les profils techniques, data, juridiques et marketing.', main)

    # ---- Contact (visiteurs sans compte) : coordonnées puis formulaire
    f = Form('contact')
    form = f.wrap(
        f.row(f.inp('nom', 'Nom et prénom', 'Full name', req=True, ac='name'), f.inp('email', 'E-mail', 'Email', 'email', req=True, ac='email')) +
        f.row(f.inp('telephone', 'Téléphone', 'Phone', 'tel', req=True, ac='tel'), f.inp('entreprise', 'Entreprise (facultatif)', 'Company (optional)', ac='organization')) +
        f.sel('sujet', 'Votre demande', 'Your request', [('inscription', 'Créer un compte ou devenir membre', 'Create an account or become a member'),
              ('demo', 'Demander une démonstration', 'Request a demo'), ('partenariat', 'Proposer un partenariat', 'Propose a partnership'),
              ('investir', 'Investir', 'Invest'), ('autre', 'Autre question', 'Other question')], req=True) +
        f.area('message', 'Votre message', 'Your message', req=True),
        submit=('Envoyer', 'Send'))
    hero = page_hero(T('Contact', 'Contact'), T('Nous contacter', 'Get in touch'), T('Contact us', 'Contact us'),
                     T('Vous voulez rejoindre KAME GROUP ou en savoir plus ? Laissez-nous vos coordonnées, nous vous répondons rapidement.',
                       'Want to join KAME GROUP or learn more? Leave your details and we will reply quickly.'),
                     '<a class="btn btn-light" href="#contact-form">%s</a>' % T('Envoyer un message', 'Send a message'),
                     profile_visual('chat'))
    main = (hero + '<section class="section" id="contact-form"><div class="container"><div class="two-col">'
            '<div class="contact-aside" data-reveal><p class="eyebrow">%s</p><h2 class="title h2">%s</h2><span class="bar" aria-hidden="true"></span>'
            '<div class="contact-lines">%s</div><p class="small">%s</p><p class="small" data-guest>%s <a href="connexion.html">%s</a></p></div>'
            '<div class="form-card" data-reveal data-delay="1">%s</div></div></div></section>' % (
                T('Contact', 'Contact'), T('Parlons-en', "Let's talk"), contact_lines(),
                T('Nous répondons aux messages en français et en anglais.', 'We answer messages in French and English.'),
                T('Déjà membre ?', 'Already a member?'), T('Se connecter', 'Log in'), form))
    page('contact.html', 'Contact | KAME GROUP', 'Contact | KAME GROUP',
         'Contactez KAME GROUP : e-mail, téléphone et formulaire pour rejoindre la plateforme, demander une démonstration ou proposer un partenariat.', main)

    # ---- À propos
    hero = page_hero(T('À propos', 'About us'), T('Le groupe', 'The group'), T('À propos de KAME GROUP', 'About KAME GROUP'),
                     T('Une fintech gabonaise, basée à Libreville, qui relie la confiance entre investisseurs et entreprises.',
                       'A Gabonese fintech, based in Libreville, connecting trust between investors and businesses.'),
                     '<a class="btn btn-light" href="#mission">%s</a><a class="btn btn-outline-light" href="contact.html">%s</a>'
                     % (T('Notre mission', 'Our mission'), T('Contact us', 'Contact us')),
                     profile_visual('brand'))
    mission = ('<section class="section" id="mission"><div class="container mission-grid"><div data-reveal><p class="eyebrow">%s</p>'
               '<h2 class="mission-statement">%s</h2></div><div class="mission-text" data-reveal data-delay="1"><p class="lead">%s</p><p>%s</p></div></div></section>'
               % (T('Notre mission', 'Our mission'), T('Relier la confiance entre investisseurs et entreprises.', 'Connecting trust between investors and businesses.'),
                  T('KAME GROUP aide chaque entreprise, au Gabon comme ailleurs, à grandir avec des outils fiables, des experts et des documents à jour.',
                    'KAME GROUP helps every business, in Gabon and beyond, grow with reliable tools, experts and up-to-date documents.'),
                  T('Nous ouvrons aussi aux investisseurs de tous pays un cadre clair pour investir dans les entreprises qui en ont besoin. KAME GROUP est une entreprise en ligne, basée à Libreville, qui travaille avec ses membres où qu’ils soient.',
                    'We also give investors from any country a clear framework to invest in the businesses that need them. KAME GROUP is an online company, based in Libreville, working with its members wherever they are.')))
    what = ('<section class="section bg-soft"><div class="container">%s%s</div></section>'
            % (section_head(('Ce que nous faisons', 'What we do')),
               pillars([('outils.html', 'grid', ('Des outils', 'Tools'), ('KAME ID, KAME Check, KAME Data, KAME Score… pour identifier, vérifier et analyser.', 'KAME ID, KAME Check, KAME Data, KAME Score… to identify, verify and analyse.'), ('Nos outils', 'Our tools')),
                        ('experts.html', 'users', ('Des experts', 'Experts'), ('Pour lire les résultats de vos outils et décider de la suite.', 'To read the results of your tools and decide what comes next.'), ('Nos experts', 'Our experts')),
                        ('partenaires.html', 'partner', ('Un réseau de partenaires', 'A partner network'), ('Banques, fintechs, experts et institutions au service de nos membres.', 'Banks, fintechs, experts and institutions serving our members.'), ('Nos partenaires', 'Our partners'))])))
    bee = ('<section class="section"><div class="container bee-band" data-reveal><div class="bee-mark"><img src="assets/img/kame-symbole.png" alt="" width="90" height="116"></div>'
           '<div><p class="eyebrow">%s</p><h2 class="title h2">%s</h2><p class="lead">%s</p></div></div></section>'
           % (T('Notre symbole', 'Our symbol'), T('Pourquoi une abeille ?', 'Why a bee?'),
              T('Les abeilles travaillent ensemble, en harmonie : chacune a son rôle, et toute la ruche en profite. C’est l’image de KAME GROUP : investisseurs, entreprises, partenaires et experts qui avancent ensemble.',
                'Bees work together in harmony: each has its role, and the whole hive benefits. That is the image of KAME GROUP: investors, businesses, partners and experts moving forward together.')))
    commit = ('<section class="section bg-soft"><div class="container">%s%s<p class="center-link" data-reveal><a class="btn btn-outline" href="valeurs.html">%s %s</a></p></div></section>'
              % (section_head(('Nos engagements', 'Our commitments')),
                 svc_cards([('a-fonds', 'lock', ('Les fonds ne passent jamais par KAME', 'Funds never pass through KAME'), ('Les paiements sont traités par des prestataires tiers agréés.', 'Payments are processed by licensed third-party providers.'), None, None),
                            ('a-rendement', 'info', ('Aucun rendement garanti', 'No guaranteed returns'), ("La décision d'investir vous appartient.", 'The decision to invest is yours.'), None, None),
                            ('a-regles', 'check', ('Les mêmes règles pour tous', 'The same rules for everyone'), ('Chaque entreprise est évaluée selon les mêmes critères.', 'Every business is assessed against the same criteria.'), None, None)]),
                 T('Découvrir nos valeurs', 'Discover our values'), icon('arrow', 16, 2)))
    main = (hero + mission + what + bee + commit +
            cta_strip(('Envie d’en savoir plus ?', 'Want to know more?'), ('Écrivez-nous, notre équipe vous répond.', 'Write to us, our team will reply.'),
                      'contact.html', ('Contactez-nous', 'Contact us')))
    page('a-propos.html', 'À propos | KAME GROUP', 'About us | KAME GROUP',
         'À propos de KAME GROUP, fintech gabonaise basée à Libreville : notre mission, notre approche et nos engagements.', main)

    # ---- Nos partenaires (pas de logo inventé : les emplacements restent « à venir »)
    hero = page_hero(T('Nos partenaires', 'Our partners'), T('Le groupe', 'The group'), T('Nos partenaires', 'Our partners'),
                     T('KAME GROUP met en avant les entreprises et les solutions gabonaises. Nos partenaires apportent leurs solutions à la plateforme, et nos membres choisissent avec qui travailler.',
                       'KAME GROUP showcases Gabonese businesses and solutions. Our partners bring their solutions to the platform, and our members choose whom to work with.'),
                     '<a class="btn btn-light" href="partenaire.html">%s</a><a class="btn btn-outline-light" href="#modele">%s</a>'
                     % (T('Devenir partenaire', 'Become a partner'), T('Comment ça marche', 'How it works')),
                     profile_visual('partner'))
    model = timeline([(('Un appel à collaboration', 'A call for collaboration'), ('Nous lançons des appels quand nos membres ont un besoin : paiements, conformité, formation…', 'We launch calls when our members have a need: payments, compliance, training…')),
                      (('Vos solutions sur la plateforme', 'Your solutions on the platform'), ('Vos services sont proposés à nos investisseurs, entreprises et commerçants, qui choisissent librement.', 'Your services are offered to our investors, businesses and merchants, who choose freely.')),
                      (('KAME complète', 'KAME fills the gaps'), ("Quand aucune solution n'existe encore au Gabon, KAME la développe elle-même.", 'When no solution exists yet in Gabon, KAME builds it itself.'))])
    kinds = svc_cards([('banques', 'building', ('Banques', 'Banks'), ('Financer les PME et accueillir les investisseurs.', 'Finance SMEs and welcome investors.'), None, None),
                       ('fintechs', 'pay', ('Fintechs et paiements', 'Fintechs and payments'), ('Encaissements, transferts et services numériques.', 'Collections, transfers and digital services.'), None, None),
                       ('experts', 'users', ('Experts et cabinets', 'Experts and firms'), ('Accompagner nos entreprises membres : juridique, fiscal, comptable, conformité.', 'Support our member businesses: legal, tax, accounting, compliance.'), None, None),
                       ('institutions', 'shield', ('Institutions et organisations', 'Institutions and organisations'), ("Soutenir l'économie locale avec nous.", 'Support the local economy with us.'), None, None),
                       ('ecoles', 'book', ('Écoles et formation', 'Schools and training'), ('Former les équipes de nos membres.', "Train our members' teams."), None, None)])
    slots = ''.join('<div class="partner-slot" data-reveal data-delay="%d"><span>%s</span></div>' % (i, T('Bientôt annoncé', 'Coming soon')) for i in range(4))
    main = (hero +
            '<section class="section" id="modele"><div class="container">%s%s</div></section>' % (section_head(('Comment fonctionne le partenariat', 'How partnership works')), model) +
            '<section class="section bg-soft"><div class="container">%s%s</div></section>' % (section_head(('Les partenaires que nous recherchons', 'The partners we are looking for')), kinds) +
            '<section class="section"><div class="container">%s<div class="partner-slots">%s</div></div></section>' % (
                section_head(('Ils nous rejoignent', 'They are joining us'), ('Nos premiers partenaires seront annoncés ici.', 'Our first partners will be announced here.')), slots) +
            cta_strip(('Votre solution peut aider nos membres ?', 'Can your solution help our members?'),
                      ('Présentez-nous votre structure : nous étudions chaque proposition.', 'Tell us about your organisation: we review every proposal.'),
                      'partenaire.html', ('Devenir partenaire', 'Become a partner')))
    page('partenaires.html', 'Nos partenaires | KAME GROUP', 'Our partners | KAME GROUP',
         'Les partenaires de KAME GROUP : banques, fintechs, experts et institutions au service des membres.', main)


def build_app_pages():
    # Merci
    main = ('<section class="page-hero" id="accueil"><div class="hex-pattern" aria-hidden="true"></div><div class="container page-hero-inner">'
            '<div class="page-hero-text" data-reveal><p class="eyebrow">KAME GROUP</p><h1>%s</h1><p class="lead">%s</p>'
            '<div class="hero-actions"><a class="btn btn-light" href="index.html">%s</a></div></div>'
            '<div class="page-hero-visual" data-reveal data-delay="1">%s</div></div>%s</section>'
            '<section class="section"><div class="container center-block"><p class="lead">%s</p></div></section>'
            % (T('Merci !', 'Thank you!'), T('Votre demande a bien été envoyée. Notre équipe vous répondra rapidement.', 'Your request has been sent. Our team will get back to you soon.'),
               T("Retour à l'accueil", 'Back to home'), profile_visual('check', 'check'), edge_svg(20, 'down'),
               T('Des solutions sûres et éclairées.', 'Secure and insightful solutions.')))
    page('merci.html', 'Merci | KAME GROUP', 'Thank you | KAME GROUP', 'Merci pour votre demande.', main, noindex=True)

    # 404
    main = ('<section class="page-hero" id="accueil"><div class="hex-pattern" aria-hidden="true"></div><div class="container page-hero-inner">'
            '<div class="page-hero-text"><p class="eyebrow">404</p><h1>%s</h1><p class="lead">%s</p>'
            '<div class="hero-actions"><a class="btn btn-light" href="index.html">%s</a></div></div></div>%s</section>'
            % (T('Page introuvable', 'Page not found'), T("Cette page n'existe pas ou a été déplacée.", 'This page does not exist or has been moved.'),
               T("Retour à l'accueil", 'Back to home'), edge_svg(20, 'down')))
    # base "/" : la page 404 garde son style même à une adresse du type /dossier/page
    page('404.html', 'Page introuvable | KAME GROUP', 'Page not found | KAME GROUP', 'Page introuvable.', main, noindex=True, base='/')


# ---------------------------------------------------------------- espace membre (Netlify Identity)
REQ = ' <span class="req" aria-hidden="true">*</span>'


def afield(prefix, n, fr, en, typ='text', req=False, ac=None, extra='', hint=None):
    a = ' autocomplete="%s"' % ac if ac else ''
    h = '<p class="field-hint">%s</p>' % T(*hint) if hint else ''
    return ('<div class="field"><label for="%s-%s">%s%s</label><input id="%s-%s" name="%s" type="%s"%s%s%s>%s</div>'
            % (prefix, n, T(fr, en), REQ if req else '', prefix, n, n, typ, ' required' if req else '', a, extra, h))


def google_button(fr, en):
    return ('<button type="button" class="btn btn-google" data-oauth="google"><span class="g-ico" aria-hidden="true">%s</span>%s</button>'
            '<p class="or"><span>%s</span></p>' % (icon('arrow', 18, 2), T(fr, en), T('ou avec votre e-mail', 'or with your email')))


def pick_profiles(prefix):
    items = ''.join(
        '<label class="pick"><input type="radio" name="profil" value="%s" required>'
        '<span class="pick-box"><span class="hex-icon">%s</span><span class="pick-name">%s</span></span></label>'
        % (ROLE_OF[p['key']], icon(p['key'], 22), T(*p['name'])) for p in PROFILES)
    opts = opt('', 'Aucun', 'None') + ''.join(opt(ROLE_OF[p['key']], p['name'][0], p['name'][1]) for p in PROFILES)
    return ('<fieldset class="field"><legend>%s%s</legend><div class="profile-pick">%s</div></fieldset>'
            '<div class="field"><label for="%s-profil2">%s</label><select id="%s-profil2" name="profil2">%s</select>'
            '<p class="field-hint">%s</p></div>'
            % (T('Votre profil', 'Your profile'), REQ, items, prefix, T('Deuxième profil (facultatif)', 'Second profile (optional)'),
               prefix, opts, T('Par exemple, une entreprise qui veut aussi devenir partenaire.', 'For example, a business that also wants to become a partner.')))


def account_details(prefix):
    agri = ''.join('<label class="check"><input type="radio" name="agriculture" value="%s" required> <span>%s</span></label>' % (v, T(fr, en))
                   for v, fr, en in AGRI_CHOICES)
    types = opt('', 'Choisir…', 'Choose…') + ''.join(opt(v, fr, en) for v, fr, en in AGRI_TYPES)
    return (afield(prefix, 'structure', 'Nom de votre entreprise ou structure', 'Name of your company or organisation', ac='organization',
                   hint=('Facultatif si vous êtes commerçant(e) indépendant(e).', 'Optional if you are an independent merchant.')) +
            '<div class="form-row">%s%s</div>' % (
                afield(prefix, 'telephone', 'Téléphone ou WhatsApp', 'Phone or WhatsApp', 'tel', True, 'tel'),
                afield(prefix, 'ville', 'Ville et pays', 'City and country', req=True, ac='address-level2')) +
            '<fieldset class="field"><legend>%s%s</legend><div class="choices">%s</div></fieldset>'
            % (T("Votre activité est-elle dans l'agriculture ?", 'Is your activity in farming?'), REQ, agri) +
            '<div class="field" data-agri-type hidden><label for="%s-agri_type">%s</label><select id="%s-agri_type" name="agri_type">%s</select></div>'
            % (prefix, T('Dans quel domaine ?', 'In which area?'), prefix, types) +
            '<div class="field"><label for="%s-activite">%s</label><textarea id="%s-activite" name="activite" rows="3"></textarea></div>'
            % (prefix, T('Présentez votre activité en quelques mots (facultatif)', 'Describe your activity in a few words (optional)'), prefix) +
            '<label class="check"><input type="checkbox" name="consentement" value="oui" required> <span>%s</span></label>'
            % T("J'ai 18 ans ou plus. J'accepte les "
                '<a href="conditions-utilisation.html" target="_blank" rel="noopener">conditions d\'utilisation</a> '
                "et que KAME GROUP utilise ces informations pour créer et vérifier mon compte, comme l'explique sa "
                '<a href="confidentialite.html" target="_blank" rel="noopener">politique de confidentialité</a>.',
                'I am 18 or older. I accept the <a href="conditions-utilisation.html" target="_blank" rel="noopener">terms of use</a> '
                'and agree that KAME GROUP may use this information to create and check my account, as explained in its '
                '<a href="confidentialite.html" target="_blank" rel="noopener">privacy policy</a>.'))


NOTIFY_FIELDS = ['nom', 'email', 'profil', 'profil2', 'structure', 'telephone', 'ville', 'agriculture', 'agri_type', 'activite', 'methode', 'langue']


def auth_page():
    tabs = ('<div class="auth-tabs" role="tablist">'
            '<button type="button" role="tab" data-show="login" aria-selected="true">%s</button>'
            '<button type="button" role="tab" data-show="signup" aria-selected="false">%s</button></div>'
            % (T('Se connecter', 'Log in'), T('Créer un compte', 'Create an account')))
    login = ('<div class="auth-panel" id="auth-login" hidden><h2>%s</h2>%s'
             '<form class="form" id="form-login">%s%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
             '<p class="auth-links"><button type="button" class="link-btn" data-show="forgot">%s</button></p>'
             '<p class="auth-switch">%s <button type="button" class="link-btn" data-show="signup">%s</button></p></div>'
             % (T('Se connecter', 'Log in'), google_button('Continuer avec Google', 'Continue with Google'),
                afield('l', 'email', 'E-mail', 'Email', 'email', True, 'email'),
                afield('l', 'password', 'Mot de passe', 'Password', 'password', True, 'current-password'),
                T('Se connecter', 'Log in'), T('Mot de passe oublié ?', 'Forgot your password?'),
                T('Pas encore membre ?', 'Not a member yet?'), T('Créer un compte', 'Create an account')))
    signup = ('<div class="auth-panel" id="auth-signup" hidden><h2>%s</h2>%s'
              '<form class="form" id="form-signup">%s%s%s%s%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
              '<p class="auth-switch">%s <button type="button" class="link-btn" data-show="login">%s</button></p></div>'
              % (T('Créer mon compte', 'Create my account'), google_button("S'inscrire avec Google", 'Sign up with Google'),
                 afield('s', 'nom', 'Nom et prénom', 'Full name', req=True, ac='name'),
                 afield('s', 'email', 'E-mail', 'Email', 'email', True, 'email'),
                 afield('s', 'password', 'Mot de passe', 'Password', 'password', True, 'new-password', ' minlength="8"',
                        ('Au moins 8 caractères.', 'At least 8 characters.')),
                 pick_profiles('s'), account_details('s'), T('Créer mon compte', 'Create my account'),
                 T('Déjà membre ?', 'Already a member?'), T('Se connecter', 'Log in')))
    complete = ('<div class="auth-panel" id="auth-complete" hidden><h2>%s</h2><p class="auth-intro">%s</p>'
                '<form class="form" id="form-complete">%s%s%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
                '<p class="auth-switch"><button type="button" class="link-btn" data-logout>%s</button></p></div>'
                % (T('Finaliser mon inscription', 'Finish signing up'),
                   T('Bienvenue ! Il nous manque quelques informations pour créer votre profil.', 'Welcome! We need a few more details to set up your profile.'),
                   afield('c', 'nom', 'Nom et prénom', 'Full name', req=True, ac='name'), pick_profiles('c'), account_details('c'),
                   T('Finaliser mon inscription', 'Finish signing up'), T("Ce n'est pas mon compte ? Se déconnecter", 'Not your account? Log out')))
    check = ('<div class="auth-panel center" id="auth-check" hidden><span class="hex-icon big">%s</span><h2>%s</h2><p>%s <strong data-check-email></strong>. %s</p>'
             '<p class="small">%s</p><button type="button" class="btn btn-outline" data-show="login">%s</button></div>'
             % (icon('mail', 28), T('Vérifiez votre boîte e-mail', 'Check your inbox'),
                T('Nous avons envoyé un lien de confirmation à', 'We have sent a confirmation link to'),
                T('Cliquez dessus pour activer votre compte. Pensez à regarder dans les spams.', 'Click it to activate your account. Remember to check your spam folder.'),
                T("Cet e-mail est envoyé par Netlify, notre hébergeur, et il est rédigé en anglais.", 'This email is sent by Netlify, our hosting provider.'),
                T('Retour à la connexion', 'Back to log in')))
    forgot = ('<div class="auth-panel" id="auth-forgot" hidden><h2>%s</h2><p class="auth-intro">%s</p>'
              '<form class="form" id="form-forgot">%s<button class="btn btn-primary btn-block" type="submit">%s</button></form>'
              '<p class="auth-switch"><button type="button" class="link-btn" data-show="login">%s</button></p></div>'
              % (T('Mot de passe oublié', 'Forgot your password'),
                 T('Indiquez votre e-mail : nous vous enverrons un lien pour choisir un nouveau mot de passe.', 'Enter your email: we will send you a link to choose a new password.'),
                 afield('f', 'email', 'E-mail', 'Email', 'email', True, 'email'), T('Envoyer le lien', 'Send the link'), T('Retour à la connexion', 'Back to log in')))
    reset = ('<div class="auth-panel" id="auth-reset" hidden><h2>%s</h2>'
             '<form class="form" id="form-reset">%s<button class="btn btn-primary btn-block" type="submit">%s</button></form></div>'
             % (T('Nouveau mot de passe', 'New password'),
                afield('r', 'password', 'Nouveau mot de passe', 'New password', 'password', True, 'new-password', ' minlength="8"', ('Au moins 8 caractères.', 'At least 8 characters.')),
                T('Enregistrer', 'Save')))
    invite = ('<div class="auth-panel" id="auth-invite" hidden><h2>%s</h2><p class="auth-intro">%s</p>'
              '<form class="form" id="form-invite">%s<button class="btn btn-primary btn-block" type="submit">%s</button></form></div>'
              % (T('Bienvenue chez KAME GROUP', 'Welcome to KAME GROUP'), T('Choisissez votre mot de passe pour activer votre compte.', 'Choose your password to activate your account.'),
                 afield('i', 'password', 'Mot de passe', 'Password', 'password', True, 'new-password', ' minlength="8"', ('Au moins 8 caractères.', 'At least 8 characters.')),
                 T('Activer mon compte', 'Activate my account')))
    closed = ('<div class="auth-panel center" id="auth-closed" hidden><span class="hex-icon big">%s</span><h2>%s</h2><p>%s</p>'
              '<a class="btn btn-outline" href="contact.html">%s</a></div>'
              % (icon('garde', 28), T("L'espace membre ouvre bientôt", 'The member area opens soon'),
                 T('La connexion n\'est pas encore activée. Revenez dans quelques jours, ou écrivez-nous.', 'Sign-in is not switched on yet. Please come back in a few days, or write to us.'),
                 T('Nous écrire', 'Write to us')))
    loading = '<div class="auth-panel center" id="auth-loading"><p class="loading">%s</p></div>' % T('Chargement…', 'Loading…')
    notify = ('<form name="nouveau-compte" method="POST" data-netlify="true" netlify-honeypot="bot-field" hidden>'
              '<input type="hidden" name="form-name" value="nouveau-compte"><input name="bot-field">%s</form>'
              % ''.join('<input name="%s">' % n for n in NOTIFY_FIELDS))
    hero = page_hero(T('Espace membre', 'Member area'), T('Connexion', 'Log in'), T('Espace membre', 'Member area'),
                     T('Connectez-vous ou créez votre compte : investisseur, commerçant, entreprise ou partenaire.',
                       'Log in or create your account: investor, merchant, business or partner.'), '', profile_visual('partner', 'partner'))
    main = (hero + '<section class="section bg-tint"><div class="container"><div class="auth-card" id="auth">%s'
            '<div class="auth-msg" role="alert" hidden></div>%s%s%s%s%s%s%s%s%s</div>%s</div></section>'
            % (tabs, loading, login, signup, complete, check, forgot, reset, invite, closed, notify))
    page('connexion.html', 'Espace membre | KAME GROUP', 'Member area | KAME GROUP',
         'Connectez-vous ou créez votre compte KAME GROUP : investisseur, commerçant, entreprise ou partenaire.', main)


DASHBOARDS = {
    'investisseur': (('Repérez les entreprises gabonaises fiables et suivez leur progression.', 'Find reliable Gabonese businesses and follow their progress.'), [
        ('score', 'KAME Score', ('Consultez la solvabilité des entreprises membres avant d\'investir.', 'Check the solvency of member businesses before you invest.')),
        ('data', 'KAME Data', ('Suivez la progression des entreprises et des secteurs.', 'Follow how businesses and sectors are doing.')),
        ('registre', 'KAME Registre', ("Vérifiez l'historique des opérations, enregistré de façon infalsifiable.", 'Check the history of transactions, recorded in a tamper-proof way.')),
        ('investor', ("Opportunités d'investissement", 'Investment opportunities'), ('Découvrez les entreprises vérifiées qui recherchent un financement.', 'Discover verified businesses looking for funding.')),
    ]),
    'entreprise': (('Pilotez votre activité et renforcez la confiance de vos partenaires.', 'Run your business and build trust with your partners.'), [
        ('data', 'KAME Data', ('Vos tableaux de bord : ventes, paiements, tendances.', 'Your dashboards: sales, payments, trends.')),
        ('score', 'KAME Score', ('Votre score de solvabilité, à présenter aux banques et aux investisseurs.', 'Your solvency score, to show banks and investors.')),
        ('id', 'KAME ID', ('Identifiez vos clients de façon sûre.', 'Identify your customers securely.')),
        ('check', 'KAME Check', ('Vérifiez votre conformité.', 'Check your compliance.')),
        ('garde', 'KAME Garde', ('Protégez vos données et vos comptes.', 'Protect your data and your accounts.')),
    ]),
    'commercant': (('Suivez vos ventes et montrez votre sérieux aux financeurs.', 'Track your sales and show lenders you are reliable.'), [
        ('data', 'KAME Data', ('Vos ventes en un coup d\'œil.', 'Your sales at a glance.')),
        ('score', 'KAME Score', ('Votre fiabilité, pour obtenir plus facilement un financement.', 'Your reliability, to get funding more easily.')),
        ('id', 'KAME ID', ('Identifiez vos clients de façon sûre.', 'Identify your customers securely.')),
    ]),
    'partenaire': (('Construisons ensemble des services financiers plus simples et plus sûrs.', "Let's build simpler, safer financial services together."), [
        ('design', 'KAME Design', ('Rendez votre plateforme de paiement plus simple pour vos utilisateurs.', 'Make your payment platform simpler for your users.')),
        ('check', 'KAME Check', ('Intégrez nos vérifications de conformité à vos services.', 'Add our compliance checks to your services.')),
        ('id', 'KAME ID', ("Proposez l'identité numérique à vos clients.", 'Offer digital identity to your customers.')),
        ('partner', ('Proposer un projet', 'Suggest a project'), ('Parlez-nous de votre idée de partenariat.', 'Tell us about your partnership idea.')),
    ]),
}
AGRO_TILE = ('agro', 'KAME Agro', ('Des outils pour les activités agricoles : production, stocks, ventes.', 'Tools for farming activities: production, stock, sales.'))


def tool_tile(ic, name, desc, cls=''):
    nm = name if isinstance(name, str) else T(*name)
    return ('<div class="tool-tile%s"><span class="hex-icon">%s</span><div><h3>%s</h3><p>%s</p><span class="badge-soon">%s</span></div></div>'
            % (cls, icon(ic, 22), nm, T(*desc), T('Bientôt disponible', 'Coming soon')))


def space_page():
    summary = ''.join('<div><dt>%s</dt><dd data-field="%s">—</dd></div>' % (T(fr, en), k) for k, fr, en in [
        ('profil', 'Profil', 'Profile'), ('profil2', 'Deuxième profil', 'Second profile'), ('structure', 'Structure', 'Organisation'),
        ('email', 'E-mail', 'Email'), ('telephone', 'Téléphone', 'Phone'), ('ville', 'Ville', 'City')])
    pending = ('<div class="space-panel" id="space-pending" hidden><span class="status-badge pending">%s</span>'
               '<h2>%s <span data-first-name></span> !</h2><p class="lead">%s</p><dl class="summary">%s</dl>'
               '<div class="hero-actions"><button type="button" class="btn btn-primary" data-refresh>%s</button>'
               '<a class="btn btn-outline" href="contact.html">%s</a><button type="button" class="btn btn-outline" data-logout>%s</button></div></div>'
               % (T('En attente de validation', 'Awaiting approval'), T('Merci,', 'Thank you,'),
                  T("Votre compte a bien été créé. Notre équipe vérifie votre profil avant d'ouvrir votre accès à la plateforme. Nous vous préviendrons dès que ce sera fait.",
                    'Your account has been created. Our team is checking your profile before opening your access to the platform. We will let you know as soon as it is done.'),
                  summary, T('Vérifier à nouveau', 'Check again'), T('Nous écrire', 'Write to us'), T('Se déconnecter', 'Log out')))
    dashes = ''
    for role, (intro, tiles) in DASHBOARDS.items():
        dashes += ('<div class="role-dash" data-role="%s" hidden><p class="lead">%s</p><h3 class="dash-title">%s</h3><div class="tool-tiles">%s%s</div></div>'
                   % (role, T(*intro), T('Vos outils', 'Your tools'), ''.join(tool_tile(*t) for t in tiles), tool_tile(*AGRO_TILE, cls=' agro-only')))
    nxt = ''.join('<li><span class="hex-icon">%s</span><div><strong>%s</strong><span>%s</span></div><span class="badge-soon">%s</span></li>'
                  % (icon(k, 20), T(*t), T(*d), T('Bientôt', 'Soon')) for k, t, d in [
                      ('id', ('Compléter mon profil', 'Complete my profile'), ('Ajoutez les détails de votre activité.', 'Add details about your activity.')),
                      ('check', ('Déposer mes justificatifs', 'Upload my documents'), ("Pièce d'identité et documents de l'entreprise, en toute sécurité.", 'ID and company documents, securely.'))])
    dash = ('<div class="space-panel" id="space-dash" hidden><div class="space-head"><div><span class="status-badge ok">%s</span>'
            '<h2>%s <span data-first-name></span></h2><p class="ids" data-ids></p></div>'
            '<button type="button" class="btn btn-outline btn-sm" data-logout>%s</button></div>'
            '<div class="role-tabs" role="tablist" hidden></div>%s'
            '<div class="space-next"><h3 class="dash-title">%s</h3><ul>%s</ul><p class="small">%s <a href="contact.html">%s</a></p></div></div>'
            % (T('Membre validé', 'Approved member'), T('Bonjour', 'Hello'), T('Se déconnecter', 'Log out'), dashes,
               T('Prochaines étapes', 'Next steps'), nxt, T('Une question ?', 'A question?'), T('Écrivez-nous', 'Write to us')))
    loading = '<div class="space-panel center" id="space-loading"><p class="loading">%s</p></div>' % T('Chargement de votre espace…', 'Loading your space…')
    closed = ('<div class="space-panel center" id="space-closed" hidden><h2>%s</h2><p>%s</p><a class="btn btn-outline" href="contact.html">%s</a></div>'
              % (T("L'espace membre ouvre bientôt", 'The member area opens soon'),
                 T("La connexion n'est pas encore activée. Revenez dans quelques jours.", 'Sign-in is not switched on yet. Please come back in a few days.'),
                 T('Nous écrire', 'Write to us')))
    # Demande d'un espace de plus (entreprise, commerçant…) : alerte e-mail pour l'équipe KAME, qui valide dans Netlify
    space_form = ('<form name="nouvel-espace" method="POST" data-netlify="true" netlify-honeypot="bot-field" hidden>'
                  '<input type="hidden" name="form-name" value="nouvel-espace"><input name="bot-field">%s</form>'
                  % ''.join('<input name="%s">' % n for n in NEW_SPACE_FIELDS))
    main = ('<section class="section section-tight inv-section"><div class="container container-wide"><div class="space" id="space">%s%s%s%s%s%s</div>%s</div></section>'
            % (loading, pending, dash, investor_shell(), business_shell() + merchant_shell(), closed, space_form))
    page('espace-membre.html', 'Mon espace | KAME GROUP', 'My space | KAME GROUP', 'Espace membre KAME GROUP.', main, noindex=True,
         brand_href='espace-membre.html', member=True,
         scripts='<script src="assets/js/kame-icons.js" defer></script>\n<script src="assets/js/kame-ui.js" defer></script>\n'
                 '<script src="assets/js/investor.js" defer></script>\n<script src="assets/js/business.js" defer></script>\n'
                 '<script src="assets/js/merchant.js" defer></script>\n')


INV_VIEWS = ['accueil', 'annuaire', 'opportunites', 'portefeuille', 'demandes', 'score', 'data', 'registre', 'profil', 'entreprise']


def investor_shell():
    # Espace investisseur : colonne d'outils + zone centrale (contenu rempli par investor.js)
    def item(v, ic, fr, en, sub=False, count=''):
        return '<a class="inv-nav-item%s" href="#%s" data-nav="%s">%s<span>%s</span>%s</a>' % (' sub' if sub else '', v, v, icon(ic, 20, 1.9), T(fr, en), count)
    nav = (item('accueil', 'home', 'Accueil', 'Home') + item('annuaire', 'building', 'Entreprises', 'Companies')
           + item('opportunites', 'target', 'Opportunités', 'Opportunities')
           + item('portefeuille', 'briefcase', 'Mon portefeuille', 'My portfolio')
           # Demandes d'information aux entreprises, avec le nombre de demandes en cours
           + item('demandes', 'file', 'Mes demandes', 'My requests',
                  count='<span class="inv-nav-count" data-req-count hidden></span>')
           + '<p class="inv-nav-label">%s</p>' % T('Outils KAME', 'KAME tools')
           + item('score', 'score', 'KAME Score', 'KAME Score', True) + item('data', 'data', 'KAME Data', 'KAME Data', True)
           + item('registre', 'registre', 'KAME Registre', 'KAME Registre', True))
    side_card = ('<div class="inv-side-card">%s<p>%s</p><a class="btn btn-light btn-sm" href="#opportunites">%s</a></div>'
                 % (presenter_bee('investor', cls='bee-mini'), T("Investir au Gabon, c'est bâtir demain.", 'Investing in Gabon is building tomorrow.'),
                    T('Voir les opportunités', 'See opportunities')))
    views = ''.join('<section class="inv-view" data-view="%s" hidden tabindex="-1"></section>' % v for v in INV_VIEWS)
    return ('<div class="space-panel inv-shell" id="space-investor" hidden>'
            '<aside class="inv-side"><nav class="inv-nav" %s>%s</nav>%s</aside>'
            '<div class="inv-main"><div class="inv-mobile-search"><label class="sr-only" for="inv-q2">%s</label>%s'
            '<input id="inv-q2" type="search" autocomplete="off" %s></div>'
            '<p class="inv-ribbon">%s<span>%s</span></p>%s</div></div>'
            % (bi_attr('aria-label', 'Espace investisseur', 'Investor space'), nav, side_card, T('Rechercher', 'Search'), icon('search', 18, 2),
               bi_attr('placeholder', 'Rechercher une entreprise…', 'Search a company…'), icon('info', 18, 2),
               T('Version de démonstration : les entreprises, les montants et les scores affichés sont fictifs.',
                 'Demo version: the companies, amounts and scores shown are fictitious.'), views))


NEW_SPACE_FIELDS = ['email', 'nom', 'espace', 'structure', 'secteur', 'ville', 'agriculture', 'message', 'espaces_actuels', 'langue']
BIZ_VIEWS = ['e-accueil', 'e-entreprise', 'e-id', 'e-data', 'e-score', 'e-check', 'e-registre', 'e-garde', 'e-investisseurs', 'e-demandes',
             'e-levees', 'e-documents', 'e-agro']


def business_shell():
    # Espace entreprise et commerçant : le menu de gauche est rempli par business.js (il change selon le profil)
    side_card = ('<div class="inv-side-card biz-side-card">%s<p data-biz-side-text></p><a class="btn btn-light btn-sm" href="#e-score" data-biz-side-btn></a></div>'
                 % presenter_bee('business', cls='bee-mini'))
    views = ''.join('<section class="inv-view" data-view="%s" hidden tabindex="-1"></section>' % v for v in BIZ_VIEWS)
    return ('<div class="space-panel inv-shell biz-shell" id="space-business" hidden>'
            '<aside class="inv-side"><nav class="inv-nav" data-biz-nav %s></nav>%s</aside>'
            '<div class="inv-main"><p class="inv-ribbon">%s<span>%s</span></p>%s</div></div>'
            % (bi_attr('aria-label', 'Espace entreprise', 'Business space'), side_card, icon('info', 18, 2),
               T("Version de démonstration : les chiffres, les clients et les investisseurs affichés sont fictifs, et rien de ce que vous faites ici n'est envoyé.",
                 'Demo version: the figures, customers and investors shown are fictitious, and nothing you do here is sent anywhere.'), views))


COM_VIEWS = ['c-journee', 'c-vendre', 'c-credits', 'c-stock', 'c-recus', 'c-score', 'c-financement', 'c-epargne', 'c-vitrine',
             'c-papiers', 'c-securite', 'c-agro', 'c-plus']


def merchant_shell():
    # Espace commerçant (merchant.js) : pensé d'abord pour le téléphone. Sur ordinateur, le menu est à gauche ;
    # sur téléphone, une barre en bas de l'écran : Ma journée · Crédits · Vendre · Score · Plus
    side_card = ('<div class="inv-side-card com-side-card">%s<p data-com-side-text></p><a class="btn btn-light btn-sm" href="#c-vendre" data-com-side-btn></a></div>'
                 % presenter_bee('merchant', cls='bee-mini'))
    views = ''.join('<section class="inv-view" data-view="%s" hidden tabindex="-1"></section>' % v for v in COM_VIEWS)
    return ('<div class="space-panel inv-shell com-shell" id="space-merchant" hidden>'
            '<aside class="inv-side"><nav class="inv-nav" data-com-nav %s></nav>%s</aside>'
            '<div class="inv-main"><p class="inv-ribbon">%s<span class="rib-long">%s</span><span class="rib-short">%s</span></p>%s</div>'
            '<nav class="com-bar" data-com-bar %s></nav></div>'
            % (bi_attr('aria-label', 'Espace commerçant', 'Merchant space'), side_card, icon('info', 18, 2),
               T("Version de démonstration : les ventes, les clients et les montants affichés sont fictifs, et rien de ce que vous faites ici n'est envoyé.",
                 'Demo version: the sales, customers and amounts shown are fictitious, and nothing you do here is sent anywhere.'),
               T("Démonstration : chiffres fictifs, rien n'est envoyé.", 'Demo: fictitious figures, nothing is sent.'), views,
               bi_attr('aria-label', 'Raccourcis de l\'espace commerçant', 'Merchant space shortcuts')))


def build_auth_pages():
    auth_page()
    space_page()


# ---------------------------------------------------------------- politique de confidentialité
PRIVACY = [
    (('Qui est responsable de vos informations ?', 'Who is responsible for your information?'),
     [('p', "KAME GROUP, groupe technologique et financier basé à Libreville (Gabon), est responsable des informations collectées sur ce site.",
       'KAME GROUP, a technology and financial group based in Libreville (Gabon), is responsible for the information collected on this website.')]),
    (('Quelles informations collectons-nous ?', 'What information do we collect?'),
     [('p', "Uniquement celles que vous saisissez dans nos formulaires : vos nom et prénom, votre e-mail et votre téléphone, le nom et le secteur de votre entreprise, votre ville, vos réponses à nos questions (par exemple sur l'agriculture) et votre message.",
       'Only what you type into our forms: your name, email and phone number, your company name and sector, your city, your answers to our questions (for example about farming) and your message.'),
      ('p', "Si vous créez un compte : votre nom, votre e-mail, votre mot de passe (enregistré de façon sécurisée : personne chez KAME ne peut le lire) et les informations de votre profil. Si vous vous inscrivez avec Google, Google nous transmet votre nom et votre adresse e-mail.",
       'If you create an account: your name, your email, your password (stored securely: no one at KAME can read it) and your profile information. If you sign up with Google, Google shares your name and email address with us.'),
      ('p', "Nous ne demandons aucun document pour l'instant. Les justificatifs seront demandés plus tard, dans l'espace membre sécurisé.",
       'We do not ask for any document for now. Supporting documents will be requested later, in the secure member area.'),
      ('p', "Le site n'utilise aucun outil de publicité ni de mesure d'audience. Il retient seulement, dans votre navigateur, la langue que vous avez choisie (FR ou EN) et, si vous vous connectez, votre session de connexion, effacée quand vous vous déconnectez.",
       'The website uses no advertising or audience-tracking tools. It only remembers, in your browser, the language you chose (FR or EN) and, if you log in, your session, which is cleared when you log out.'),
      ('p', 'Comme pour tout site, notre hébergeur peut enregistrer des données techniques (adresse IP, type de navigateur) pour assurer la sécurité et le bon fonctionnement du site.',
       'As with any website, our host may record technical data (IP address, browser type) to keep the website secure and working properly.')]),
    (('Pourquoi les utilisons-nous ?', 'Why do we use it?'),
     [('ul', [('répondre à vos messages ;', 'to answer your messages;'),
              ("créer et vérifier votre compte membre (partenaire, commerçant, entreprise ou investisseur), puis vous donner votre identifiant KAME et l'accès aux outils de votre profil ;",
               'to create and check your member account (partner, merchant, business or investor), then give you your KAME member ID and access to the tools for your profile;'),
              ("vous prévenir du lancement de nos formations, si vous nous l'avez demandé.", 'to let you know when our training opens, if you asked us to.')]),
      ('p', 'Nous utilisons ces informations avec votre accord, que vous donnez en cochant la case prévue dans chaque formulaire.',
       'We use this information with your consent, which you give by ticking the box in each form.')]),
    (('Qui peut y accéder ?', 'Who can access it?'),
     [('p', "Seule l'équipe de KAME GROUP. Nous ne vendons ni ne louons vos informations.",
       'Only the KAME GROUP team. We never sell or rent your information.'),
      ('p', 'Le site, ses formulaires et les comptes membres (service Netlify Identity) sont hébergés par notre prestataire Netlify, Inc., sur des serveurs situés hors du Gabon.',
       'The website, its forms and member accounts (Netlify Identity service) are hosted by our provider Netlify, Inc., on servers located outside Gabon.')]),
    (('Combien de temps les gardons-nous ?', 'How long do we keep it?'),
     [('p', 'Le temps de traiter votre demande, puis au plus 3 ans après notre dernier échange. Si vous devenez membre, nous les gardons pendant toute la durée de votre adhésion.',
       'For as long as it takes to handle your request, then for no more than 3 years after our last exchange. If you become a member, we keep it for as long as your membership lasts.')]),
    (('Quels sont vos droits ?', 'What are your rights?'),
     [('p', 'Selon la loi gabonaise n°001/2011 relative à la protection des données à caractère personnel, modifiée en 2023, vous pouvez à tout moment consulter vos informations, les faire corriger ou supprimer, retirer votre accord et vous opposer à leur utilisation.',
       'Under Gabonese Law No. 001/2011 on the protection of personal data, as amended in 2023, you can at any time see your information, have it corrected or deleted, withdraw your consent and object to its use.'),
      ('p', "Pour cela, utilisez la page <a href=\"suppression-donnees.html\">Supprimer mes données</a> ou écrivez-nous depuis le <a href=\"contact.html\">formulaire de contact</a>. Nous répondons sous 30 jours au plus. Vous pouvez aussi vous adresser à l'Autorité pour la protection des données à caractère personnel et de la vie privée (APDPVP).",
       'To do so, use the <a href="suppression-donnees.html">Delete my data</a> page or write to us using the <a href="contact.html">contact form</a>. We reply within 30 days at most. You can also contact the Gabonese data protection authority (APDPVP).')]),
    (('Comment les protégeons-nous ?', 'How do we protect it?'),
     [('p', "Le site est entièrement chiffré (HTTPS, le cadenas dans votre navigateur), protégé par des règles de sécurité strictes, et l'accès à vos informations est réservé aux personnes qui en ont besoin pour traiter votre demande.",
       'The whole website is encrypted (HTTPS, the padlock in your browser), and access to your information is limited to the people who need it to handle your request.')]),
    (('Votre compte membre', 'Your member account'),
     [('p', "Notre équipe vérifie chaque nouveau compte avant d'ouvrir l'accès à la plateforme. Vous pouvez demander à tout moment la suppression de votre compte depuis la page <a href=\"suppression-donnees.html\">Supprimer mes données</a>.",
       'Our team checks every new account before opening access to the platform. You can ask for your account to be deleted at any time from the <a href="suppression-donnees.html">Delete my data</a> page.'),
      ('p', "Les justificatifs (pièce d'identité, documents de l'entreprise) seront demandés plus tard dans l'espace membre. Nous mettrons alors cette page à jour.",
       'Supporting documents (ID, company documents) will be requested later in the member area. We will then update this page.')]),
    (('E-mails et cookies', 'Emails and cookies'),
     [('p', "Nous n'envoyons pas d'e-mails publicitaires. Si nous lançons un jour une lettre d'information, elle ne vous sera envoyée qu'avec votre accord, et chaque envoi contiendra un lien de désinscription en un clic. Pour les cookies, voir notre <a href=\"cookies.html\">politique cookies</a>.",
       'We do not send marketing emails. If we ever start a newsletter, you will only receive it with your consent, and every email will include a one-click unsubscribe link. For cookies, see our <a href="cookies.html">cookie policy</a>.')]),
    (('Modifications de cette politique', 'Changes to this policy'),
     [('p', 'Nous pouvons modifier cette politique. La date de la dernière mise à jour figure en haut de cette page.',
       'We may change this policy. The date of the latest update is shown at the top of this page.')]),
]


def build_privacy():
    body = ''
    for (title, blocks) in PRIVACY:
        body += '<h2>%s</h2>' % T(*title)
        for kind, *content in blocks:
            if kind == 'p':
                body += '<p>%s</p>' % T(content[0], content[1])
            else:
                body += '<ul>%s</ul>' % ''.join('<li>%s</li>' % T(fr, en) for fr, en in content[0])
    hero = page_hero(T('Politique de confidentialité', 'Privacy policy'), T('Vos données', 'Your data'),
                     T('Politique de confidentialité', 'Privacy policy'),
                     T('Comment KAME GROUP collecte, utilise et protège les informations que vous lui confiez sur ce site.',
                       'How KAME GROUP collects, uses and protects the information you share on this website.'),
                     '<p class="updated">%s</p>' % T('Dernière mise à jour : %s' % UPDATED_FR, 'Last updated: %s' % UPDATED_EN),
                     profile_visual('garde', 'garde'))
    main = hero + '<section class="section"><div class="container"><article class="legal" data-reveal>%s</article></div></section>' % body
    page('confidentialite.html', 'Politique de confidentialité | KAME GROUP', 'Privacy policy | KAME GROUP',
         'Comment KAME GROUP collecte, utilise et protège vos informations : données collectées, utilisation, durée de conservation et vos droits.', main)


def build_icons_js():
    # Une seule source pour les icônes : build.py les écrit aussi pour investor.js
    with open(os.path.join(DIST, 'assets', 'js', 'kame-icons.js'), 'w', encoding='utf-8') as f:
        f.write('/* Généré par build.py : ne pas modifier à la main */\nwindow.KAME_ICONS = %s;\n' % json.dumps(ICONS, ensure_ascii=False))


def build_seo_files():
    alts = (('fr', 'fr'), ('en', 'en'), ('x-default', 'fr'))

    def entry(fname, lang):
        links = ''.join('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>\n' % (hl, page_url(fname, l)) for hl, l in alts) \
            if fname in PUBLIC_PAGES else ''
        return '  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n%s  </url>\n' % (page_url(fname, lang), UPDATED, links)
    urls = ''.join(entry(f, 'fr') + (entry(f, 'en') if f in PUBLIC_PAGES else '') for f in SITEMAP_PAGES)
    with open(os.path.join(DIST, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s</urlset>\n' % urls)
    with open(os.path.join(DIST, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % SITE_URL)


# ---------------------------------------------------------------- pages légales et pied de page

LEGAL_NAV = [
    ('conditions-utilisation.html', "Conditions d'utilisation", 'Terms of use'),
    ('confidentialite.html', 'Confidentialité', 'Privacy'),
    ('cookies.html', 'Cookies', 'Cookies'),
    ('mentions-legales.html', 'Mentions légales', 'Legal notice'),
    ('tarifs-remboursements.html', 'Tarifs et remboursements', 'Pricing and refunds'),
    ('accessibilite.html', 'Accessibilité', 'Accessibility'),
    ('suppression-donnees.html', 'Supprimer mes données', 'Delete my data'),
    ('plan-du-site.html', 'Plan du site', 'Site map'),
]


def legal_links():
    links = ''.join('<a href="%s">%s</a>' % (u, T(fr, en)) for u, fr, en in LEGAL_NAV)
    links += ('<button type="button" class="link-btn footer-prefs" data-cookie-prefs>%s</button>'
              % T('Gérer mes préférences', 'Manage preferences'))
    return '<nav class="footer-legal" %s>%s</nav>' % (bi_attr('aria-label', 'Informations légales', 'Legal information'), links)


def legal_body(sections):
    body = ''
    for title, blocks in sections:
        body += '<h2>%s</h2>' % T(*title)
        for kind, *content in blocks:
            if kind == 'p':
                body += '<p>%s</p>' % T(content[0], content[1])
            else:
                body += '<ul>%s</ul>' % ''.join('<li>%s</li>' % T(fr, en) for fr, en in content[0])
    return body


def legal_page(fname, crumb, h1, lead, sections, meta_title, meta_desc, extra='', visual='garde'):
    hero = page_hero(T(*crumb), T('Informations légales', 'Legal information'), T(*h1), T(*lead),
                     '<p class="updated">%s</p>' % T('Dernière mise à jour : %s' % UPDATED_FR, 'Last updated: %s' % UPDATED_EN),
                     profile_visual(visual, visual))
    main = hero + ('<section class="section"><div class="container"><article class="legal" data-reveal>%s%s</article></div></section>'
                   % (legal_body(sections), extra))
    page(fname, meta_title[0] + ' | KAME GROUP', meta_title[1] + ' | KAME GROUP', meta_desc, main)


CONTACT_FR = 'notre <a href="contact.html">formulaire de contact</a>'
CONTACT_EN = 'our <a href="contact.html">contact form</a>'

TERMS = [
    (('Objet', 'Purpose'),
     [('p', "Ces conditions encadrent l'utilisation du site kamegroupe.com et de l'espace membre KAME GROUP. En créant un compte ou en utilisant le site, vous les acceptez.",
       'These terms govern the use of kamegroupe.com and the KAME GROUP member area. By creating an account or using the website, you accept them.')]),
    (('Prototype en cours de développement', 'Prototype under development'),
     [('p', "La plateforme est un prototype fonctionnel. Les outils (KAME Data, KAME Score et les autres) sont ouverts progressivement. Certaines fonctions peuvent changer, être interrompues ou contenir des erreurs.",
       'The platform is a working prototype. Tools (KAME Data, KAME Score and others) are opened step by step. Some features may change, be interrupted or contain errors.')]),
    (('Qui peut créer un compte ?', 'Who can create an account?'),
     [('p', "L'espace membre est réservé aux personnes de 18 ans ou plus, agissant pour elles-mêmes ou pour une organisation qu'elles ont le droit de représenter. Chaque compte est vérifié et validé par KAME GROUP avant d'ouvrir l'accès aux outils. KAME GROUP peut refuser ou suspendre un compte, notamment en cas d'informations fausses.",
       'The member area is for people aged 18 or older, acting for themselves or for an organisation they are entitled to represent. Each account is checked and approved by KAME GROUP before tools are unlocked. KAME GROUP may refuse or suspend an account, in particular if information is false.')]),
    (('Vos engagements', 'Your commitments'),
     [('l', [("Donner des informations exactes et les tenir à jour.", 'Provide accurate information and keep it up to date.'),
             ("Garder votre mot de passe secret. Vous êtes responsable de ce qui est fait avec votre compte.", 'Keep your password secret. You are responsible for what is done with your account.'),
             ("Ne pas tenter d'accéder aux données d'autres membres, de contourner la sécurité ou de perturber le service.", "Do not try to access other members' data, bypass security or disrupt the service."),
             ("Ne publier que des données que vous avez le droit de partager.", 'Only upload data you are entitled to share.')])]),
    (('Pas de conseil en investissement', 'No investment advice'),
     [('p', "Les informations, analyses et indicateurs affichés (dont KAME Score) sont fournis à titre d'information. Ils ne constituent ni un conseil en investissement, ni une offre, ni une garantie de résultat. Chaque investisseur reste seul responsable de ses décisions. KAME GROUP ne détient pas et ne fait pas transiter de fonds d'investisseurs à ce stade.",
       'Information, analyses and indicators shown (including KAME Score) are for information only. They are not investment advice, an offer or a guarantee of results. Each investor alone is responsible for their decisions. At this stage KAME GROUP does not hold or transfer investor funds.')]),
    (('Propriété intellectuelle', 'Intellectual property'),
     [('p', "Les textes, illustrations, logos et le code du site appartiennent à KAME GROUP, sauf mention contraire. Les polices Cinzel et Lato sont utilisées sous licence SIL Open Font License. Vous gardez la propriété des données que vous déposez.",
       'Texts, illustrations, logos and the website code belong to KAME GROUP unless stated otherwise. The Cinzel and Lato fonts are used under the SIL Open Font License. You keep ownership of the data you upload.')]),
    (('Responsabilité', 'Liability'),
     [('p', "KAME GROUP met tout en œuvre pour assurer la sécurité et la disponibilité du service, sans pouvoir garantir une absence totale d'interruption ou d'erreur.",
       'KAME GROUP does its best to keep the service secure and available, but cannot guarantee it will be free of interruptions or errors.')]),
    (('Fermeture du compte', 'Closing your account'),
     [('p', 'Vous pouvez fermer votre compte et demander la suppression de vos données à tout moment, depuis la page <a href="suppression-donnees.html">Supprimer mes données</a>.',
       'You can close your account and ask for your data to be deleted at any time, from the <a href="suppression-donnees.html">Delete my data</a> page.')]),
    (('Droit applicable et modifications', 'Governing law and changes'),
     [('p', "Ces conditions sont régies par le droit gabonais. Nous pouvons les modifier : la date de mise à jour figure en haut de la page, et les membres seront prévenus de tout changement important.",
       'These terms are governed by Gabonese law. We may update them: the date of the last update is shown at the top, and members will be told about any important change.'),
      ('p', 'Une question ? Écrivez-nous via %s.' % CONTACT_FR, 'Any question? Write to us via %s.' % CONTACT_EN)]),
]

COOKIES = [
    (('En bref', 'In short'),
     [('p', "Le site n'utilise aucun cookie de publicité, de pistage ou de mesure d'audience. Il n'enregistre dans votre navigateur que ce qui est strictement nécessaire à son fonctionnement. C'est pourquoi aucun consentement n'est exigé, et nous ne vous imposons pas de bannière à cliquer.",
       'The website uses no advertising, tracking or analytics cookies. It only stores in your browser what is strictly needed for it to work. That is why no consent is required, and we do not force you to click through a banner.')]),
    (('Ce qui est enregistré', 'What is stored'),
     [('l', [("<strong>kame-lang</strong> : la langue choisie (FR ou EN). Conservée jusqu'à ce que vous la changiez.", '<strong>kame-lang</strong>: your chosen language (FR or EN). Kept until you change it.'),
             ("<strong>kame-auth</strong> : votre session de connexion à l'espace membre. Effacée à la déconnexion.", '<strong>kame-auth</strong>: your member-area login session. Cleared when you log out.'),
             ("<strong>kame-notice</strong> : retient que vous avez lu le bandeau d'information. Conservé 12 mois.", '<strong>kame-notice</strong>: remembers that you read the information banner. Kept 12 months.')])]),
    (('Services tiers', 'Third-party services'),
     [('p', "Les polices de caractères sont hébergées sur nos propres serveurs : aucune requête n'est envoyée à Google ou à un autre service externe en visitant le site. La connexion avec Google n'a lieu que si vous cliquez vous-même sur ce bouton.",
       'Fonts are hosted on our own servers: visiting the site sends no request to Google or any other external service. Google sign-in only happens if you click that button yourself.')]),
    (('Gérer vos préférences', 'Manage your preferences'),
     [('p', "Vous pouvez effacer à tout moment ce que le site a enregistré dans votre navigateur avec le bouton ci-dessous, ou depuis les réglages de votre navigateur. Si nous ajoutons un jour un outil non essentiel (par exemple de mesure d'audience), il restera désactivé tant que vous ne l'aurez pas accepté.",
       'You can erase what the website has stored in your browser at any time with the button below, or from your browser settings. If we ever add a non-essential tool (such as analytics), it will stay off until you accept it.')]),
]

NOTICE = [
    (('Éditeur du site', 'Website publisher'),
     [('p', 'KAME GROUP — groupe technologique et financier, Libreville, Gabon.', 'KAME GROUP — technology and financial group, Libreville, Gabon.')]),
    (('Hébergement', 'Hosting'),
     [('p', 'Netlify, Inc., 101 2nd Street, San Francisco, CA 94105, États-Unis — netlify.com.',
       'Netlify, Inc., 101 2nd Street, San Francisco, CA 94105, United States — netlify.com.')]),
    (('Contact', 'Contact'),
     [('p', 'Écrivez-nous via %s.' % CONTACT_FR, 'Write to us via %s.' % CONTACT_EN)]),
    (('Crédits', 'Credits'),
     [('p', "Illustrations et logo : KAME GROUP. Polices : Cinzel (Natanael Gama) et Lato (Łukasz Dziedzic), licence SIL Open Font License 1.1.",
       'Illustrations and logo: KAME GROUP. Fonts: Cinzel (Natanael Gama) and Lato (Łukasz Dziedzic), SIL Open Font License 1.1.')]),
]

PRICING = [
    (('Aujourd\'hui : gratuit', 'Today: free'),
     [('p', "La création d'un compte et l'accès au prototype sont gratuits. Aucun moyen de paiement ne vous est demandé et aucun frais n'est prélevé.",
       'Creating an account and using the prototype are free. No payment method is requested and no fee is charged.')]),
    (('Nos engagements pour les futurs services payants', 'Our commitments for future paid services'),
     [('l', [("Le prix total, taxes comprises, sera affiché avant tout paiement. Aucun frais caché.", 'The full price, taxes included, will be shown before any payment. No hidden fees.'),
             ("Aucun abonnement ne sera activé sans votre accord explicite, et il pourra être résilié aussi simplement qu'il a été souscrit.", 'No subscription will start without your explicit consent, and it can be cancelled as easily as it was started.'),
             ("Les conditions de remboursement seront publiées sur cette page avant le lancement de toute offre payante.", 'Refund terms will be published on this page before any paid offer is launched.')])]),
]

ACCESS = [
    (('Notre engagement', 'Our commitment'),
     [('p', "Nous voulons que le site soit utilisable par tous, y compris avec un lecteur d'écran, au clavier seul ou avec un zoom important. Nous suivons les règles internationales WCAG 2.1 (niveau AA).",
       'We want the website to work for everyone, including with a screen reader, a keyboard only or high zoom. We follow the international WCAG 2.1 guidelines (level AA).')]),
    (('Ce qui est en place', 'What is in place'),
     [('l', [("Navigation complète au clavier, avec un lien « Aller au contenu » et un contour visible sur l'élément actif.", 'Full keyboard navigation, with a "Skip to content" link and a visible outline on the focused element.'),
             ('Textes alternatifs sur les images utiles ; les décorations sont ignorées par les lecteurs d\'écran.', 'Alternative text on meaningful images; decorations are hidden from screen readers.'),
             ('Contrastes de couleurs vérifiés, textes agrandissables et animations réduites si votre appareil le demande.', 'Checked colour contrast, resizable text and reduced motion when your device asks for it.'),
             ('Formulaires avec étiquettes, champs obligatoires signalés et messages lus par les lecteurs d\'écran.', 'Forms with labels, marked required fields and messages announced to screen readers.')])]),
    (('Un problème ?', 'A problem?'),
     [('p', "Si une page vous pose problème, dites-le-nous via %s : nous vous répondrons et corrigerons dès que possible." % CONTACT_FR,
       'If a page is hard to use, tell us via %s: we will reply and fix it as soon as possible.' % CONTACT_EN)]),
]

DELETION = [
    (('Vos droits', 'Your rights'),
     [('p', "Vous pouvez à tout moment demander l'accès à vos données, leur correction ou leur suppression, ainsi que la fermeture de votre compte. Nous répondons dans un délai maximum de 30 jours.",
       'You can ask at any time to access, correct or delete your data, and to close your account. We reply within 30 days at most.'),
      ('p', "Pour protéger votre compte, nous vérifions que la demande vient bien de vous, en vous écrivant à l'adresse e-mail de votre compte. Certaines informations peuvent être conservées si la loi l'exige.",
       'To protect your account, we check that the request really comes from you by writing to your account email. Some information may be kept where the law requires it.')]),
]


def deletion_form():
    reasons = [('suppression', 'Supprimer mes données et fermer mon compte', 'Delete my data and close my account'),
               ('acces', 'Recevoir une copie de mes données', 'Receive a copy of my data'),
               ('correction', 'Corriger mes données', 'Correct my data')]
    opts = ''.join('<label class="check"><input type="radio" name="demande" value="%s" required%s> <span>%s</span></label>'
                   % (v, ' checked' if i == 0 else '', T(fr, en)) for i, (v, fr, en) in enumerate(reasons))
    return ('<h2>%s</h2><form class="form" name="donnees-personnelles" method="POST" action="merci.html" data-netlify="true" '
            'netlify-honeypot="bot-field" data-form><input type="hidden" name="form-name" value="donnees-personnelles">'
            '<p class="hp" aria-hidden="true"><label>Ne pas remplir <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'
            '<div class="form-row">%s%s</div><fieldset class="field"><legend>%s</legend>%s</fieldset>'
            '<div class="field"><label for="dd-precisions">%s</label><textarea id="dd-precisions" name="precisions" rows="3" maxlength="1000"></textarea></div>'
            '<label class="check"><input type="checkbox" name="confirmation" value="oui" required> <span>%s</span></label>'
            '<div><button class="btn btn-primary" type="submit">%s</button></div><p class="form-status" role="status" tabindex="-1"></p></form>'
            % (T('Faire une demande', 'Make a request'),
               afield('dd', 'nom', 'Nom et prénom', 'Full name', req=True, ac='name', extra=' maxlength="120"'),
               afield('dd', 'email', "E-mail de votre compte", 'Your account email', typ='email', req=True, ac='email', extra=' maxlength="200"'),
               T('Votre demande', 'Your request') + REQ, opts,
               T('Précisions (facultatif)', 'Details (optional)'),
               T("Je confirme être la personne concernée par ces données.", 'I confirm I am the person these data relate to.'),
               T('Envoyer ma demande', 'Send my request')))


def build_legal_pages():
    legal_page('conditions-utilisation.html', ("Conditions d'utilisation", 'Terms of use'), ("Conditions d'utilisation", 'Terms of use'),
               ("Les règles d'utilisation du site et de l'espace membre KAME GROUP.", 'The rules for using the KAME GROUP website and member area.'),
               TERMS, ("Conditions d'utilisation", 'Terms of use'),
               "Conditions d'utilisation du site et de l'espace membre KAME GROUP : accès, engagements, absence de conseil en investissement, données et droit applicable.")
    legal_page('cookies.html', ('Cookies', 'Cookies'), ('Politique cookies', 'Cookie policy'),
               ('Ce que le site enregistre dans votre navigateur, et comment le gérer.', 'What the website stores in your browser, and how to manage it.'),
               COOKIES, ('Politique cookies', 'Cookie policy'),
               "Politique cookies de KAME GROUP : aucun cookie publicitaire ni de pistage, seulement le strict nécessaire. Gérez vos préférences.",
               extra='<p><button type="button" class="btn btn-outline" data-cookie-clear>%s</button></p><p class="form-status" role="status" data-cookie-status></p>'
                     % T('Effacer les données enregistrées', 'Erase stored data'))
    rows = [(T('Responsable de la publication', 'Publication director'), PUBLISHER)]
    for label, val in [(T('Forme juridique', 'Legal form'), LEGAL_ENTITY), ('RCCM', LEGAL_RCCM), ('NIF', LEGAL_NIF),
                       (T('Adresse', 'Address'), LEGAL_ADDRESS)]:
        if val:
            rows.append((label, val))
    sep = ': ' if MODE == 'en' else '&#8239;: '
    ident = '<ul>%s</ul>' % ''.join('<li><strong>%s</strong>%s%s</li>' % (r[0], sep, r[1]) for r in rows)
    legal_page('mentions-legales.html', ('Mentions légales', 'Legal notice'), ('Mentions légales', 'Legal notice'),
               ('Qui édite et héberge ce site.', 'Who publishes and hosts this website.'),
               NOTICE, ('Mentions légales', 'Legal notice'), 'Mentions légales de KAME GROUP : éditeur, responsable de la publication, hébergeur et crédits.',
               extra=ident)
    legal_page('tarifs-remboursements.html', ('Tarifs et remboursements', 'Pricing and refunds'), ('Tarifs et remboursements', 'Pricing and refunds'),
               ('Ce que coûte KAME GROUP aujourd\'hui, et nos règles pour la suite.', 'What KAME GROUP costs today, and our rules for later.'),
               PRICING, ('Tarifs et remboursements', 'Pricing and refunds'),
               'Tarifs et remboursements KAME GROUP : accès gratuit au prototype, aucun frais caché, conditions publiées avant toute offre payante.',
               visual='pay')
    legal_page('accessibilite.html', ('Accessibilité', 'Accessibility'), ('Accessibilité', 'Accessibility'),
               ('Un site utilisable par tous.', 'A website for everyone.'), ACCESS, ('Accessibilité', 'Accessibility'),
               "Déclaration d'accessibilité de KAME GROUP : navigation au clavier, textes alternatifs, contrastes et formulaires accessibles.")
    legal_page('suppression-donnees.html', ('Supprimer mes données', 'Delete my data'), ('Vos données, vos droits', 'Your data, your rights'),
               ('Accéder à vos données, les corriger, les supprimer ou fermer votre compte.', 'Access, correct or delete your data, or close your account.'),
               DELETION, ('Supprimer mes données', 'Delete my data'),
               'Demandez l\'accès, la correction ou la suppression de vos données personnelles chez KAME GROUP, et la fermeture de votre compte.',
               extra=deletion_form())
    groups = [(('Découvrir', 'Discover'), [('index.html', 'Accueil', 'Home'), ('contact.html', 'Contact', 'Contact')]),
              (('Outils et services', 'Tools and services'), [(u, t[0], t[1]) for u, _, t, _ in NAV_TOOLS] + [('formations.html', 'Formations', 'Training')]),
              (('Le groupe', 'The group'), [(u, t[0], t[1]) for u, _, t, _ in NAV_GROUP] + [('valeurs.html', 'Nos valeurs', 'Our values'), ('talent.html', 'Talent', 'Talent')]),
              (('Espace membre', 'Member area'), [(p['page'], p['name'][0], p['name'][1]) for p in PROFILES] + [('connexion.html', 'Se connecter', 'Log in')]),
              (('Informations légales', 'Legal information'), [(u, fr, en) for u, fr, en in LEGAL_NAV if u != 'plan-du-site.html'])]
    body = ''.join('<h2>%s</h2><ul>%s</ul>' % (T(*g), ''.join('<li><a href="%s">%s</a></li>' % (u, T(fr, en)) for u, fr, en in items))
                   for g, items in groups)
    hero = page_hero(T('Plan du site', 'Site map'), T('Navigation', 'Navigation'), T('Plan du site', 'Site map'),
                     T('Toutes les pages du site KAME GROUP.', 'All pages of the KAME GROUP website.'), '', profile_visual('garde', 'garde'))
    page('plan-du-site.html', 'Plan du site | KAME GROUP', 'Site map | KAME GROUP', 'Plan du site KAME GROUP : toutes les pages.',
         hero + '<section class="section"><div class="container"><article class="legal" data-reveal>%s</article></div></section>' % body)


def build_public_pages():
    index_page()
    build_profiles()
    build_other_pages()
    build_service_pages()
    build_more_pages()
    build_privacy()
    build_legal_pages()


if __name__ == '__main__':
    os.makedirs(DIST, exist_ok=True)
    for MODE in ('fr', 'en'):
        build_public_pages()
    MODE = 'bi'
    build_app_pages()
    build_auth_pages()
    build_seo_files()
    build_icons_js()
    build_og_images()
    print('OK', sorted(f for f in os.listdir(DIST) if f.endswith(('.html', '.xml', '.txt'))))

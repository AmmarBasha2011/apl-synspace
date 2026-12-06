"""مولّد تلقائياً — مكتبة synspace لـ APL.

مكتبة synspace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية synspace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYNSPACE_FUNCS = {
    "سينسباك_بيانات_اعكس": "synspace.data.reverse",
    "سينسباك_بيانات_جلب_بلوكس": "synspace.data.get_blocks",
    "سينسباك_بيانات_جلب_ريكتيونس": "synspace.data.get_reactions",
    "سينسباك_بيانات_ماك_بلوكس": "synspace.data.make_blocks",
    "سينسباك_دراو_دراو_ركسن": "synspace.draw.draw_rxn",
    "سينسباك_ريوس_REOS": "synspace.reos.REOS",
    "سينسباك_ريوس_REOS_اقرأ_روليس": "synspace.reos.REOS.read_rules",
    "سينسباك_ريوس_REOS_بارس_سمارتس": "synspace.reos.REOS.parse_smarts",
    "سينسباك_ريوس_REOS_بروسيس_سميليس": "synspace.reos.REOS.process_smiles",
    "سينسباك_ريوس_REOS_بروسيس_مول": "synspace.reos.REOS.process_mol",
    "سينسباك_ريوس_REOS_جلب_افيلابل_رول_سيتس": "synspace.reos.REOS.get_available_rule_sets",
    "سينسباك_ريوس_REOS_جلب_اكتيف_رول_سيتس": "synspace.reos.REOS.get_active_rule_sets",
    "سينسباك_ريوس_REOS_جلب_رول_ملف_لوكاتيون": "synspace.reos.REOS.get_rule_file_location",
    "سينسباك_ريوس_REOS_ضبط_اكتيف_رول_سيتس": "synspace.reos.REOS.set_active_rule_sets",
    "سينسباك_سينسباك_بروب_ترانسفورم": "synspace.synspace.prob_transform",
    "سينسباك_سينسباك_تشيميكال_سباك": "synspace.synspace.chemical_space",
    "سينسباك_سينسباك_ريترو": "synspace.synspace.retro",
    "سينسباك_سينسباك_فوروارد": "synspace.synspace.forward",
    "سينسباك_سينسباك_ميرج_بروبس": "synspace.synspace.merge_props",
    "سينسباك_وتيلس_اتوم_طابق": "synspace.utils.atom_match",
    "سينسباك_وتيلس_احذف_دوبس": "synspace.utils.remove_dups",
    "سينسباك_وتيلس_جد_بروب": "synspace.utils.find_prop",
    "سينسباك_وتيلس_جلب_فب": "synspace.utils.get_fp",
    "سينسباك_وتيلس_رتّب_مولس": "synspace.utils.sort_mols",
    "سينسباك_وتيلس_ريوس_صفّي": "synspace.utils.reos_filter",
    "سينسباك_وتيلس_سطّح": "synspace.utils.flatten",
    "سينسباك_وتيلس_طابق_كلوستير": "synspace.utils.match_cluster",
    "سينسباك_وتيلس_مولديف": "synspace.utils.moldiff",
    "سينسباك_وتيلس_يكستراكت": "synspace.utils.extract",
}

SYNSPACE_CONSTS = {
}

IMPORT_MODULES = ['synspace', 'synspace.data', 'synspace.draw', 'synspace.reos', 'synspace.synspace', 'synspace.utils']
IMPORT_CHECK = r"(?<![\w.])(?:synspace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYNSPACE_HELP = [
    "# synspace - مكتبة synspace للغة APL",
]

_SYNSPACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _synspace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYNSPACE_CONSTS:
        return SYNSPACE_CONSTS[word]
    if word in SYNSPACE_FUNCS:
        return SYNSPACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYNSPACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYNSPACE_TOKEN.sub(_synspace_replace, text)

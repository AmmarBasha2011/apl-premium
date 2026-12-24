"""مولّد تلقائياً — مكتبة premium لـ APL.

مكتبة premium للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية premium، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREMIUM_FUNCS = {
    "بريميوم_بلوي_بلوي": "premium.blue.Blue",
    "بريميوم_بلوي_بلوي_بينج": "premium.blue.Blue.ping",
    "بريميوم_بلوي_بلوي_جلب_اك_حجم": "premium.blue.Blue.get_ack_size",
    "بريميوم_بلوي_بلوي_جلب_فاريابليس": "premium.blue.Blue.get_variables",
    "بريميوم_بلوي_بلوي_ريبوت": "premium.blue.Blue.reboot",
    "بريميوم_بلوي_بلوي_سلو_إيقاف": "premium.blue.Blue.slow_stop",
    "بريميوم_بلوي_بلوي_ضبط_فاريابليس": "premium.blue.Blue.set_variables",
    "بريميوم_بلوي_بلوي_كاليبرات": "premium.blue.Blue.calibrate",
    "بريميوم_بلوي_بلوي_يبروم_اكتب": "premium.blue.Blue.EEPROM_write",
    "بريميوم_بلوي_شغّل_موديس": "premium.blue.RunModes",
    "بريميوم_بلوي_فهرس": "premium.blue.Index",
    "بريميوم_بلوي_كوماندس": "premium.blue.Commands",
    "بريميوم_بلوي_ماستير": "premium.blue.Master",
    "بريميوم_بلوي_ماستير_اتاتش": "premium.blue.Master.attach",
    "بريميوم_بلوي_ماستير_بارس_ريسيفيد": "premium.blue.Master.parse_received",
    "بريميوم_بلوي_ماستير_بوسي_انتظار": "premium.blue.Master.busy_wait",
    "بريميوم_بلوي_ماستير_بينج": "premium.blue.Master.ping",
    "بريميوم_بلوي_ماستير_جلب_فاريابليس": "premium.blue.Master.get_variables",
    "بريميوم_بلوي_ماستير_ريبوت": "premium.blue.Master.reboot",
    "بريميوم_بلوي_ماستير_سلو_إيقاف": "premium.blue.Master.slow_stop",
    "بريميوم_بلوي_ماستير_ضبط_فاريابل_كومبينيد": "premium.blue.Master.set_variable_combined",
    "بريميوم_بلوي_ماستير_ضبط_فاريابليس": "premium.blue.Master.set_variables",
    "بريميوم_بلوي_ماستير_كاليبرات": "premium.blue.Master.calibrate",
    "بريميوم_بلوي_ماستير_يبروم_اكتب": "premium.blue.Master.EEPROM_write",
    "بريميوم_وس_مودوليس_USB_سيريال_بورت": "premium.osModules.USB_serial_port",
    "بريميوم_وس_مودوليس_وهيتش_OS": "premium.osModules.whichOS",
}

PREMIUM_CONSTS = {
    "بريميوم_بلوي_كوماندس_ACK": "premium.blue.Commands.ACK",
    "بريميوم_بلوي_كوماندس_BL_JUMP": "premium.blue.Commands.BL_JUMP",
    "بريميوم_بلوي_كوماندس_PING": "premium.blue.Commands.PING",
    "بريميوم_بلوي_كوماندس_READ": "premium.blue.Commands.READ",
    "بريميوم_بلوي_كوماندس_READ_SYNC": "premium.blue.Commands.READ_SYNC",
    "بريميوم_بلوي_كوماندس_SLOW_STOP": "premium.blue.Commands.SLOW_STOP",
    "بريميوم_بلوي_كوماندس_STOP": "premium.blue.Commands.STOP",
    "بريميوم_بلوي_كوماندس_WRITE": "premium.blue.Commands.WRITE",
    "بريميوم_بلوي_كوماندس_WRITE_ACK": "premium.blue.Commands.WRITE_ACK",
    "بريميوم_بلوي_كوماندس_WRITE_SYNC": "premium.blue.Commands.WRITE_SYNC",
    "بريميوم_بلوي_كوماندس_ريبوت": "premium.blue.Commands.REBOOT",
    "بريميوم_بلوي_كوماندس_كاليبرات": "premium.blue.Commands.CALIBRATE",
    "بريميوم_بلوي_كوماندس_يبروم_WRITE": "premium.blue.Commands.EEPROM_WRITE",
    "بريميوم_بلوي_كوماندس_يبروم_WRITE_ACK": "premium.blue.Commands.EEPROM_WRITE_ACK",
}

IMPORT_MODULES = ['premium', 'premium.blue', 'premium.osModules']
IMPORT_CHECK = r"(?<![\w.])(?:premium)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREMIUM_HELP = [
    "# premium - مكتبة premium للغة APL",
]

_PREMIUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _premium_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREMIUM_CONSTS:
        return PREMIUM_CONSTS[word]
    if word in PREMIUM_FUNCS:
        return PREMIUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREMIUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREMIUM_TOKEN.sub(_premium_replace, text)

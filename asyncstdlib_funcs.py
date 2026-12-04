"""مولّد تلقائياً — مكتبة asyncstdlib لـ APL.

مكتبة asyncstdlib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asyncstdlib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCSTDLIB_FUNCS = {
    "اسينكستدليب_اسينكتولس_أي_تكرار": "asyncstdlib.asynctools.any_iter",
    "اسينكستدليب_اسينكتولس_ابلي": "asyncstdlib.asynctools.apply",
    "اسينكستدليب_اسينكتولس_اويت_يتش": "asyncstdlib.asynctools.await_each",
    "اسينكستدليب_اسينكتولس_بورو": "asyncstdlib.asynctools.borrow",
    "اسينكستدليب_اسينكتولس_تزامن": "asyncstdlib.asynctools.sync",
    "اسينكستدليب_اسينكتولس_سكوبيد_تكرار": "asyncstdlib.asynctools.scoped_iter",
    "اسينكستدليب_بويلتينس_أدنى": "asyncstdlib.builtins.min",
    "اسينكستدليب_بويلتينس_أقصى": "asyncstdlib.builtins.max",
    "اسينكستدليب_بويلتينس_أي": "asyncstdlib.builtins.any",
    "اسينكستدليب_بويلتينس_اضمم": "asyncstdlib.builtins.zip",
    "اسينكستدليب_بويلتينس_اكالابل_مكرر": "asyncstdlib.builtins.acallable_iterator",
    "اسينكستدليب_بويلتينس_انيكست": "asyncstdlib.builtins.anext",
    "اسينكستدليب_بويلتينس_تكرار": "asyncstdlib.builtins.iter",
    "اسينكستدليب_بويلتينس_صف": "asyncstdlib.builtins.tuple",
    "اسينكستدليب_بويلتينس_صفّي": "asyncstdlib.builtins.filter",
    "اسينكستدليب_بويلتينس_ضبط": "asyncstdlib.builtins.set",
    "اسينكستدليب_بويلتينس_طبّق": "asyncstdlib.builtins.map",
    "اسينكستدليب_بويلتينس_قائمة": "asyncstdlib.builtins.list",
    "اسينكستدليب_بويلتينس_قاموس": "asyncstdlib.builtins.dict",
    "اسينكستدليب_بويلتينس_كل": "asyncstdlib.builtins.all",
    "اسينكستدليب_بويلتينس_مجموع": "asyncstdlib.builtins.sum",
    "اسينكستدليب_بويلتينس_مرتب": "asyncstdlib.builtins.sorted",
    "اسينكستدليب_بويلتينس_ينوميرات": "asyncstdlib.builtins.enumerate",
    "اسينكستدليب_فونكتولس_LRU_اسينك_كالابل": "asyncstdlib.functools.LRUAsyncCallable",
    "اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_امسح": "asyncstdlib.functools.LRUAsyncCallable.cache_clear",
    "اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_باراميتيرس": "asyncstdlib.functools.LRUAsyncCallable.cache_parameters",
    "اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_تجاهل": "asyncstdlib.functools.LRUAsyncCallable.cache_discard",
    "اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_معلومات": "asyncstdlib.functools.LRUAsyncCallable.cache_info",
    "اسينكستدليب_فونكتولس_الأقل_حديثاً_ذاكرة_مؤقتة": "asyncstdlib.functools.lru_cache",
    "اسينكستدليب_فونكتولس_اويتابل_قيمة": "asyncstdlib.functools.AwaitableValue",
    "اسينكستدليب_فونكتولس_ذاكرة_مؤقتة": "asyncstdlib.functools.cache",
    "اسينكستدليب_فونكتولس_ذاكرة_مؤقتة_باراميتيرس": "asyncstdlib.functools.CacheParameters",
    "اسينكستدليب_فونكتولس_ذاكرة_مؤقتة_معلومات": "asyncstdlib.functools.CacheInfo",
    "اسينكستدليب_فونكتولس_ريدوك": "asyncstdlib.functools.reduce",
    "اسينكستدليب_فونكتولس_مخزّن_بروبيرتي": "asyncstdlib.functools.CachedProperty",
    "اسينكستدليب_فونكتولس_مخزّن_بروبيرتي_2": "asyncstdlib.functools.cached_property",
    "اسينكستدليب_كونتيكستليب_كلوسينج": "asyncstdlib.contextlib.closing",
    "اسينكستدليب_كونتيكستليب_كونتيكست_مزخرف": "asyncstdlib.contextlib.ContextDecorator",
    "اسينكستدليب_كونتيكستليب_كونتيكستماناجير": "asyncstdlib.contextlib.contextmanager",
    "اسينكستدليب_كونتيكستليب_نولكونتيكست": "asyncstdlib.contextlib.nullcontext",
    "اسينكستدليب_كونتيكستليب_يكسيت_ستاك": "asyncstdlib.contextlib.ExitStack",
    "اسينكستدليب_كونتيكستليب_يكسيت_ستاك_اسحب_كل": "asyncstdlib.contextlib.ExitStack.pop_all",
    "اسينكستدليب_كونتيكستليب_يكسيت_ستاك_اكلوس": "asyncstdlib.contextlib.ExitStack.aclose",
    "اسينكستدليب_كونتيكستليب_يكسيت_ستاك_بوش": "asyncstdlib.contextlib.ExitStack.push",
    "اسينكستدليب_كونتيكستليب_يكسيت_ستاك_رد_نداء": "asyncstdlib.contextlib.ExitStack.callback",
    "اسينكستدليب_كونتيكستليب_يكسيت_ستاك_ينتير_كونتيكست": "asyncstdlib.contextlib.ExitStack.enter_context",
    "اسينكستدليب_هيبق_اعكس_LT": "asyncstdlib.heapq.ReverseLT",
    "اسينكستدليب_هيبق_ميرج": "asyncstdlib.heapq.merge",
    "اسينكستدليب_هيبق_نسماليست": "asyncstdlib.heapq.nsmallest",
    "اسينكستدليب_هيبق_نلارجيست": "asyncstdlib.heapq.nlargest",
    "اسينكستدليب_يتيرتولس_أسقط_طالما": "asyncstdlib.itertools.dropwhile",
    "اسينكستدليب_يتيرتولس_أضف": "asyncstdlib.itertools.add",
    "اسينكستدليب_يتيرتولس_اضمم_الأطول": "asyncstdlib.itertools.zip_longest",
    "اسينكستدليب_يتيرتولس_باتشيد": "asyncstdlib.itertools.batched",
    "اسينكستدليب_يتيرتولس_بيرويس": "asyncstdlib.itertools.pairwise",
    "اسينكستدليب_يتيرتولس_تي": "asyncstdlib.itertools.tee",
    "اسينكستدليب_يتيرتولس_تي_اكلوس": "asyncstdlib.itertools.tee.aclose",
    "اسينكستدليب_يتيرتولس_تي_بير": "asyncstdlib.itertools.TeePeer",
    "اسينكستدليب_يتيرتولس_تي_بير_اكلوس": "asyncstdlib.itertools.TeePeer.aclose",
    "اسينكستدليب_يتيرتولس_جراوبي": "asyncstdlib.itertools.groupby",
    "اسينكستدليب_يتيرتولس_جراوبي_اكلوس": "asyncstdlib.itertools.groupby.aclose",
    "اسينكستدليب_يتيرتولس_خذ_طالما": "asyncstdlib.itertools.takewhile",
    "اسينكستدليب_يتيرتولس_دورة": "asyncstdlib.itertools.cycle",
    "اسينكستدليب_يتيرتولس_راكم": "asyncstdlib.itertools.accumulate",
    "اسينكستدليب_يتيرتولس_ستارماب": "asyncstdlib.itertools.starmap",
    "اسينكستدليب_يتيرتولس_سلسلة": "asyncstdlib.itertools.chain",
    "اسينكستدليب_يتيرتولس_سلسلة_اكلوس": "asyncstdlib.itertools.chain.aclose",
    "اسينكستدليب_يتيرتولس_سلسلة_فروم_يتيرابل": "asyncstdlib.itertools.chain.from_iterable",
    "اسينكستدليب_يتيرتولس_شريحة_تكرار": "asyncstdlib.itertools.islice",
    "اسينكستدليب_يتيرتولس_فيلتيرفالس": "asyncstdlib.itertools.filterfalse",
    "اسينكستدليب_يتيرتولس_كومبريس": "asyncstdlib.itertools.compress",
    "اسينكستدليب_يتيرتولس_نو_قفل": "asyncstdlib.itertools.NoLock",
    "اسينكستدليب_يتيرتولس_يدينتيتي": "asyncstdlib.itertools.identity",
}

ASYNCSTDLIB_CONSTS = {
    "اسينكستدليب_يتيرتولس_TYPE_تشيكينج": "asyncstdlib.itertools.TYPE_CHECKING",
}

IMPORT_MODULES = ['asyncstdlib', 'asyncstdlib.asynctools', 'asyncstdlib.builtins', 'asyncstdlib.contextlib', 'asyncstdlib.functools', 'asyncstdlib.heapq', 'asyncstdlib.itertools']
IMPORT_CHECK = r"(?<![\w.])(?:asyncstdlib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCSTDLIB_HELP = [
    "# asyncstdlib - مكتبة asyncstdlib للغة APL",
]

_ASYNCSTDLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asyncstdlib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCSTDLIB_CONSTS:
        return ASYNCSTDLIB_CONSTS[word]
    if word in ASYNCSTDLIB_FUNCS:
        return ASYNCSTDLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCSTDLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCSTDLIB_TOKEN.sub(_asyncstdlib_replace, text)

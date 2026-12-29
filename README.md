Last updated: 2026-12-04

# مكتبة asyncstdlib للغة APL

مكتبة asyncstdlib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asyncstdlib`.

## التثبيت

```
عمار مكتبة تحميل asyncstdlib
```

أو من داخل مشروعك:

```apl
استورد asyncstdlib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asyncstdlib`، فلازم تكون متسطبة:

```
pip install asyncstdlib
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 73، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسينكستدليب_اسينكتولس_أي_تكرار` | `asyncstdlib.asynctools.any_iter` | دالة |
| `اسينكستدليب_اسينكتولس_ابلي` | `asyncstdlib.asynctools.apply` | دالة |
| `اسينكستدليب_اسينكتولس_اويت_يتش` | `asyncstdlib.asynctools.await_each` | دالة |
| `اسينكستدليب_اسينكتولس_بورو` | `asyncstdlib.asynctools.borrow` | دالة |
| `اسينكستدليب_اسينكتولس_تزامن` | `asyncstdlib.asynctools.sync` | دالة |
| `اسينكستدليب_اسينكتولس_سكوبيد_تكرار` | `asyncstdlib.asynctools.scoped_iter` | دالة |
| `اسينكستدليب_بويلتينس_أدنى` | `asyncstdlib.builtins.min` | دالة |
| `اسينكستدليب_بويلتينس_أقصى` | `asyncstdlib.builtins.max` | دالة |
| `اسينكستدليب_بويلتينس_أي` | `asyncstdlib.builtins.any` | دالة |
| `اسينكستدليب_بويلتينس_اضمم` | `asyncstdlib.builtins.zip` | دالة |
| `اسينكستدليب_بويلتينس_اكالابل_مكرر` | `asyncstdlib.builtins.acallable_iterator` | دالة |
| `اسينكستدليب_بويلتينس_انيكست` | `asyncstdlib.builtins.anext` | دالة |
| `اسينكستدليب_بويلتينس_تكرار` | `asyncstdlib.builtins.iter` | دالة |
| `اسينكستدليب_بويلتينس_صف` | `asyncstdlib.builtins.tuple` | دالة |
| `اسينكستدليب_بويلتينس_صفّي` | `asyncstdlib.builtins.filter` | دالة |
| `اسينكستدليب_بويلتينس_ضبط` | `asyncstdlib.builtins.set` | دالة |
| `اسينكستدليب_بويلتينس_طبّق` | `asyncstdlib.builtins.map` | دالة |
| `اسينكستدليب_بويلتينس_قائمة` | `asyncstdlib.builtins.list` | دالة |
| `اسينكستدليب_بويلتينس_قاموس` | `asyncstdlib.builtins.dict` | دالة |
| `اسينكستدليب_بويلتينس_كل` | `asyncstdlib.builtins.all` | دالة |
| `اسينكستدليب_بويلتينس_مجموع` | `asyncstdlib.builtins.sum` | دالة |
| `اسينكستدليب_بويلتينس_مرتب` | `asyncstdlib.builtins.sorted` | دالة |
| `اسينكستدليب_بويلتينس_ينوميرات` | `asyncstdlib.builtins.enumerate` | دالة |
| `اسينكستدليب_فونكتولس_LRU_اسينك_كالابل` | `asyncstdlib.functools.LRUAsyncCallable` | دالة |
| `اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_امسح` | `asyncstdlib.functools.LRUAsyncCallable.cache_clear` | دالة |
| `اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_باراميتيرس` | `asyncstdlib.functools.LRUAsyncCallable.cache_parameters` | دالة |
| `اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_تجاهل` | `asyncstdlib.functools.LRUAsyncCallable.cache_discard` | دالة |
| `اسينكستدليب_فونكتولس_LRU_اسينك_كالابل_ذاكرة_مؤقتة_معلومات` | `asyncstdlib.functools.LRUAsyncCallable.cache_info` | دالة |
| `اسينكستدليب_فونكتولس_الأقل_حديثاً_ذاكرة_مؤقتة` | `asyncstdlib.functools.lru_cache` | دالة |
| `اسينكستدليب_فونكتولس_اويتابل_قيمة` | `asyncstdlib.functools.AwaitableValue` | دالة |
| `اسينكستدليب_فونكتولس_ذاكرة_مؤقتة` | `asyncstdlib.functools.cache` | دالة |
| `اسينكستدليب_فونكتولس_ذاكرة_مؤقتة_باراميتيرس` | `asyncstdlib.functools.CacheParameters` | دالة |
| `اسينكستدليب_فونكتولس_ذاكرة_مؤقتة_معلومات` | `asyncstdlib.functools.CacheInfo` | دالة |
| `اسينكستدليب_فونكتولس_ريدوك` | `asyncstdlib.functools.reduce` | دالة |
| `اسينكستدليب_فونكتولس_مخزّن_بروبيرتي` | `asyncstdlib.functools.CachedProperty` | دالة |
| `اسينكستدليب_فونكتولس_مخزّن_بروبيرتي_2` | `asyncstdlib.functools.cached_property` | دالة |
| `اسينكستدليب_كونتيكستليب_كلوسينج` | `asyncstdlib.contextlib.closing` | دالة |
| `اسينكستدليب_كونتيكستليب_كونتيكست_مزخرف` | `asyncstdlib.contextlib.ContextDecorator` | دالة |
| `اسينكستدليب_كونتيكستليب_كونتيكستماناجير` | `asyncstdlib.contextlib.contextmanager` | دالة |
| `اسينكستدليب_كونتيكستليب_نولكونتيكست` | `asyncstdlib.contextlib.nullcontext` | دالة |
| `اسينكستدليب_كونتيكستليب_يكسيت_ستاك` | `asyncstdlib.contextlib.ExitStack` | دالة |
| `اسينكستدليب_كونتيكستليب_يكسيت_ستاك_اسحب_كل` | `asyncstdlib.contextlib.ExitStack.pop_all` | دالة |
| `اسينكستدليب_كونتيكستليب_يكسيت_ستاك_اكلوس` | `asyncstdlib.contextlib.ExitStack.aclose` | دالة |
| `اسينكستدليب_كونتيكستليب_يكسيت_ستاك_بوش` | `asyncstdlib.contextlib.ExitStack.push` | دالة |
| `اسينكستدليب_كونتيكستليب_يكسيت_ستاك_رد_نداء` | `asyncstdlib.contextlib.ExitStack.callback` | دالة |
| `اسينكستدليب_كونتيكستليب_يكسيت_ستاك_ينتير_كونتيكست` | `asyncstdlib.contextlib.ExitStack.enter_context` | دالة |
| `اسينكستدليب_هيبق_اعكس_LT` | `asyncstdlib.heapq.ReverseLT` | دالة |
| `اسينكستدليب_هيبق_ميرج` | `asyncstdlib.heapq.merge` | دالة |
| `اسينكستدليب_هيبق_نسماليست` | `asyncstdlib.heapq.nsmallest` | دالة |
| `اسينكستدليب_هيبق_نلارجيست` | `asyncstdlib.heapq.nlargest` | دالة |
| `اسينكستدليب_يتيرتولس_أسقط_طالما` | `asyncstdlib.itertools.dropwhile` | دالة |
| `اسينكستدليب_يتيرتولس_أضف` | `asyncstdlib.itertools.add` | دالة |
| `اسينكستدليب_يتيرتولس_اضمم_الأطول` | `asyncstdlib.itertools.zip_longest` | دالة |
| `اسينكستدليب_يتيرتولس_باتشيد` | `asyncstdlib.itertools.batched` | دالة |
| `اسينكستدليب_يتيرتولس_بيرويس` | `asyncstdlib.itertools.pairwise` | دالة |
| `اسينكستدليب_يتيرتولس_تي` | `asyncstdlib.itertools.tee` | دالة |
| `اسينكستدليب_يتيرتولس_تي_اكلوس` | `asyncstdlib.itertools.tee.aclose` | دالة |
| `اسينكستدليب_يتيرتولس_تي_بير` | `asyncstdlib.itertools.TeePeer` | دالة |
| `اسينكستدليب_يتيرتولس_تي_بير_اكلوس` | `asyncstdlib.itertools.TeePeer.aclose` | دالة |
| `اسينكستدليب_يتيرتولس_جراوبي` | `asyncstdlib.itertools.groupby` | دالة |
| `اسينكستدليب_يتيرتولس_جراوبي_اكلوس` | `asyncstdlib.itertools.groupby.aclose` | دالة |
| `اسينكستدليب_يتيرتولس_خذ_طالما` | `asyncstdlib.itertools.takewhile` | دالة |
| `اسينكستدليب_يتيرتولس_دورة` | `asyncstdlib.itertools.cycle` | دالة |
| `اسينكستدليب_يتيرتولس_راكم` | `asyncstdlib.itertools.accumulate` | دالة |
| `اسينكستدليب_يتيرتولس_ستارماب` | `asyncstdlib.itertools.starmap` | دالة |
| `اسينكستدليب_يتيرتولس_سلسلة` | `asyncstdlib.itertools.chain` | دالة |
| `اسينكستدليب_يتيرتولس_سلسلة_اكلوس` | `asyncstdlib.itertools.chain.aclose` | دالة |
| `اسينكستدليب_يتيرتولس_سلسلة_فروم_يتيرابل` | `asyncstdlib.itertools.chain.from_iterable` | دالة |
| `اسينكستدليب_يتيرتولس_شريحة_تكرار` | `asyncstdlib.itertools.islice` | دالة |
| `اسينكستدليب_يتيرتولس_فيلتيرفالس` | `asyncstdlib.itertools.filterfalse` | دالة |
| `اسينكستدليب_يتيرتولس_كومبريس` | `asyncstdlib.itertools.compress` | دالة |
| `اسينكستدليب_يتيرتولس_نو_قفل` | `asyncstdlib.itertools.NoLock` | دالة |
| `اسينكستدليب_يتيرتولس_يدينتيتي` | `asyncstdlib.itertools.identity` | دالة |
| `اسينكستدليب_يتيرتولس_TYPE_تشيكينج` | `asyncstdlib.itertools.TYPE_CHECKING` | ثابت |

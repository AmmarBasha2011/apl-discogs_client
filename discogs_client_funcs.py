"""مولّد تلقائياً — مكتبة discogs_client لـ APL.

مكتبة discogs_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية discogs_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISCOGS_CLIENT_FUNCS = {
    "ديسكوجز_فيتشيرس_O_اوث_2_فيتشير": "discogs_client.fetchers.OAuth2Fetcher",
    "ديسكوجز_فيتشيرس_O_اوث_2_فيتشير_ستور_توكين": "discogs_client.fetchers.OAuth2Fetcher.store_token",
    "ديسكوجز_فيتشيرس_O_اوث_2_فيتشير_ستور_توكين_فروم_قس": "discogs_client.fetchers.OAuth2Fetcher.store_token_from_qs",
    "ديسكوجز_فيتشيرس_O_اوث_2_فيتشير_ضبط_فيريفير": "discogs_client.fetchers.OAuth2Fetcher.set_verifier",
    "ديسكوجز_فيتشيرس_O_اوث_2_فيتشير_فورجيت_توكين": "discogs_client.fetchers.OAuth2Fetcher.forget_token",
    "ديسكوجز_فيتشيرس_O_اوث_2_فيتشير_فيتش": "discogs_client.fetchers.OAuth2Fetcher.fetch",
    "ديسكوجز_فيتشيرس_تسجيل_ديليجاتور": "discogs_client.fetchers.LoggingDelegator",
    "ديسكوجز_فيتشيرس_تسجيل_ديليجاتور_فيتش": "discogs_client.fetchers.LoggingDelegator.fetch",
    "ديسكوجز_فيتشيرس_ريكويستس_فيتشير": "discogs_client.fetchers.RequestsFetcher",
    "ديسكوجز_فيتشيرس_ريكويستس_فيتشير_فيتش": "discogs_client.fetchers.RequestsFetcher.fetch",
    "ديسكوجز_فيتشيرس_فيتشير": "discogs_client.fetchers.Fetcher",
    "ديسكوجز_فيتشيرس_فيتشير_ريكويست": "discogs_client.fetchers.Fetcher.request",
    "ديسكوجز_فيتشيرس_فيتشير_فيتش": "discogs_client.fetchers.Fetcher.fetch",
    "ديسكوجز_فيتشيرس_فيليسيستيم_فيتشير": "discogs_client.fetchers.FilesystemFetcher",
    "ديسكوجز_فيتشيرس_فيليسيستيم_فيتشير_تشيك_التيرنات_بارامس": "discogs_client.fetchers.FilesystemFetcher.check_alternate_params",
    "ديسكوجز_فيتشيرس_فيليسيستيم_فيتشير_فيتش": "discogs_client.fetchers.FilesystemFetcher.fetch",
    "ديسكوجز_فيتشيرس_ميموري_فيتشير": "discogs_client.fetchers.MemoryFetcher",
    "ديسكوجز_فيتشيرس_ميموري_فيتشير_فيتش": "discogs_client.fetchers.MemoryFetcher.fetch",
    "ديسكوجز_فيتشيرس_وسير_توكين_ريكويستس_فيتشير": "discogs_client.fetchers.UserTokenRequestsFetcher",
    "ديسكوجز_فيتشيرس_وسير_توكين_ريكويستس_فيتشير_فيتش": "discogs_client.fetchers.UserTokenRequestsFetcher.fetch",
    "ديسكوجز_كلينت_كلينت": "discogs_client.client.Client",
    "ديسكوجز_كلينت_كلينت_ارتيست": "discogs_client.client.Client.artist",
    "ديسكوجز_كلينت_كلينت_جلب_اكسيس_توكين": "discogs_client.client.Client.get_access_token",
    "ديسكوجز_كلينت_كلينت_جلب_اوثوريز_ورل": "discogs_client.client.Client.get_authorize_url",
    "ديسكوجز_كلينت_كلينت_ريليس": "discogs_client.client.Client.release",
    "ديسكوجز_كلينت_كلينت_سيرتش": "discogs_client.client.Client.search",
    "ديسكوجز_كلينت_كلينت_ضبط_توكين": "discogs_client.client.Client.set_token",
    "ديسكوجز_كلينت_كلينت_ضبط_كونسومير_مفتاح": "discogs_client.client.Client.set_consumer_key",
    "ديسكوجز_كلينت_كلينت_ضبط_مهلة": "discogs_client.client.Client.set_timeout",
    "ديسكوجز_كلينت_كلينت_في_فور": "discogs_client.client.Client.fee_for",
    "ديسكوجز_كلينت_كلينت_قائمة": "discogs_client.client.Client.list",
    "ديسكوجز_كلينت_كلينت_لابيل": "discogs_client.client.Client.label",
    "ديسكوجز_كلينت_كلينت_ليستينج": "discogs_client.client.Client.listing",
    "ديسكوجز_كلينت_كلينت_ماستير": "discogs_client.client.Client.master",
    "ديسكوجز_كلينت_كلينت_وردير": "discogs_client.client.Client.order",
    "ديسكوجز_كلينت_كلينت_وسير": "discogs_client.client.Client.user",
    "ديسكوجز_كلينت_كلينت_يدينتيتي": "discogs_client.client.Client.identity",
    "ديسكوجز_موديلس_API_وبجيكت": "discogs_client.models.APIObject",
    "ديسكوجز_موديلس_API_وبجيكت_ميتا": "discogs_client.models.APIObjectMeta",
    "ديسكوجز_موديلس_أساس_باجيناتيد_ريسبونس": "discogs_client.models.BasePaginatedResponse",
    "ديسكوجز_موديلس_أساس_باجيناتيد_ريسبونس_باج": "discogs_client.models.BasePaginatedResponse.page",
    "ديسكوجز_موديلس_أساس_باجيناتيد_ريسبونس_رتّب": "discogs_client.models.BasePaginatedResponse.sort",
    "ديسكوجز_موديلس_أساس_باجيناتيد_ريسبونس_صفّي": "discogs_client.models.BasePaginatedResponse.filter",
    "ديسكوجز_موديلس_ارتيست": "discogs_client.models.Artist",
    "ديسكوجز_موديلس_باجيناتيد_قائمة": "discogs_client.models.PaginatedList",
    "ديسكوجز_موديلس_بريك": "discogs_client.models.Price",
    "ديسكوجز_موديلس_بريك_سوجيستيونس": "discogs_client.models.PriceSuggestions",
    "ديسكوجز_موديلس_بريماري_API_وبجيكت": "discogs_client.models.PrimaryAPIObject",
    "ديسكوجز_موديلس_بريماري_API_وبجيكت_احذف": "discogs_client.models.PrimaryAPIObject.delete",
    "ديسكوجز_موديلس_بريماري_API_وبجيكت_ريفريش": "discogs_client.models.PrimaryAPIObject.refresh",
    "ديسكوجز_موديلس_بريماري_API_وبجيكت_ساف": "discogs_client.models.PrimaryAPIObject.save",
    "ديسكوجز_موديلس_بريماري_API_وبجيكت_فيتش": "discogs_client.models.PrimaryAPIObject.fetch",
    "ديسكوجز_موديلس_تراك": "discogs_client.models.Track",
    "ديسكوجز_موديلس_راتينج": "discogs_client.models.Rating",
    "ديسكوجز_موديلس_ريليس": "discogs_client.models.Release",
    "ديسكوجز_موديلس_سيكونداري_API_وبجيكت": "discogs_client.models.SecondaryAPIObject",
    "ديسكوجز_موديلس_سيكونداري_API_وبجيكت_فيتش": "discogs_client.models.SecondaryAPIObject.fetch",
    "ديسكوجز_موديلس_سيمبل_فيلد": "discogs_client.models.SimpleField",
    "ديسكوجز_موديلس_سيمبل_فيلد_ديسكريبتور": "discogs_client.models.SimpleFieldDescriptor",
    "ديسكوجز_موديلس_فيديو": "discogs_client.models.Video",
    "ديسكوجز_موديلس_فيلد": "discogs_client.models.Field",
    "ديسكوجز_موديلس_فيلد_إلى_ديسكريبتور": "discogs_client.models.Field.to_descriptor",
    "ديسكوجز_موديلس_قائمة": "discogs_client.models.List",
    "ديسكوجز_موديلس_قائمة_عنصر": "discogs_client.models.ListItem",
    "ديسكوجز_موديلس_قائمة_فيلد": "discogs_client.models.ListField",
    "ديسكوجز_موديلس_قائمة_فيلد_ديسكريبتور": "discogs_client.models.ListFieldDescriptor",
    "ديسكوجز_موديلس_كوليكتيون_عنصر_ينستانك": "discogs_client.models.CollectionItemInstance",
    "ديسكوجز_موديلس_كوليكتيون_فولدير": "discogs_client.models.CollectionFolder",
    "ديسكوجز_موديلس_كوليكتيون_فولدير_أضف_ريليس": "discogs_client.models.CollectionFolder.add_release",
    "ديسكوجز_موديلس_كوليكتيون_فولدير_احذف_ريليس": "discogs_client.models.CollectionFolder.remove_release",
    "ديسكوجز_موديلس_كوليكتيون_فولدير_موف_ريليس": "discogs_client.models.CollectionFolder.move_release",
    "ديسكوجز_موديلس_كوليكتيون_فولدير_ونكاتيجوريز_ريليس": "discogs_client.models.CollectionFolder.uncategorize_release",
    "ديسكوجز_موديلس_كوليكتيون_قيمة": "discogs_client.models.CollectionValue",
    "ديسكوجز_موديلس_كومونيتي_ديتيلس": "discogs_client.models.CommunityDetails",
    "ديسكوجز_موديلس_لابيل": "discogs_client.models.Label",
    "ديسكوجز_موديلس_ليستينج": "discogs_client.models.Listing",
    "ديسكوجز_موديلس_ماركيتبلاك_إحصاءات": "discogs_client.models.MarketplaceStats",
    "ديسكوجز_موديلس_ماستير": "discogs_client.models.Master",
    "ديسكوجز_موديلس_ميكسيد_باجيناتيد_قائمة": "discogs_client.models.MixedPaginatedList",
    "ديسكوجز_موديلس_وانتليست": "discogs_client.models.Wantlist",
    "ديسكوجز_موديلس_وانتليست_أضف": "discogs_client.models.Wantlist.add",
    "ديسكوجز_موديلس_وانتليست_احذف": "discogs_client.models.Wantlist.remove",
    "ديسكوجز_موديلس_وانتليست_عنصر": "discogs_client.models.WantlistItem",
    "ديسكوجز_موديلس_وبجيكت_فيلد": "discogs_client.models.ObjectField",
    "ديسكوجز_موديلس_وبجيكت_فيلد_ديسكريبتور": "discogs_client.models.ObjectFieldDescriptor",
    "ديسكوجز_موديلس_وبجيكت_كوليكتيون": "discogs_client.models.ObjectCollection",
    "ديسكوجز_موديلس_وبجيكت_كوليكتيون_ديسكريبتور": "discogs_client.models.ObjectCollectionDescriptor",
    "ديسكوجز_موديلس_وردير": "discogs_client.models.Order",
    "ديسكوجز_موديلس_وردير_ميساج": "discogs_client.models.OrderMessage",
    "ديسكوجز_موديلس_وردير_ميساجيس_قائمة": "discogs_client.models.OrderMessagesList",
    "ديسكوجز_موديلس_وردير_ميساجيس_قائمة_أضف": "discogs_client.models.OrderMessagesList.add",
    "ديسكوجز_موديلس_وسير": "discogs_client.models.User",
    "ديسكوجز_موديلس_وسير_كوليكتيون_عناصر": "discogs_client.models.User.collection_items",
    "ديسكوجز_موديلس_ينفينتوري": "discogs_client.models.Inventory",
    "ديسكوجز_موديلس_ينفينتوري_أضف_ليستينج": "discogs_client.models.Inventory.add_listing",
    "ديسكوجز_وتيلس_بارس_تيميستامب": "discogs_client.utils.parse_timestamp",
    "ديسكوجز_وتيلس_باكوف": "discogs_client.utils.backoff",
    "ديسكوجز_وتيلس_تذبذب": "discogs_client.utils.jitter",
    "ديسكوجز_وتيلس_جلب_باكوف_دوراتيون": "discogs_client.utils.get_backoff_duration",
    "ديسكوجز_وتيلس_حدّث_قس": "discogs_client.utils.update_qs",
    "ديسكوجز_وتيلس_رتّب": "discogs_client.utils.Sort",
    "ديسكوجز_وتيلس_ستاتوس": "discogs_client.utils.Status",
    "ديسكوجز_وتيلس_ستاتوس_DRAFT": "discogs_client.utils.Status.DRAFT",
    "ديسكوجز_وتيلس_ستاتوس_FOR_SALE": "discogs_client.utils.Status.FOR_SALE",
    "ديسكوجز_وتيلس_ستاتوس_منتهي": "discogs_client.utils.Status.EXPIRED",
    "ديسكوجز_وتيلس_شرط": "discogs_client.utils.Condition",
    "ديسكوجز_وتيلس_شرط_FAIR": "discogs_client.utils.Condition.FAIR",
    "ديسكوجز_وتيلس_شرط_GOOD": "discogs_client.utils.Condition.GOOD",
    "ديسكوجز_وتيلس_شرط_GOOD_PLUS": "discogs_client.utils.Condition.GOOD_PLUS",
    "ديسكوجز_وتيلس_شرط_MINT": "discogs_client.utils.Condition.MINT",
    "ديسكوجز_وتيلس_شرط_NEAR_MINT": "discogs_client.utils.Condition.NEAR_MINT",
    "ديسكوجز_وتيلس_شرط_NOT_جراديد": "discogs_client.utils.Condition.NOT_GRADED",
    "ديسكوجز_وتيلس_شرط_NO_COVER": "discogs_client.utils.Condition.NO_COVER",
    "ديسكوجز_وتيلس_شرط_POOR": "discogs_client.utils.Condition.POOR",
    "ديسكوجز_وتيلس_شرط_VERY_GOOD": "discogs_client.utils.Condition.VERY_GOOD",
    "ديسكوجز_وتيلس_شرط_VERY_GOOD_PLUS": "discogs_client.utils.Condition.VERY_GOOD_PLUS",
    "ديسكوجز_وتيلس_شرط_جينيريك": "discogs_client.utils.Condition.GENERIC",
    "ديسكوجز_وتيلس_وميت_لاشيء": "discogs_client.utils.omit_none",
    "ديسكوجز_يكسيبتيونس_HTTP_خطأ": "discogs_client.exceptions.HTTPError",
    "ديسكوجز_يكسيبتيونس_اوثوريزاتيون_خطأ": "discogs_client.exceptions.AuthorizationError",
    "ديسكوجز_يكسيبتيونس_تو_كثير_محاولات_خطأ": "discogs_client.exceptions.TooManyAttemptsError",
    "ديسكوجز_يكسيبتيونس_ديسكوجس_API_خطأ": "discogs_client.exceptions.DiscogsAPIError",
    "ديسكوجز_يكسيبتيونس_كونفيجوراتيون_خطأ": "discogs_client.exceptions.ConfigurationError",
    "ديسكوجز_يكسيبتيونس_مالفورميد_ريسبونس_خطأ": "discogs_client.exceptions.MalformedResponseError",
}

DISCOGS_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['discogs_client', 'discogs_client.client', 'discogs_client.exceptions', 'discogs_client.fetchers', 'discogs_client.models', 'discogs_client.utils']
IMPORT_CHECK = r"(?<![\w.])(?:discogs_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISCOGS_CLIENT_HELP = [
    "# discogs_client - مكتبة discogs_client للغة APL",
]

_DISCOGS_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _discogs_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISCOGS_CLIENT_CONSTS:
        return DISCOGS_CLIENT_CONSTS[word]
    if word in DISCOGS_CLIENT_FUNCS:
        return DISCOGS_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISCOGS_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISCOGS_CLIENT_TOKEN.sub(_discogs_client_replace, text)

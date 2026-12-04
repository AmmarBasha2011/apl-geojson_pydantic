"""مولّد تلقائياً — مكتبة geojson_pydantic لـ APL.

مكتبة geojson_pydantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geojson_pydantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOJSON_PYDANTIC_FUNCS = {
    "جيوجسون_بيدانتيك_أنواع_بوسيتيون_2_D": "geojson_pydantic.types.Position2D",
    "جيوجسون_بيدانتيك_أنواع_بوسيتيون_3_D": "geojson_pydantic.types.Position3D",
    "جيوجسون_بيدانتيك_جيوميتريس_بارس_جيوميتري_وبج": "geojson_pydantic.geometries.parse_geometry_obj",
    "جيوجسون_بيدانتيك_جيوميتريس_بوليجون": "geojson_pydantic.geometries.Polygon",
    "جيوجسون_بيدانتيك_جيوميتريس_بوليجون_إنشاء": "geojson_pydantic.geometries.Polygon.create",
    "جيوجسون_بيدانتيك_جيوميتريس_بوليجون_تشيك_كلوسور": "geojson_pydantic.geometries.Polygon.check_closure",
    "جيوجسون_بيدانتيك_جيوميتريس_بوليجون_فروم_باوندس": "geojson_pydantic.geometries.Polygon.from_bounds",
    "جيوجسون_بيدانتيك_جيوميتريس_بوينت": "geojson_pydantic.geometries.Point",
    "جيوجسون_بيدانتيك_جيوميتريس_بوينت_إنشاء": "geojson_pydantic.geometries.Point.create",
    "جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون": "geojson_pydantic.geometries.GeometryCollection",
    "جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون_إنشاء": "geojson_pydantic.geometries.GeometryCollection.create",
    "جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون_تشيك_جيوميتريس": "geojson_pydantic.geometries.GeometryCollection.check_geometries",
    "جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون_تكرار": "geojson_pydantic.geometries.GeometryCollection.iter",
    "جيوجسون_بيدانتيك_جيوميتريس_سطر_نص": "geojson_pydantic.geometries.LineString",
    "جيوجسون_بيدانتيك_جيوميتريس_سطر_نص_إنشاء": "geojson_pydantic.geometries.LineString.create",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوليجون": "geojson_pydantic.geometries.MultiPolygon",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوليجون_إنشاء": "geojson_pydantic.geometries.MultiPolygon.create",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوليجون_تشيك_كلوسور": "geojson_pydantic.geometries.MultiPolygon.check_closure",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوينت": "geojson_pydantic.geometries.MultiPoint",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوينت_إنشاء": "geojson_pydantic.geometries.MultiPoint.create",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_سطر_نص": "geojson_pydantic.geometries.MultiLineString",
    "جيوجسون_بيدانتيك_جيوميتريس_مولتي_سطر_نص_إنشاء": "geojson_pydantic.geometries.MultiLineString.create",
    "جيوجسون_بيدانتيك_فيتوريس_فيتور": "geojson_pydantic.features.Feature",
    "جيوجسون_بيدانتيك_فيتوريس_فيتور_ضبط_جيوميتري": "geojson_pydantic.features.Feature.set_geometry",
    "جيوجسون_بيدانتيك_فيتوريس_فيتور_كوليكتيون": "geojson_pydantic.features.FeatureCollection",
    "جيوجسون_بيدانتيك_فيتوريس_فيتور_كوليكتيون_تكرار": "geojson_pydantic.features.FeatureCollection.iter",
}

GEOJSON_PYDANTIC_CONSTS = {
}

IMPORT_MODULES = ['geojson_pydantic', 'geojson_pydantic.features', 'geojson_pydantic.geometries', 'geojson_pydantic.types']
IMPORT_CHECK = r"(?<![\w.])(?:geojson_pydantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOJSON_PYDANTIC_HELP = [
    "# geojson_pydantic - مكتبة geojson_pydantic للغة APL",
]

_GEOJSON_PYDANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geojson_pydantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOJSON_PYDANTIC_CONSTS:
        return GEOJSON_PYDANTIC_CONSTS[word]
    if word in GEOJSON_PYDANTIC_FUNCS:
        return GEOJSON_PYDANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOJSON_PYDANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOJSON_PYDANTIC_TOKEN.sub(_geojson_pydantic_replace, text)

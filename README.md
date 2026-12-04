# مكتبة geojson_pydantic للغة APL

مكتبة geojson_pydantic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `geojson_pydantic`.

## التثبيت

```
عمار مكتبة تحميل geojson_pydantic
```

أو من داخل مشروعك:

```apl
استورد geojson_pydantic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `geojson_pydantic`، فلازم تكون متسطبة:

```
pip install geojson-pydantic
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيوجسون_بيدانتيك_أنواع_بوسيتيون_2_D` | `geojson_pydantic.types.Position2D` | دالة |
| `جيوجسون_بيدانتيك_أنواع_بوسيتيون_3_D` | `geojson_pydantic.types.Position3D` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بارس_جيوميتري_وبج` | `geojson_pydantic.geometries.parse_geometry_obj` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بوليجون` | `geojson_pydantic.geometries.Polygon` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بوليجون_إنشاء` | `geojson_pydantic.geometries.Polygon.create` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بوليجون_تشيك_كلوسور` | `geojson_pydantic.geometries.Polygon.check_closure` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بوليجون_فروم_باوندس` | `geojson_pydantic.geometries.Polygon.from_bounds` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بوينت` | `geojson_pydantic.geometries.Point` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_بوينت_إنشاء` | `geojson_pydantic.geometries.Point.create` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون` | `geojson_pydantic.geometries.GeometryCollection` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون_إنشاء` | `geojson_pydantic.geometries.GeometryCollection.create` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون_تشيك_جيوميتريس` | `geojson_pydantic.geometries.GeometryCollection.check_geometries` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_جيوميتري_كوليكتيون_تكرار` | `geojson_pydantic.geometries.GeometryCollection.iter` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_سطر_نص` | `geojson_pydantic.geometries.LineString` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_سطر_نص_إنشاء` | `geojson_pydantic.geometries.LineString.create` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوليجون` | `geojson_pydantic.geometries.MultiPolygon` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوليجون_إنشاء` | `geojson_pydantic.geometries.MultiPolygon.create` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوليجون_تشيك_كلوسور` | `geojson_pydantic.geometries.MultiPolygon.check_closure` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوينت` | `geojson_pydantic.geometries.MultiPoint` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_بوينت_إنشاء` | `geojson_pydantic.geometries.MultiPoint.create` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_سطر_نص` | `geojson_pydantic.geometries.MultiLineString` | دالة |
| `جيوجسون_بيدانتيك_جيوميتريس_مولتي_سطر_نص_إنشاء` | `geojson_pydantic.geometries.MultiLineString.create` | دالة |
| `جيوجسون_بيدانتيك_فيتوريس_فيتور` | `geojson_pydantic.features.Feature` | دالة |
| `جيوجسون_بيدانتيك_فيتوريس_فيتور_ضبط_جيوميتري` | `geojson_pydantic.features.Feature.set_geometry` | دالة |
| `جيوجسون_بيدانتيك_فيتوريس_فيتور_كوليكتيون` | `geojson_pydantic.features.FeatureCollection` | دالة |
| `جيوجسون_بيدانتيك_فيتوريس_فيتور_كوليكتيون_تكرار` | `geojson_pydantic.features.FeatureCollection.iter` | دالة |

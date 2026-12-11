# ابدأ من هنا - مشروع كشف أضرار الطرق

## فكرة المشروع
نستخدم YOLO لاكتشاف موقع الضرر في صورة الطريق وتصنيفه إلى واحدة من الفئات الأربع:
- D00: شقوق طولية
- D10: شقوق عرضية
- D20: تشققات شبكية (Alligator)
- D40: حفر (Potholes)

## الأدوات
- Google Colab لتشغيل الـ Notebooks والتدريب.
- Google Drive لحفظ Dataset والبيانات المجهزة وملفات الأوزان.
- GitHub لحفظ الكود والـ Notebooks والإعدادات والتوثيق.

## قبل التدريب
1. سوار تفحص بنية RDD2022 وملفات الـ Annotations.
2. نتأكد من Class IDs وصحة الـ Bounding Boxes.
3. نحدد Train وValidation، ونستخدم Test فقط إذا كانت تسمياته متوفرة.
4. لا نبدأ التدريب قبل تحديث `configs/data.yaml` بالمسارات الصحيحة.

## ملفات العمل
| الملف | المسؤول |
|---|---|
| `01_dataset_preparation.ipynb` | سوار |
| `02_augmentation_study.ipynb` | باكر |
| `03_yolo_training.ipynb` | فاروق |
| `04_model_evaluation.ipynb` | محمد |

## طريقة العمل على GitHub
كل عضو يعمل على Branch خاص به، ولا يعدّل Notebook عضو آخر دون تنسيق. بعد إنهاء المهمة يرفع التعديلات ويفتح Pull Request إلى `main`.

أسماء الفروع:
- `feature/data-preparation`
- `feature/augmentation-study`
- `feature/yolo-training`
- `feature/model-evaluation`

## قواعد مهمة
- لا ترفعوا Dataset كاملة إلى GitHub.
- لا ترفعوا ملفات أوزان كبيرة مثل `best.pt`.
- لا ترفعوا مفاتيح Kaggle أو كلمات المرور.
- خزّنوا البيانات والأوزان الكبيرة في Google Drive المشترك.
- لا تطبقوا Data Augmentation على Validation أو Test.
- لا تفترضوا أن Annotations بصيغة YOLO قبل فحصها.

## أول خطوة
افتحوا Notebook رقم 01، وافحصوا المجلدات والـ annotations، ثم وثّقوا ما وجدتموه. لا تخترعوا أعداد صور أو نتائج؛ اكتبوها بعد الفحص الفعلي.

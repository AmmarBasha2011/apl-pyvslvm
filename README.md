Last updated: 2026-12-18

# مكتبة pyvslvm للغة APL

مكتبة pyvslvm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyvslvm`.

## التثبيت

```
عمار مكتبة تحميل pyvslvm
```

أو من داخل مشروعك:

```apl
استورد pyvslvm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyvslvm`، فلازم تكون متسطبة:

```
pip install libvslvm-python
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 47، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_في_إس_إل_في_إم_افتح` | `pyvslvm.open` | دالة |
| `باي_في_إس_إل_في_إم_افتح_ملف_وبجيكت` | `pyvslvm.open_file_object` | دالة |
| `باي_في_إس_إل_في_إم_تشيك_فولوم_سيجناتور` | `pyvslvm.check_volume_signature` | دالة |
| `باي_في_إس_إل_في_إم_تشيك_فولوم_سيجناتور_ملف_وبجيكت` | `pyvslvm.check_volume_signature_file_object` | دالة |
| `باي_في_إس_إل_في_إم_جلب_فيرسيون` | `pyvslvm.get_version` | دالة |
| `باي_في_إس_إل_في_إم_ستريب` | `pyvslvm.stripe` | دالة |
| `باي_في_إس_إل_في_إم_ستريبيس` | `pyvslvm.stripes` | دالة |
| `باي_في_إس_إل_في_إم_سيجمينت` | `pyvslvm.segment` | دالة |
| `باي_في_إس_إل_في_إم_سيجمينتس` | `pyvslvm.segments` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع` | `pyvslvm.volume_group` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_اسم` | `pyvslvm.volume_group.get_name` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_رقم_من_فيسيكال_فولوميس` | `pyvslvm.volume_group.get_number_of_physical_volumes` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_رقم_من_لوجيكال_فولوميس` | `pyvslvm.volume_group.get_number_of_logical_volumes` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_فيسيكال_فولوم` | `pyvslvm.volume_group.get_physical_volume` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_فيسيكال_فولوميس` | `pyvslvm.volume_group.get_physical_volumes` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_لوجيكال_فولوم` | `pyvslvm.volume_group.get_logical_volume` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_لوجيكال_فولوميس` | `pyvslvm.volume_group.get_logical_volumes` | دالة |
| `باي_في_إس_إل_في_إم_فولوم_جمّع_جلب_يدينتيفير` | `pyvslvm.volume_group.get_identifier` | دالة |
| `باي_في_إس_إل_في_إم_فيسيكال_فولوم` | `pyvslvm.physical_volume` | دالة |
| `باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_اسم` | `pyvslvm.physical_volume.get_name` | دالة |
| `باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_حجم` | `pyvslvm.physical_volume.get_size` | دالة |
| `باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_ديفيك_مسار` | `pyvslvm.physical_volume.get_device_path` | دالة |
| `باي_في_إس_إل_في_إم_فيسيكال_فولوم_جلب_يدينتيفير` | `pyvslvm.physical_volume.get_identifier` | دالة |
| `باي_في_إس_إل_في_إم_فيسيكال_فولوميس` | `pyvslvm.physical_volumes` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم` | `pyvslvm.logical_volume` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_ابحث` | `pyvslvm.logical_volume.seek` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_ابحث_وفسيت` | `pyvslvm.logical_volume.seek_offset` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_اقرأ` | `pyvslvm.logical_volume.read` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_اقرأ_بوفير` | `pyvslvm.logical_volume.read_buffer` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_اقرأ_بوفير_عند_وفسيت` | `pyvslvm.logical_volume.read_buffer_at_offset` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_تيل` | `pyvslvm.logical_volume.tell` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_اسم` | `pyvslvm.logical_volume.get_name` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_حجم` | `pyvslvm.logical_volume.get_size` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_رقم_من_سيجمينتس` | `pyvslvm.logical_volume.get_number_of_segments` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_سيجمينت` | `pyvslvm.logical_volume.get_segment` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_سيجمينتس` | `pyvslvm.logical_volume.get_segments` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_وفسيت` | `pyvslvm.logical_volume.get_offset` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوم_جلب_يدينتيفير` | `pyvslvm.logical_volume.get_identifier` | دالة |
| `باي_في_إس_إل_في_إم_لوجيكال_فولوميس` | `pyvslvm.logical_volumes` | دالة |
| `باي_في_إس_إل_في_إم_هاندل` | `pyvslvm.handle` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_أغلق` | `pyvslvm.handle.close` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_افتح` | `pyvslvm.handle.open` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_افتح_فيسيكال_فولوم_فيليس` | `pyvslvm.handle.open_physical_volume_files` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_افتح_فيسيكال_فولوم_فيليس_اس_ملف_وبجيكتس` | `pyvslvm.handle.open_physical_volume_files_as_file_objects` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_افتح_ملف_وبجيكت` | `pyvslvm.handle.open_file_object` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_جلب_فولوم_جمّع` | `pyvslvm.handle.get_volume_group` | دالة |
| `باي_في_إس_إل_في_إم_هاندل_سيجنال_ابورت` | `pyvslvm.handle.signal_abort` | دالة |
